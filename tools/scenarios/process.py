"""Official "Process" guide scenarios: reorder/split, map, columns, concatenate, format, save/export."""
from . import scenario

PROCESS = "docs/source/process.mdx#"


def _mrpc():
    from datasets import load_dataset

    return load_dataset("nyu-mll/glue", "mrpc", split="train")


@scenario(PROCESS + "sort-shuffle-select-split-and-shard")
def sort_shuffle_select_split_shard(ctx):
    from datasets import Dataset

    dataset = _mrpc()
    ctx.equal("mrpc train rows", len(dataset), 3668)

    sorted_dataset = dataset.sort("label")
    labels = sorted_dataset["label"]
    ctx.equal("sorted labels are monotonic", labels, sorted(labels))
    ctx.equal("sorted first ten", labels[:10], [0] * 10)
    ctx.equal("sorted last ten", labels[-10:], [1] * 10)

    shuffled = sorted_dataset.shuffle(seed=42)
    ctx.equal("shuffle preserves rows", len(shuffled), len(sorted_dataset))
    ctx.equal("shuffle preserves labels", sorted(shuffled["label"]), sorted(labels))

    iterable = dataset.to_iterable_dataset(num_shards=128)
    shuffled_iterable = iterable.shuffle(seed=42, buffer_size=1000)
    ctx.equal("iterable shuffle rows", len(list(shuffled_iterable.take(16))), 16)

    small = dataset.select([0, 10, 20, 30, 40, 50])
    ctx.equal("select rows", len(small), 6)
    start_with_ar = dataset.filter(lambda example: example["sentence1"].startswith("Ar"))
    ctx.equal("filter 'Ar' rows", len(start_with_ar), 6)
    even = dataset.filter(lambda example, idx: idx % 2 == 0, with_indices=True)
    ctx.equal("filter even rows", len(even), 1834)

    split = dataset.train_test_split(test_size=0.1)
    ctx.equal("split sizes", {"train": len(split["train"]), "test": len(split["test"])},
              {"train": 3301, "test": 367})

    # The guide shards imdb's 25000-row train split; the representative input is
    # the same row count so the documented 4-way shard arithmetic is preserved.
    imdb_shaped = Dataset.from_dict({"text": ["review"] * 25000, "label": [0] * 25000})
    shard = imdb_shaped.shard(num_shards=4, index=0)
    ctx.equal("shard rows", len(shard), 6250)
    return {"workflow": "sort, shuffle, select, filter, train_test_split, shard, iterable shuffle"}


@scenario(PROCESS + "map")
def map(ctx):
    from datasets import load_dataset

    dataset = _mrpc()
    small_dataset = dataset.select([0, 10, 20, 30, 40, 50])

    def add_prefix(example):
        example["sentence1"] = "My sentence: " + example["sentence1"]
        return example

    updated = small_dataset.map(add_prefix)
    ctx.equal("add_prefix first", updated["sentence1"][0][:13], "My sentence: ")

    removed = dataset.map(lambda example: {"new_sentence": example["sentence1"]},
                          remove_columns=["sentence1"])
    ctx.equal("remove_columns schema", removed.column_names,
              ["sentence2", "label", "idx", "new_sentence"])

    indexed = dataset.map(lambda example, idx: {"sentence2": f"{idx}: " + example["sentence2"]},
                          with_indices=True)
    ctx.equal("with_indices prefix", indexed["sentence2"][0][:3], "0: ")

    parallel = dataset.map(lambda example, idx: {"sentence2": f"{idx}: " + example["sentence2"]},
                           with_indices=True, num_proc=2, load_from_cache_file=False)
    ctx.equal("num_proc map matches", parallel["sentence2"][:10], indexed["sentence2"][:10])

    def chunk_examples(examples):
        chunks = []
        for sentence in examples["sentence1"]:
            chunks += [sentence[i:i + 50] for i in range(0, len(sentence), 50)]
        return {"chunks": chunks}

    chunked = dataset.map(chunk_examples, batched=True, remove_columns=dataset.column_names,
                          load_from_cache_file=False)
    ctx.check("chunked rows", len(chunked))
    ctx.equal("chunk width", len(chunked["chunks"][0]), 50)

    encoded = load_dataset("nyu-mll/glue", "mrpc")
    words = encoded.map(lambda examples: {"words": [len(text.split()) for text in examples["sentence1"]]},
                        batched=True, load_from_cache_file=False)
    ctx.equal("DatasetDict.map splits", sorted(words.keys()), ["test", "train", "validation"])
    ctx.equal("DatasetDict.map rows", len(words["train"]), 3668)

    ctx.note("transformers pipeline augmentation, async API inference, rank/GPU and "
             "distributed barriers are not exercised in this fixed CPU environment")
    return {"workflow": "map single/batched/with_indices/remove_columns/num_proc, DatasetDict.map"}


@scenario(PROCESS + "rename-remove-cast-and-flatten")
def rename_remove_cast_flatten(ctx):
    from datasets import Audio, ClassLabel, Dataset, Features, Value

    dataset = _mrpc()
    renamed = dataset.rename_column("sentence1", "sentenceA").rename_column("sentence2", "sentenceB")
    ctx.equal("renamed schema", renamed.column_names, ["sentenceA", "sentenceB", "label", "idx"])

    removed = renamed.remove_columns("label")
    ctx.equal("removed schema", removed.column_names, ["sentenceA", "sentenceB", "idx"])
    ctx.equal("remove many", removed.remove_columns(["sentenceA", "sentenceB"]).column_names, ["idx"])

    selected = renamed.select_columns(["sentenceA", "sentenceB", "idx"])
    ctx.equal("select_columns", selected.column_names, ["sentenceA", "sentenceB", "idx"])
    ctx.equal("select single", named_column := selected.select_columns("idx").column_names, ["idx"])
    ctx.check("named column", named_column)

    features = dataset.features.copy()
    features["label"] = ClassLabel(names=["negative", "positive"])
    features["idx"] = Value("int64")
    cast = dataset.cast(features)
    ctx.equal("cast label names", cast.features["label"].names, ["negative", "positive"])
    ctx.equal("cast idx type", cast.features["idx"].dtype, "int64")

    # Building an Audio-feature dataset encodes the path through torchcodec;
    # only the cast itself is asserted when the decoder is available.
    try:
        audio = Dataset.from_dict({"audio": ["audio_samples/audio.amr"]},
                                  features=Features({"audio": Audio(sampling_rate=44100)}))
    except ImportError as error:
        ctx.note("Audio cast_column not exercised: " + str(error))
    else:
        resampled = audio.cast_column("audio", Audio(sampling_rate=16000))
        ctx.equal("cast_column sampling rate", resampled.features["audio"].sampling_rate, 16000)

    nested = Dataset.from_dict({"id": ["1"], "answers": [{"text": ["a", "b"], "answer_start": [1, 2]}]})
    flat = nested.flatten()
    ctx.equal("flatten schema", flat.column_names, ["id", "answers.text", "answers.answer_start"])
    return {"workflow": "rename_column, remove_columns, select_columns, cast, cast_column, flatten"}


@scenario(PROCESS + "concatenate")
def concatenate(ctx):
    from datasets import Dataset, concatenate_datasets, interleave_datasets

    first = Dataset.from_dict({"text": ["a", "b"], "label": [0, 1]})
    second = Dataset.from_dict({"text": ["c"], "label": [1]})
    vertical = concatenate_datasets([first, second])
    ctx.equal("concatenate rows", len(vertical), 3)
    ctx.equal("concatenate order", vertical["text"], ["a", "b", "c"])

    ids = Dataset.from_dict({"ids": [0, 1]})
    horizontal = concatenate_datasets([first, ids], axis=1)
    ctx.equal("horizontal schema", horizontal.column_names, ["text", "label", "ids"])

    d1 = Dataset.from_dict({"a": [0, 1, 2]})
    d2 = Dataset.from_dict({"a": [10, 11, 12, 13]})
    d3 = Dataset.from_dict({"a": [20, 21, 22]})
    sampled = interleave_datasets([d1, d2, d3], probabilities=[0.3, 0.5, 0.2], seed=42)
    ctx.equal("interleave probabilities seed 42", sampled["a"], [10, 11, 20, 12, 0, 21, 13])
    exhausted = interleave_datasets([d1, d2, d3], stopping_strategy="all_exhausted")
    ctx.equal("interleave all_exhausted", exhausted["a"], [0, 10, 20, 1, 11, 21, 2, 12, 22, 0, 13, 20])
    return {"workflow": "concatenate axis 0/1 and interleave_datasets deterministic strategies"}


@scenario(PROCESS + "save")
def save(ctx):
    from datasets import Dataset, load_dataset, load_from_disk

    encoded = Dataset.from_dict({"text": ["foo", "bar"], "label": [0, 1]})
    directory = ctx.path("dataset", "encoded")
    encoded.save_to_disk(str(directory))
    reloaded = load_from_disk(str(directory))
    ctx.equal("save_to_disk round trip", reloaded.to_dict(), encoded.to_dict())

    csv_path = ctx.path("export", "encoded.csv")
    encoded.to_csv(str(csv_path))
    ctx.equal("to_csv round trip", load_dataset("csv", data_files=str(csv_path),
                                                split="train").to_dict(), encoded.to_dict())

    json_path = ctx.path("export", "encoded.json")
    encoded.to_json(str(json_path))
    ctx.equal("to_json round trip", load_dataset("json", data_files=str(json_path),
                                                 split="train").to_dict(), encoded.to_dict())

    parquet_path = ctx.path("export", "encoded.parquet")
    encoded.to_parquet(str(parquet_path))
    ctx.equal("to_parquet round trip", load_dataset("parquet", data_files=str(parquet_path),
                                                    split="train").to_dict(), encoded.to_dict())

    ctx.equal("to_dict", encoded.to_dict(), {"text": ["foo", "bar"], "label": [0, 1]})
    ctx.equal("to_pandas", encoded.to_pandas().to_dict("list"), encoded.to_dict())
    try:
        import polars  # noqa: F401
    except ImportError:
        ctx.note("to_polars export not exercised: polars is not installed")
    else:
        ctx.equal("to_polars", encoded.to_polars().to_dict(as_series=False), encoded.to_dict())
    ctx.note("push_to_hub and hf:// export need write credentials; local Arrow/CSV/JSON/Parquet "
             "persistence is verified")
    return {"workflow": "save_to_disk/load_from_disk, to_csv/json/parquet, to_dict/to_pandas/to_polars"}


@scenario(PROCESS + "format")
def format_scenario(ctx):
    import numpy as np
    import pyarrow as pa
    import torch
    from datasets import Dataset

    torch.set_default_device(ctx.device)

    dataset = Dataset.from_dict({"text": ["foo", "bar"], "tokens": [[0, 1, 2], [3, 4, 5]]})
    torch_dataset = dataset.with_format(type="torch")
    row = torch_dataset[0]
    ctx.equal("string stays python", row["text"], "foo")
    ctx.tensor(row["tokens"], "single torch token tensor", shape=(3,))
    batch = torch_dataset[:2]
    ctx.tensor(batch["tokens"], "batched torch token tensor", shape=(2, 3))

    reset = torch_dataset.with_format(None)
    ctx.equal("format reset", reset.format["type"], None)

    in_place = Dataset.from_dict({"tokens": [[0, 1, 2]]})
    in_place.set_format(type="torch")
    ctx.tensor(in_place[0]["tokens"], "set_format tensor", shape=(3,))
    ctx.equal("set_format recorded", in_place.format["type"], "torch")

    numpy_rows = dataset.with_format("numpy")[:2]
    ctx.check("numpy batch", {name: np.asarray(value).shape for name, value in numpy_rows.items()})

    pandas_batch = dataset.with_format("pandas")[:2]
    ctx.equal("pandas batch rows", len(pandas_batch), 2)
    upper = dataset.with_format("pandas").map(
        lambda frame: frame.assign(upper_text=frame.text.str.upper()), batched=True)
    ctx.equal("pandas map upper", upper["upper_text"].tolist(), ["FOO", "BAR"])

    arrow_batch = dataset.with_format("arrow")[:2]
    ctx.check("arrow batch type", type(arrow_batch).__name__)

    import torch

    def encode(batch):
        return {"tokens": torch.tensor(batch["tokens"]), "text": batch["text"]}

    custom = dataset.with_transform(encode)
    encoded = custom[0]
    ctx.equal("custom transform text", encoded["text"], "foo")
    ctx.tensor(encoded["tokens"], "custom transform tensor", shape=(3,))
    try:
        import pydub  # noqa: F401
    except ImportError:
        ctx.note("pydub Audio alternative decoding not exercised: pydub is not installed")
    return {"workflow": "with_format torch/numpy/pandas/arrow, set_format, with_transform, tabular map"}
