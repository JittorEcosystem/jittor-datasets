"""Official "Load" guide scenarios: Hub, local/remote files, in-memory, offline, slices, shards."""
import json
import os
import subprocess
import sys

from . import ScenarioBlocked, scenario

HUB = "docs/source/loading.mdx#"


@scenario(HUB + "hugging-face-hub")
def hugging_face_hub(ctx):
    from datasets import load_dataset

    dataset = load_dataset("lhoestq/demo1")
    ctx.equal("splits", sorted(dataset.keys()), ["test", "train"])
    ctx.equal("train rows", len(dataset["train"]), 5)
    ctx.equal("test rows", len(dataset["test"]), 5)
    ctx.check("train columns", dataset["train"].column_names)

    pinned = load_dataset("lhoestq/demo1", revision="main")
    ctx.equal("revision rows", {split: len(rows) for split, rows in pinned.items()},
              {"test": 5, "train": 5})

    # data_files maps repository files to explicit splits.
    local = ctx.path("csv", "train.csv")
    local.write_text("id,label\n1,0\n2,1\n")
    mapped = load_dataset("csv", data_files={"train": str(local)})
    ctx.equal("data_files rows", len(mapped["train"]), 2)
    return {"workflow": "load_dataset(repo_id), revision=main, data_files mapping"}


@scenario(HUB + "local-and-remote-files")
def local_and_remote_files(ctx):
    import pyarrow as pa
    from datasets import Dataset, load_dataset

    csv_path = ctx.path("csv", "data.csv")
    csv_path.write_text("a,b,c,d\n1,2.0,foo,false\n4,-5.5,,true\n")
    csv_dataset = load_dataset("csv", data_files=str(csv_path), split="train")
    ctx.equal("csv rows", len(csv_dataset), 2)
    ctx.check("csv features", csv_dataset.features)

    json_path = ctx.path("json", "data.json")
    json_path.write_text('{"a": 1, "b": 2.0, "c": "foo", "d": false}\n'
                         '{"a": 4, "b": -5.5, "c": null, "d": true}\n')
    json_dataset = load_dataset("json", data_files=str(json_path), split="train")
    ctx.equal("json rows", len(json_dataset), 2)

    nested_path = ctx.path("json", "nested.json")
    nested_path.write_text(json.dumps({"version": "0.1.0", "data": [
        {"a": 1, "b": 2.0, "c": "foo", "d": False},
        {"a": 4, "b": -5.5, "c": None, "d": True},
    ]}))
    nested_dataset = load_dataset("json", data_files=str(nested_path), field="data", split="train")
    ctx.equal("nested json rows", len(nested_dataset), 2)

    parquet_path = ctx.path("parquet", "train.parquet")
    Dataset.from_dict({"x": [1, 2, 3]}).to_parquet(str(parquet_path))
    parquet_dataset = load_dataset("parquet", data_files={"train": str(parquet_path)}, split="train")
    ctx.equal("parquet rows", len(parquet_dataset), 3)

    # Arrow IPC *stream* format is what Dataset.from_file accepts.
    arrow_path = ctx.path("arrow", "data.arrow")
    table = pa.table({"x": [1, 2, 3]})
    with pa.OSFile(str(arrow_path), "wb") as sink:
        with pa.ipc.new_stream(sink, table.schema) as writer:
            writer.write_table(table)
    arrow_dataset = load_dataset("arrow", data_files={"train": str(arrow_path)}, split="train")
    ctx.equal("arrow rows", len(arrow_dataset), 3)
    from_file = Dataset.from_file(str(arrow_path))
    ctx.equal("from_file rows", len(from_file), 3)

    remote = "https://hf-mirror.com/datasets/lhoestq/demo1/resolve/main/data/test.csv"
    remote_dataset = load_dataset("csv", data_files={"train": remote}, split="train")
    ctx.equal("remote csv rows", len(remote_dataset), 5)

    hf_dataset = load_dataset("csv", data_files={
        "train": "hf://datasets/lhoestq/demo1/data/test.csv"}, split="train")
    ctx.equal("hf:// csv rows", len(hf_dataset), 5)
    return {"workflow": "load_dataset for csv/json/nested-json/parquet/arrow, remote HTTP and hf:// files"}


@scenario(HUB + "in-memory-data")
def in_memory_data(ctx):
    import pandas as pd
    from datasets import Dataset, IterableDataset

    ctx.equal("from_dict", Dataset.from_dict({"a": [1, 2, 3]})["a"], [1, 2, 3])
    ctx.equal("from_list", Dataset.from_list([{"a": 1}, {"a": 2}, {"a": 3}])["a"], [1, 2, 3])

    def my_gen():
        for i in range(1, 4):
            yield {"a": i}

    ctx.equal("from_generator", Dataset.from_generator(my_gen)["a"], [1, 2, 3])
    dataframe = pd.DataFrame({"a": [1, 2, 3]})
    from_pandas = Dataset.from_pandas(dataframe)
    ctx.equal("from_pandas rows", len(from_pandas), 3)

    shards = []
    for index in range(4):
        path = ctx.path("shards", f"data{index}.txt")
        path.write_text("".join(f"line {index}-{line}\n" for line in range(3)))
        shards.append(str(path))

    def gen(shards):
        for path in shards:
            with open(path) as handle:
                for line in handle:
                    yield {"line": line.strip()}

    iterable = IterableDataset.from_generator(gen, gen_kwargs={"shards": shards})
    iterable = iterable.shuffle(seed=42, buffer_size=1_000)
    rows = list(iterable.take(6))
    ctx.equal("sharded generator rows", len(rows), 6)
    ctx.check("sharded generator fields", sorted(rows[0]), ["line"])

    from torch.utils.data import DataLoader

    dataloader = DataLoader(iterable.with_format("torch"), num_workers=2, batch_size=None)
    first = next(iter(dataloader))
    ctx.check("dataloader batch", {"line": str(first["line"])})
    return {"workflow": "Dataset.from_dict/from_list/from_generator/from_pandas and sharded IterableDataset DataLoader"}


@scenario(HUB + "offline")
def offline(ctx):
    from datasets import load_dataset

    # Populate the cache online first, then reload with the documented offline switch.
    warm = load_dataset("lhoestq/demo1", split="test")
    ctx.equal("warm cache rows", len(warm), 5)
    source = (
        "from datasets import load_dataset\n"
        "dataset = load_dataset('lhoestq/demo1', split='test')\n"
        "assert len(dataset) == 5\n"
        "print('offline rows', len(dataset))\n"
    )
    environment = dict(os.environ, HF_HUB_OFFLINE="1", HF_DATASETS_OFFLINE="1",
                       PYTHONPATH=os.pathsep.join(sys.path))
    completed = subprocess.run([sys.executable, "-c", source], capture_output=True, text=True,
                               env=environment, timeout=180)
    if completed.returncode != 0:
        raise AssertionError("offline reload failed: " + completed.stderr[-800:])
    ctx.check("offline reload", completed.stdout.strip().splitlines()[-1])
    return {"workflow": "load from cache with HF_HUB_OFFLINE=1"}


@scenario(HUB + "slice-splits")
def slice_splits(ctx):
    import datasets

    dataset = datasets.load_dataset("nyu-mll/glue", "mrpc", split="train")
    ctx.equal("train rows", len(dataset), 3668)

    train_test = datasets.load_dataset("nyu-mll/glue", "mrpc", split="train+validation")
    ctx.equal("train+validation rows", len(train_test), 3668 + 408)

    rows = datasets.load_dataset("nyu-mll/glue", "mrpc", split="train[10:20]")
    ctx.equal("train[10:20] rows", len(rows), 10)
    instruction = datasets.ReadInstruction("train", from_=10, to=20, unit="abs")
    ctx.equal("ReadInstruction rows", len(datasets.load_dataset("nyu-mll/glue", "mrpc", split=instruction)), 10)

    percent = datasets.load_dataset("nyu-mll/glue", "mrpc", split="train[:10%]")
    ctx.equal("train[:10%] rows", len(percent), 367)
    ctx.equal("ReadInstruction percent rows",
              len(datasets.load_dataset("nyu-mll/glue", "mrpc",
                                        split=datasets.ReadInstruction("train", to=10, unit="%"))), 367)

    combined = datasets.load_dataset("nyu-mll/glue", "mrpc", split="train[:10%]+train[-80%:]")
    ctx.check("train[:10%]+train[-80%] rows", len(combined))

    # pct1_dropremainder rounds each percentage down to whole 1% blocks; 3668 rows
    # therefore contribute 36 rows per percent, 72 for the documented [50%:52%].
    fifty_two = datasets.load_dataset(
        "nyu-mll/glue", "mrpc", split="train[50%:52%](pct1_dropremainder)")
    ctx.equal("pct1_dropremainder rows", len(fifty_two), 72)

    folds = datasets.load_dataset(
        "nyu-mll/glue", "mrpc",
        split=[f"train[{k}%:{k + 10}%]" for k in range(0, 20, 10)])
    ctx.equal("cross-validation folds", len(folds), 2)
    ctx.equal("fold sizes", [len(fold) for fold in folds], [367, 367])
    return {"workflow": "string and ReadInstruction slices, percentages, pct1_dropremainder, cross-validation"}


@scenario(HUB + "multiprocessing")
def multiprocessing(ctx):
    from datasets import load_dataset

    files = []
    for index in range(4):
        path = ctx.path("parts", f"part{index}.csv")
        path.write_text("value\n" + "".join(f"{index * 10 + row}\n" for row in range(5)))
        files.append(str(path))
    serial = load_dataset("csv", data_files=files, split="train")
    parallel = load_dataset("csv", data_files=files, split="train", num_proc=2)
    ctx.equal("num_proc rows", len(parallel), len(serial))
    ctx.equal("num_proc values", sorted(parallel["value"]), sorted(serial["value"]))

    prepared = load_dataset("nyu-mll/glue", "mrpc", num_proc=2)
    ctx.check("hub num_proc splits", {split: len(rows) for split, rows in prepared.items()})
    return {"workflow": "load_dataset(num_proc=2) for local shards and a Hub dataset"}
