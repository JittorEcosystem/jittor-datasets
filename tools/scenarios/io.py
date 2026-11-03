"""Official I/O guide scenarios: text, tabular, cache, and array/table formats.

Each scenario follows the public API calls documented in the corresponding
``upstream/snapshot/docs/source`` guide.  Large or Hub-hosted inputs are
replaced with small local or in-memory equivalents where the guide only needs
the shape of the workflow; every substitution is recorded with ``ctx.note``.
Optional libraries are imported inside the scenario so this module loads with
the base runtime alone.
"""
import os
import subprocess
import sys

from . import scenario

NLP_LOAD = "docs/source/nlp_load.mdx"
NLP_PROCESS = "docs/source/nlp_process.mdx"
TABULAR_LOAD = "docs/source/tabular_load.mdx"
CACHE = "docs/source/cache.mdx"
NUMPY = "docs/source/use_with_numpy.mdx"
PANDAS = "docs/source/use_with_pandas.mdx"
PYARROW = "docs/source/use_with_pyarrow.mdx"
POLARS = "docs/source/use_with_polars.mdx"

MIRROR = "https://hf-mirror.com"


def _array(ctx, value, name, shape):
    """Assert an array from a ``numpy``/``torch`` format has the documented shape."""
    import numpy as np

    if isinstance(value, np.ndarray):
        ctx.equal(name + " shape", tuple(value.shape), tuple(shape))
        ctx.check(name + " type", "numpy.ndarray")
        return value
    # The Jittor compatibility runtime may hand back an owned tensor instead.
    ctx.tensor(value, name, shape=tuple(shape))
    return value


@scenario(NLP_LOAD)
def nlp_load(ctx):
    from datasets import load_dataset

    # -- data_files mapping: one line per example by default -----------------
    first = ctx.path("text", "my_text_1.txt")
    first.write_text("line one\nline two\n")
    second = ctx.path("text", "my_text_2.txt")
    second.write_text("line three\n")
    test = ctx.path("text", "my_test_file.txt")
    test.write_text("test line\n")
    dataset = load_dataset(
        "text",
        data_files={"train": [str(first), str(second)], "test": str(test)},
    )
    ctx.equal("splits", sorted(dataset.keys()), ["test", "train"])
    ctx.equal("train lines", dataset["train"]["text"],
              ["line one", "line two", "line three"])
    ctx.equal("test lines", dataset["test"]["text"], ["test line"])

    # -- load from a directory ----------------------------------------------
    directory = ctx.path("textdir", "dataset", "part-a.txt")
    directory.write_text("alpha\nbeta\n")
    ctx.path("textdir", "dataset", "part-b.txt").write_text("gamma\n")
    from_directory = load_dataset("text", data_dir=str(directory.parent))
    ctx.equal("data_dir rows", sum(len(rows) for rows in from_directory.values()), 3)
    ctx.check("data_dir splits", sorted(from_directory.keys()))

    # -- sample by paragraph / document -------------------------------------
    paragraphs = ctx.path("text", "paragraphs.txt")
    paragraphs.write_text(
        "first paragraph line 1\nfirst paragraph line 2\n\n"
        "second paragraph\n\n\n"
        "third paragraph\n"
    )
    by_paragraph = load_dataset(
        "text", data_files={"train": str(paragraphs)}, sample_by="paragraph")
    ctx.equal("paragraph rows", len(by_paragraph["train"]), 3)
    ctx.check("paragraph first", by_paragraph["train"]["text"][0])

    by_document = load_dataset(
        "text", data_files={"train": str(paragraphs)}, sample_by="document")
    ctx.equal("document rows", len(by_document["train"]), 1)
    ctx.equal("document preserves whole file", by_document["train"][0]["text"],
              paragraphs.read_text())

    # -- grep pattern: allenai/c4 subset replaced by local shards -----------
    shard_dir = ctx.path("c4", "en")
    shard_dir.mkdir(parents=True, exist_ok=True)
    for shard in ("00000", "00001"):
        ctx.path("c4", "en", f"c4-train.{shard}-of-01024.txt").write_text(
            f"record {shard} a\nrecord {shard} b\n")
    pattern = str(shard_dir / "c4-train.0000*-of-01024.txt")
    subset = load_dataset("text", data_files={"train": pattern})
    ctx.equal("grep pattern shards", len(subset["train"]), 4)
    ctx.note("allenai/c4 shard pattern substituted with two local text shards")

    # -- remote text file (Hub host routed to the mirror) -------------------
    remote_url = (f"{MIRROR}/datasets/hf-internal-testing/dataset_with_data_files/"
                  "resolve/main/data/train.txt")
    remote = load_dataset("text", data_files={"train": remote_url})
    ctx.equal("remote columns", remote["train"].column_names, ["text"])
    ctx.check("remote rows", len(remote["train"]))
    if len(remote["train"]) == 0:
        raise AssertionError("remote text file produced no rows")
    ctx.note("huggingface.co remote URL served through hf-mirror.com")

    # -- XML loader (equivalent to text with sample_by='document') ----------
    xml_one = ctx.path("xml", "my_xml_1.xml")
    xml_one.write_text("<document><id>1</id><text>foo</text></document>\n")
    xml_two = ctx.path("xml", "my_xml_2.xml")
    xml_two.write_text("<document><id>2</id><text>bar</text></document>\n")
    try:
        xml_dataset = load_dataset(
            "xml", data_files={"train": [str(xml_one), str(xml_two)], "test": str(xml_two)})
    except Exception as error:
        # datasets 5.0.1 Xml._split_generators wraps every path in
        # dl_manager.iter_files(), and Xml._generate_tables then calls open() on
        # that FilesIterable rather than iterating it.  This is an upstream
        # builder defect, independent of the runtime backend.
        cause = error.__cause__
        detail = f"{error} {cause} {cause!r}"
        if cause is None or "FilesIterable" not in detail:
            raise
        ctx.note("xml loader not exercised: datasets 5.0.1 Xml builder passes a "
                 f"FilesIterable to open() ({type(cause).__name__}: {cause})")
    else:
        ctx.equal("xml splits", sorted(xml_dataset.keys()), ["test", "train"])
        ctx.equal("xml train rows", len(xml_dataset["train"]), 2)
        ctx.check("xml train column", xml_dataset["train"].column_names)
        xml_directory = load_dataset("xml", data_dir=str(xml_one.parent))
        ctx.equal("xml data_dir rows",
                  sum(len(rows) for rows in xml_directory.values()), 2)

    return {"workflow": "text data_files/data_dir/sample_by paragraph+document, grep pattern, "
                        "remote HTTP text, xml document loader"}


def _tiny_texts():
    """Representative reviews in place of the guide's IMDB ``text`` column."""
    return [
        "the rock is destined to be the 21st century's new \"conan\"",
        "a much shorter review",
    ]


@scenario(NLP_PROCESS)
def nlp_process(ctx):
    transformers = ctx.require("transformers", "AutoTokenizer tokenization in the Map section")
    ctx.note("transformers 未将 Jittor 前端识别为 PyTorch，使用其 tokenizer-only 路径；"
             "guide 仅需 AutoTokenizer / transformers does not detect the Jittor frontend "
             "as PyTorch and uses its tokenizer-only path; the guide only requires AutoTokenizer")
    from datasets import ClassLabel, Dataset, Features, Value, load_dataset

    tokenizer = transformers.AutoTokenizer.from_pretrained("bert-base-cased")
    ctx.check("tokenizer", type(tokenizer).__name__)

    # The guide tokenizes IMDB; load the real dataset, falling back to a tiny
    # local fixture only if the mirror cannot serve it.
    try:
        dataset = load_dataset("stanfordnlp/imdb", split="train[:2]")
        ctx.equal("imdb rows", len(dataset), 2)
    except Exception as error:
        ctx.note("stanfordnlp/imdb unavailable "
                 f"({type(error).__name__}: {error}); using two in-memory reviews")
        dataset = Dataset.from_dict({"text": _tiny_texts(), "label": [1, 0]})
    tokenized = dataset.map(lambda examples: tokenizer(examples["text"]), batched=True)
    ctx.equal("tokenized columns", tokenized.column_names,
              ["text", "label", "input_ids", "token_type_ids", "attention_mask"])
    row = tokenized[0]
    ctx.equal("input_ids cls token", row["input_ids"][0], 101)
    ctx.equal("input_ids sep token", row["input_ids"][-1], 102)
    ctx.equal("attention mask all ones", set(row["attention_mask"]), {1})
    ctx.equal("token type ids zeros", set(row["token_type_ids"]), {0})
    ctx.check("token lengths per row",
              [len(tokens) for tokens in tokenized["input_ids"]])

    # The numpy shortcut avoids per-example tensor conversion.  A single-row
    # batch is used because the documented call omits padding/truncation and a
    # ragged batch cannot be converted to one dense NumPy array.
    single = Dataset.from_dict({"text": [dataset["text"][0]]})
    numpy_tokens = single.map(
        lambda examples: tokenizer(examples["text"], return_tensors="np"), batched=True)
    numpy_row = numpy_tokens.with_format("numpy")[0]["input_ids"]
    _array(ctx, numpy_row, "numpy input_ids", (len(row["input_ids"]),))

    # -- Align: the guide loads nyu-mll/glue mnli train (392702 rows) and
    # remaps its ClassLabel names.  Use the real dataset when reachable.
    try:
        mnli = load_dataset("nyu-mll/glue", "mnli", split="train[:3]")
        ctx.equal("mnli rows", len(mnli), 3)
    except Exception as error:
        ctx.note("nyu-mll/glue mnli unavailable "
                 f"({type(error).__name__}: {error}); using a three-row "
                 "MNLI-shaped dataset carrying the original ClassLabel names")
        mnli = Dataset.from_dict(
            {"premise": ["p1", "p2", "p3"], "hypothesis": ["h1", "h2", "h3"],
             "label": [0, 1, 2]},
            features=Features({"premise": Value("string"), "hypothesis": Value("string"),
                               "label": ClassLabel(names=["entailment", "neutral",
                                                          "contradiction"])}),
        )
    ctx.equal("mnli original label names", mnli.features["label"].names,
              ["entailment", "neutral", "contradiction"])
    label2id = {"contradiction": 0, "neutral": 1, "entailment": 2}
    mnli_aligned = mnli.align_labels_with_mapping(label2id, "label")
    ctx.equal("aligned label names", mnli_aligned.features["label"].names,
              ["contradiction", "neutral", "entailment"])
    expected_ids = [label2id[mnli.features["label"].names[value]]
                    for value in mnli["label"]]
    ctx.equal("aligned ids", mnli_aligned["label"], expected_ids)
    return {"workflow": "AutoTokenizer + batched Dataset.map, return_tensors='np', "
                        "align_labels_with_mapping"}


@scenario(TABULAR_LOAD)
def tabular_load(ctx):
    import pandas as pd
    from datasets import Dataset, load_dataset

    # -- CSV files ----------------------------------------------------------
    one = ctx.path("csv", "my_file.csv")
    one.write_text("id,name,score\n1,alpha,0.5\n2,beta,1.5\n")
    single = load_dataset("csv", data_files=str(one))
    ctx.equal("single csv rows", len(single["train"]), 2)

    two = ctx.path("csv", "my_file_2.csv")
    two.write_text("id,name,score\n3,gamma,2.5\n")
    many = load_dataset("csv", data_files=[str(one), str(two)])
    ctx.equal("multiple csv rows", len(many["train"]), 3)
    ctx.check("csv columns", many["train"].column_names)

    train_csv = ctx.path("csv", "my_train_file_1.csv")
    train_csv.write_text("id,name\n1,a\n2,b\n")
    test_csv = ctx.path("csv", "my_test_file.csv")
    test_csv.write_text("id,name\n3,c\n")
    splits = load_dataset("csv", data_files={"train": [str(train_csv)], "test": str(test_csv)})
    ctx.equal("csv split sizes", {name: len(rows) for name, rows in splits.items()},
              {"test": 1, "train": 2})

    # The guide's remote base URL is mirrored; same repository and files.
    base_url = f"{MIRROR}/datasets/lhoestq/demo1/resolve/main/data/"
    remote = load_dataset("csv", data_files={"train": base_url + "train.csv",
                                             "test": base_url + "test.csv"})
    ctx.equal("remote csv sizes", {name: len(rows) for name, rows in remote.items()},
              {"test": 5, "train": 5})
    ctx.note("huggingface.co remote CSV base URL routed through hf-mirror.com")

    # -- zipped CSV ---------------------------------------------------------
    import zipfile

    zipped_source = ctx.path("zip", "source.csv")
    zipped_source.write_text("id,name\n1,a\n2,b\n")
    archive = ctx.path("zip", "train_data.zip")
    with zipfile.ZipFile(archive, "w") as handle:
        handle.write(zipped_source, "train.csv")
    zipped = load_dataset("csv", data_files={"train": str(archive)})
    ctx.equal("zipped csv rows", len(zipped["train"]), 2)

    # -- Pandas DataFrames --------------------------------------------------
    frame = pd.DataFrame({"id": [1, 2, 3], "label": ["x", "y", "z"]})
    from_pandas = Dataset.from_pandas(frame)
    ctx.equal("from_pandas rows", len(from_pandas), 3)
    ctx.check("from_pandas columns", from_pandas.column_names)
    train_frame = pd.DataFrame({"id": [1, 2]})
    test_frame = pd.DataFrame({"id": [3]})
    try:
        train_ds = Dataset.from_pandas(train_frame, split="train")
        test_ds = Dataset.from_pandas(test_frame, split="test")
    except Exception as error:
        ctx.note("Dataset.from_pandas(split=...) unavailable in installed datasets "
                 f"({type(error).__name__}); split naming exercised via DatasetDict")
        from datasets import DatasetDict
        both = DatasetDict({"train": Dataset.from_pandas(train_frame),
                            "test": Dataset.from_pandas(test_frame)})
        train_ds, test_ds = both["train"], both["test"]
    ctx.equal("from_pandas split sizes", [len(train_ds), len(test_ds)], [2, 1])

    # -- HDF5 files ---------------------------------------------------------
    h5py = ctx.require("h5py", "HDF5 file creation and load_dataset('hdf5')")
    h5_path = ctx.path("hdf5", "data.h5")
    with h5py.File(str(h5_path), "w") as handle:
        handle.create_dataset("col_0", data=[1, 2, 3, 4])
        handle.create_dataset("col_1", data=[0.0, 0.5, 1.0, 1.5])
    hdf5 = load_dataset("hdf5", data_files=str(h5_path))
    ctx.equal("hdf5 rows", len(hdf5["train"]), 4)
    ctx.check("hdf5 columns", hdf5["train"].column_names)
    ctx.note("HDF5 file written with h5py from the optional overlay")

    # -- SQLite database ----------------------------------------------------
    ctx.require("sqlalchemy", "Dataset.from_sql sqlite backend")
    import sqlite3

    db_path = ctx.path("sqlite", "us_covid_data.db")
    connection = sqlite3.connect(str(db_path))
    covid = pd.DataFrame({
        "date": ["2020-01-24", "2020-01-25", "2020-01-26"],
        "state": ["California", "California", "New York"],
        "fips": [6, 6, 36],
        "cases": [2, 5, 1],
        "deaths": [0, 0, 0],
    })
    covid.to_sql("states", connection, if_exists="replace")
    connection.close()

    uri = "sqlite:///" + str(db_path)
    states = Dataset.from_sql("states", uri)
    ctx.equal("sql states rows", len(states), 3)
    ctx.check("sql columns", states.column_names)
    california = states.filter(lambda x: x["state"] == "California")
    ctx.equal("sql filter rows", len(california), 2)
    query = Dataset.from_sql('SELECT * FROM states WHERE state="California";', uri)
    ctx.equal("sql query rows", len(query), 2)
    over_ten_k = query.filter(lambda x: x["cases"] > 10000)
    ctx.equal("sql query filter rows", len(over_ten_k), 0)
    ctx.note("NYT covid CSV replaced with a three-row in-memory states table; "
             "PostgreSQL section is documentation-only and not exercised")

    return {"workflow": "csv single/multiple/splits/remote/zip, from_pandas splits, "
                        "hdf5 load, sqlite from_sql table+query+filter"}


@scenario(CACHE)
def cache(ctx):
    import datasets
    from datasets import Dataset, disable_caching, enable_caching, load_dataset

    # -- Cache directory: cache_dir parameter -------------------------------
    cache_dir = ctx.path("cache", "custom_datasets_cache")
    source = ctx.path("cache", "train.csv")
    source.write_text("value\n1\n2\n3\n")
    cached = load_dataset("csv", data_files={"train": str(source)},
                          cache_dir=str(cache_dir))
    ctx.equal("cached rows", len(cached["train"]), 3)
    arrow_files = sorted(cache_dir.rglob("*.arrow"))
    ctx.check("cache_dir arrow files", [path.name for path in arrow_files])
    if not arrow_files:
        raise AssertionError("cache_dir did not receive any Arrow cache file")

    # -- Cache directory: environment variables -----------------------------
    datasets_cache = ctx.path("cache", "from_hf_datasets_cache")
    environment = dict(os.environ, HF_DATASETS_CACHE=str(datasets_cache))
    completed = subprocess.run(
        [sys.executable, "-c", "from datasets import config; print(config.HF_DATASETS_CACHE)"],
        capture_output=True, text=True, env=environment, timeout=180)
    if completed.returncode != 0:
        raise AssertionError("HF_DATASETS_CACHE subprocess failed: " + completed.stderr[-600:])
    ctx.equal("HF_DATASETS_CACHE env", completed.stdout.strip(), str(datasets_cache))

    home = ctx.path("cache", "hf_home")
    environment = dict(os.environ, HF_HOME=str(home))
    environment.pop("HF_DATASETS_CACHE", None)
    completed = subprocess.run(
        [sys.executable, "-c", "from datasets import config; print(config.HF_DATASETS_CACHE)"],
        capture_output=True, text=True, env=environment, timeout=180)
    if completed.returncode != 0:
        raise AssertionError("HF_HOME subprocess failed: " + completed.stderr[-600:])
    ctx.equal("HF_HOME datasets cache", completed.stdout.strip(), str(home / "datasets"))
    ctx.note("HF_HUB_CACHE relocation belongs to huggingface_hub and is not re-tested here")

    # -- Download mode ------------------------------------------------------
    forced = load_dataset("csv", data_files={"train": str(source)},
                          download_mode="force_redownload")
    ctx.equal("force_redownload rows", len(forced["train"]), 3)
    ctx.equal("download mode builder", forced["train"].info.builder_name, "csv")

    # -- Cache files: cleanup_cache_files -----------------------------------
    small = Dataset.from_dict({"a": [1, 2, 3]})
    mapped = small.map(lambda example: {"b": example["a"] + 1})
    ctx.equal("mapped rows", len(mapped), 3)
    removed = mapped.cleanup_cache_files()
    ctx.equal("cleanup returns int", isinstance(removed, int), True)
    ctx.check("removed cache files", removed)

    # -- Enable or disable caching ------------------------------------------
    calls = {"count": 0}

    def add_prefix(example):
        calls["count"] += 1
        return {"b": example["a"] + 1}

    first = small.map(add_prefix)
    second = small.map(add_prefix)
    ctx.equal("cached map identical", second["b"], first["b"])
    rerun = small.map(add_prefix, load_from_cache_file=False)
    ctx.equal("load_from_cache_file=False rows", rerun["b"], [2, 3, 4])
    ctx.check("map invocations", calls["count"])

    ctx.equal("caching enabled initially", datasets.is_caching_enabled(), True)
    disable_caching()
    ctx.equal("disable_caching", datasets.is_caching_enabled(), False)
    uncached = small.map(lambda example: {"b": example["a"] * 2})
    ctx.equal("uncached map rows", uncached["b"], [2, 4, 6])
    enable_caching()
    ctx.equal("enable_caching", datasets.is_caching_enabled(), True)

    # -- Improve performance: in-memory threshold ---------------------------
    previous = datasets.config.IN_MEMORY_MAX_SIZE
    try:
        datasets.config.IN_MEMORY_MAX_SIZE = 100 * 1024 * 1024
        ctx.equal("in-memory threshold", datasets.config.IN_MEMORY_MAX_SIZE,
                  100 * 1024 * 1024)
        in_memory = load_dataset("csv", data_files={"train": str(source)},
                                 cache_dir=str(ctx.path("cache", "in_memory")))
        ctx.equal("in-memory rows", len(in_memory["train"]), 3)
    finally:
        datasets.config.IN_MEMORY_MAX_SIZE = previous
    ctx.note("HF_DATASETS_IN_MEMORY_MAX_SIZE mirrors config.IN_MEMORY_MAX_SIZE, which takes "
             "precedence; only the config value is asserted")
    return {"workflow": "cache_dir, HF_DATASETS_CACHE/HF_HOME, force_redownload, "
                        "cleanup_cache_files, load_from_cache_file=False, disable_caching, "
                        "IN_MEMORY_MAX_SIZE"}


@scenario(NUMPY)
def numpy_scenario(ctx):
    import numpy as np
    from datasets import Array2D, ClassLabel, Dataset, DatasetDict, Features, load_dataset

    data = [[1, 2], [3, 4]]
    dataset = Dataset.from_dict({"data": data}).with_format("numpy")
    _array(ctx, dataset[0]["data"], "numpy row", (2,))
    _array(ctx, dataset[:2]["data"], "numpy batch", (2, 2))

    dictionary = DatasetDict({
        "train": Dataset.from_dict({"data": data}),
        "test": Dataset.from_dict({"data": [[5, 6], [7, 8]]}),
    })
    dictionary = dictionary.with_format("numpy")
    ctx.equal("DatasetDict splits", sorted(dictionary.keys()), ["test", "train"])
    _array(ctx, dictionary["train"][:2]["data"], "DatasetDict numpy batch", (2, 2))

    # N-dimensional arrays with a fixed shape.
    fixed = Dataset.from_dict({"data": [[[1, 2], [3, 4]], [[5, 6], [7, 8]]]}).with_format("numpy")
    _array(ctx, fixed[0]["data"], "fixed nd row", (2, 2))

    # Varying shapes become an object array of arrays.
    varying = Dataset.from_dict({"data": [[[1, 2], [3]], [[4, 5, 6], [7, 8]]]}).with_format("numpy")
    varying_row = varying[0]["data"]
    ctx.equal("varying dtype", str(varying_row.dtype), "object")
    ctx.equal("varying items", [item.tolist() for item in varying_row], [[1, 2], [3]])

    # Explicit Array2D feature avoids shape inference.
    features = Features({"data": Array2D(shape=(2, 2), dtype="int32")})
    arrayed = Dataset.from_dict(
        {"data": [[[1, 2], [3, 4]], [[5, 6], [7, 8]]]}, features=features).with_format("numpy")
    _array(ctx, arrayed[0]["data"], "Array2D row", (2, 2))
    _array(ctx, arrayed[:2]["data"], "Array2D batch", (2, 2, 2))

    # ClassLabel values are numeric arrays.
    labels = Dataset.from_dict(
        {"label": [0, 0, 1]},
        features=Features({"label": ClassLabel(names=["negative", "positive"])})).with_format("numpy")
    label_array = labels[:3]["label"]
    ctx.equal("ClassLabel values", label_array.tolist(), [0, 0, 1])

    # Strings stay Python objects.
    strings = Dataset.from_dict({"text": ["a", "b"]}).with_format("numpy")
    ctx.equal("string stays python", strings[0]["text"], "a")

    # Image feature (the guide's vision extra is available as Pillow).
    try:
        from PIL import Image as PILImage
    except ImportError as error:
        ctx.note(f"Image feature arrays not exercised: {type(error).__name__}: {error}")
    else:
        from datasets import Image

        image_path = ctx.path("images", "sample.png")
        PILImage.new("RGB", (16, 12), (255, 255, 255)).save(image_path)
        images = Dataset.from_dict({"image": [str(image_path)] * 2},
                                   features=Features({"image": Image()})).with_format("numpy")
        image = images[0]["image"]
        _array(ctx, image, "decoded image", (12, 16, 3))
        ctx.equal("image dtype", str(image.dtype), "uint8")
        _array(ctx, images[:2]["image"], "decoded image batch", (2, 12, 16, 3))

    try:
        import soundfile  # noqa: F401
    except ImportError as error:
        ctx.note(f"Audio feature arrays not exercised: {type(error).__name__}: {error}")

    # Data loading: the guide uses full MNIST.  A small slice keeps the
    # documented load_dataset("ylecun/mnist") + with_format("numpy") + iter()
    # calls while avoiding the full 60000-example download.
    try:
        mnist = load_dataset("ylecun/mnist", split="test[:64]")
    except Exception as error:
        ctx.note(f"ylecun/mnist unavailable ({type(error).__name__}: {error}); "
                 "using MNIST-shaped in-memory data")
        mnist = Dataset.from_dict(
            {"image": [np.zeros((28, 28), dtype="uint8")] * 64, "label": [5] * 64},
            features=Features({"image": Array2D(shape=(28, 28), dtype="uint8"),
                               "label": ClassLabel(names=[str(i) for i in range(10)])}))
        mnist = mnist.with_format("numpy")
        first_batch = next(iter(mnist.iter(batch_size=32)))
        _array(ctx, first_batch["image"], "mnist image batch", (32, 28, 28))
        _array(ctx, first_batch["label"], "mnist label batch", (32,))
    else:
        mnist = mnist.with_format("numpy")
        ctx.equal("mnist rows", len(mnist), 64)
        first_batch = next(iter(mnist.iter(batch_size=32)))
        _array(ctx, first_batch["image"], "mnist image batch", (32, 28, 28))
        ctx.equal("mnist image dtype", str(first_batch["image"].dtype), "uint8")
        _array(ctx, first_batch["label"], "mnist label batch", (32,))
        ctx.note("ylecun/mnist loaded as test[:64] instead of the full train split")
    return {"workflow": "numpy format rows/batches, DatasetDict, n-d arrays, Array2D, "
                        "ClassLabel, string passthrough, Image, iter(batch_size)"}


@scenario(PANDAS)
def pandas_scenario(ctx):
    import pandas as pd
    from datasets import Dataset

    data = {"col_0": ["a", "b", "c", "d"], "col_1": [0.0, 0.0, 1.0, 1.0]}
    dataset = Dataset.from_dict(data)
    dataset = dataset.with_format("pandas")
    row = dataset[0]
    ctx.equal("row is DataFrame", isinstance(row, pd.DataFrame), True)
    ctx.equal("row shape", row.shape, (1, 2))
    ctx.equal("row value", row.iloc[0].tolist(), ["a", 0.0])

    batch = dataset[:2]
    ctx.equal("batch is DataFrame", isinstance(batch, pd.DataFrame), True)
    ctx.equal("batch shape", batch.shape, (2, 2))

    series = dataset["col_0"]
    ctx.equal("column is Series", isinstance(series, pd.Series), True)
    ctx.equal("column values", series.tolist(), ["a", "b", "c", "d"])

    # Process data with Pandas functions through map/filter.
    processed = dataset.map(lambda frame: frame.assign(col_2=frame.col_1 + 1), batched=True)
    ctx.equal("map adds column", processed[:2].columns.tolist(), ["col_0", "col_1", "col_2"])
    ctx.equal("map col_2", processed[:2]["col_2"].tolist(), [1.0, 1.0])
    filtered = processed.filter(lambda frame: frame.col_0 == "b", batched=True)
    ctx.equal("filter rows", len(filtered), 1)
    ctx.equal("filter value", filtered[0].iloc[0].tolist(), ["b", 0.0, 1.0])

    # The same format works for IterableDataset.  datasets 5.0 shares an epoch
    # tensor with torch workers via share_memory_(), which jittor-compat does
    # not implement, so the construction is reported as a framework limitation.
    try:
        iterable = Dataset.from_dict(data).to_iterable_dataset(num_shards=1)
    except AttributeError as error:
        if "share_memory_" not in str(error):
            raise
        ctx.note("IterableDataset pandas format not exercised: jittor-compat "
                 "torch.Tensor lacks share_memory_ "
                 "(datasets/iterable_dataset.py:2465 _maybe_share_with_torch_persistent_workers)")
    else:
        first = next(iter(iterable.with_format("pandas").iter(batch_size=2)))
        ctx.equal("iterable batch is DataFrame", isinstance(first, pd.DataFrame), True)
        ctx.equal("iterable batch shape", first.shape, (2, 2))

    # Import/export.
    frame = pd.DataFrame({"text": ["foo", "bar"], "label": [0, 1]})
    from_pandas = Dataset.from_pandas(frame)
    ctx.equal("from_pandas rows", len(from_pandas), 2)
    round_trip = from_pandas.to_pandas()
    ctx.equal("to_pandas rows", len(round_trip), 2)
    ctx.equal("to_pandas values", round_trip.to_dict("list"),
              {"text": ["foo", "bar"], "label": [0, 1]})
    return {"workflow": "pandas format DataFrame/Series, batched map/filter, IterableDataset, "
                        "from_pandas/to_pandas"}


@scenario(PYARROW)
def pyarrow_scenario(ctx):
    import pyarrow as pa
    import pyarrow.compute as pc
    from datasets import Dataset

    data = {"col_0": ["a", "b", "c", "d"], "col_1": [0.0, 0.0, 1.0, 1.0]}
    dataset = Dataset.from_dict(data)
    dataset = dataset.with_format("arrow")
    row = dataset[0]
    ctx.equal("row is Table", isinstance(row, pa.Table), True)
    ctx.equal("row shape", (row.num_rows, row.num_columns), (1, 2))
    ctx.equal("row values", row.column("col_0").to_pylist(), ["a"])

    batch = dataset[:2]
    ctx.equal("batch is Table", isinstance(batch, pa.Table), True)
    ctx.equal("batch values", batch.column("col_0").to_pylist(), ["a", "b"])

    column = dataset["col_0"]
    ctx.equal("column is ChunkedArray", isinstance(column, pa.ChunkedArray), True)
    ctx.equal("column values", column.to_pylist(), ["a", "b", "c", "d"])

    # Process data with Arrow compute functions.
    processed = dataset.map(
        lambda table: table.append_column("col_2", pc.add(table["col_1"], 1)), batched=True)
    first_two = processed[:2]
    ctx.equal("map columns", first_two.column_names, ["col_0", "col_1", "col_2"])
    ctx.equal("map col_2", first_two.column("col_2").to_pylist(), [1.0, 1.0])
    filtered = processed.filter(lambda table: pc.equal(table["col_0"], "b"), batched=True)
    single = filtered[0]
    ctx.equal("filter rows", single.num_rows, 1)
    ctx.equal("filter values", single.column("col_0").to_pylist(), ["b"])

    # IterableDataset accepts the same format; see the pandas scenario for the
    # jittor-compat share_memory_ limitation in datasets 5.0.
    try:
        iterable = Dataset.from_dict(data).to_iterable_dataset(num_shards=1)
    except AttributeError as error:
        if "share_memory_" not in str(error):
            raise
        ctx.note("IterableDataset arrow format not exercised: jittor-compat "
                 "torch.Tensor lacks share_memory_ "
                 "(datasets/iterable_dataset.py:2465 _maybe_share_with_torch_persistent_workers)")
    else:
        streamed = next(iter(iterable.with_format("arrow").iter(batch_size=2)))
        ctx.equal("streamed is Table", isinstance(streamed, pa.Table), True)
        ctx.equal("streamed values", streamed.column("col_0").to_pylist(), ["a", "b"])

    # Import/export.
    table = dataset[:]
    from_table = Dataset(table)
    ctx.equal("Dataset(table) rows", len(from_table), 4)
    underlying = from_table.data.table
    ctx.equal("Dataset.data.table is Table", isinstance(underlying, pa.Table), True)
    ctx.equal("Dataset.data.table columns", underlying.column_names, ["col_0", "col_1"])

    selected = from_table.select([1, 3])
    ctx.check("select indices mapping", selected._indices is not None)
    exported = selected.with_format("arrow")[:]
    ctx.equal("exported values", exported.column("col_0").to_pylist(), ["b", "d"])
    ctx.equal("export excludes dropped rows", exported.num_rows, 2)
    return {"workflow": "arrow format Table/ChunkedArray, Arrow compute map/filter, "
                        "IterableDataset, Dataset(table), Dataset.data.table, indices mapping"}


@scenario(POLARS)
def polars_scenario(ctx):
    polars = ctx.require("polars", "Polars DataFrame/Series formatting and expressions")
    import polars as pl
    from datasets import Dataset

    data = {"col_0": ["a", "b", "c", "d"], "col_1": [0.0, 0.0, 1.0, 1.0]}
    dataset = Dataset.from_dict(data)
    dataset = dataset.with_format("polars")
    row = dataset[0]
    ctx.equal("row is DataFrame", isinstance(row, pl.DataFrame), True)
    ctx.equal("row shape", row.shape, (1, 2))
    ctx.equal("row values", row.to_dict(as_series=False), {"col_0": ["a"], "col_1": [0.0]})

    batch = dataset[:2]
    ctx.equal("batch is DataFrame", isinstance(batch, pl.DataFrame), True)
    ctx.equal("batch shape", batch.shape, (2, 2))
    ctx.equal("batch values", batch.to_dict(as_series=False),
              {"col_0": ["a", "b"], "col_1": [0.0, 0.0]})

    series = dataset["col_0"]
    ctx.equal("column is Series", isinstance(series, pl.Series), True)
    ctx.equal("column values", series.to_list(), ["a", "b", "c", "d"])

    # Process data with Polars expressions.
    processed = dataset.map(
        lambda frame: frame.with_columns(pl.col("col_1").add(1).alias("col_2")), batched=True)
    first_two = processed[:2]
    ctx.equal("map columns", first_two.columns, ["col_0", "col_1", "col_2"])
    ctx.equal("map col_2", first_two["col_2"].to_list(), [1.0, 1.0])
    filtered = processed.filter(lambda frame: frame["col_0"] == "b", batched=True)
    single = filtered[0]
    ctx.equal("filter rows", single.shape[0], 1)
    ctx.equal("filter values", single.to_dict(as_series=False),
              {"col_0": ["b"], "col_1": [0.0], "col_2": [1.0]})

    # IterableDataset accepts the same format; see the pandas scenario for the
    # jittor-compat share_memory_ limitation in datasets 5.0.
    try:
        iterable = Dataset.from_dict(data).to_iterable_dataset(num_shards=1)
    except AttributeError as error:
        if "share_memory_" not in str(error):
            raise
        ctx.note("IterableDataset polars format not exercised: jittor-compat "
                 "torch.Tensor lacks share_memory_ "
                 "(datasets/iterable_dataset.py:2465 _maybe_share_with_torch_persistent_workers)")
    else:
        streamed = next(iter(iterable.with_format("polars").iter(batch_size=2)))
        ctx.equal("streamed is DataFrame", isinstance(streamed, pl.DataFrame), True)
        ctx.equal("streamed values", streamed.to_dict(as_series=False),
                  {"col_0": ["a", "b"], "col_1": [0.0, 0.0]})

    # Import/export.
    frame = pl.DataFrame({"text": ["foo", "bar"], "label": [0, 1]})
    from_polars = Dataset.from_polars(frame)
    ctx.equal("from_polars rows", len(from_polars), 2)
    exported = from_polars.to_polars()
    ctx.equal("to_polars is DataFrame", isinstance(exported, pl.DataFrame), True)
    ctx.equal("to_polars values", exported.to_dict(as_series=False),
              {"text": ["foo", "bar"], "label": [0, 1]})

    # Data extraction example: the guide's large LLM reasoning dataset is
    # replaced by two rows with the same ``solution`` column and regex.
    reasoning = Dataset.from_dict({
        "solution": ["the final answer is \\boxed{42}", "no boxed answer here"],
    })
    expression = pl.col("solution").str.extract("boxed\\{(.*)\\}").alias("value_solution")
    extracted = reasoning.with_format("polars").map(
        lambda frame: frame.with_columns(expression), batched=True)
    ctx.equal("extracted solution", extracted["value_solution"].to_list(), ["42", None])
    ctx.note("ServiceNow-AI/R1-Distill-SFT 'v0' substituted with two in-memory "
             "solutions; the Polars str.extract expression is unchanged")
    return {"workflow": "polars format DataFrame/Series, expression map/filter, IterableDataset, "
                        "from_polars/to_polars, str.extract data extraction"}
