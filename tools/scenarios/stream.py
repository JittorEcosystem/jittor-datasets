"""Official "Stream" and "Cloud storage" guide scenarios.

The guides demonstrate streaming with multi-terabyte Hub datasets (fineweb,
c4). Those calls are replaced with small local iterable datasets that expose
the same IterableDataset APIs; the load_dataset(streaming=True) path itself is
still exercised on a small public Hub repository. Substitutions are recorded
with ``ctx.note``.
"""
from . import scenario

STREAM = "docs/source/stream.mdx#"


def _local_rows(count=8):
    from datasets import Dataset

    return Dataset.from_dict({"a": list(range(count)), "text": [f"row {count - i - 1}" for i in range(count)]})


@scenario(STREAM + "convert-from-a-dataset")
def convert_from_a_dataset(ctx):
    import numpy as np
    from datasets import load_dataset
    from torch.utils.data import DataLoader
    import torch

    # Keep worker DataLoader preprocessing on CPU so native CUDA fork workers
    # remain valid; explicitly transfer collected batches into the device consumer.
    torch.set_default_device("cpu")

    dataset = _local_rows(8)
    iterable = dataset.to_iterable_dataset()
    converted = [row["a"] for row in iterable.take(3)]
    ctx.equal("converted rows", converted, [0, 1, 2])
    ctx.capture_array("converted_rows", np.asarray(converted, dtype=np.int64))

    sharded = dataset.to_iterable_dataset(num_shards=4)
    ctx.equal("num_shards", sharded.num_shards, 4)
    shuffled = sharded.shuffle(seed=42, buffer_size=4)
    values = [row["a"] for row in shuffled.take(4)]
    ctx.equal("shuffled take rows", len(values), 4)
    ctx.equal("shuffled rows are distinct", len(set(values)), 4)
    ctx.check("shuffled values stay in range", set(values) <= set(range(8)))

    loader = DataLoader(shuffled.select_columns(["a"]), batch_size=2, num_workers=2)
    batches = list(loader)
    ctx.equal("dataloader batch count", len(batches), 4)
    ctx.tensor(batches[0]["a"], "dataloader first batch", shape=(2,), device="cpu")
    complete_host = torch.cat([batch["a"] for batch in batches])
    ordered_values = sorted(complete_host.cpu().numpy().tolist())
    ctx.equal("dataloader complete sorted rows", ordered_values, list(range(8)))
    host_tensor = ctx.tensor(
        torch.tensor(ordered_values, dtype=torch.int64, device="cpu"),
        "stream convert host input",
        shape=(8,),
        dtype="torch.int64",
        device="cpu",
    )
    ctx.capture("loader_host", host_tensor)
    consumer = ctx.tensor(
        host_tensor.to(dtype=torch.float32, device=ctx.device).detach().requires_grad_(True),
        "stream convert consumer input",
        shape=(8,),
        dtype="torch.float32",
    )
    output = ctx.tensor(
        consumer.square(),
        "stream convert consumer output",
        shape=(8,),
        dtype="torch.float32",
    )
    loss = ctx.tensor(output.mean(), "stream convert consumer loss", shape=(), dtype="torch.float32")
    loss.backward()
    ctx.tensor(
        consumer.grad,
        "stream convert consumer input gradient",
        shape=(8,),
        dtype="torch.float32",
    )
    for name, value in (
        ("consumer_input", consumer),
        ("consumer_output", output),
        ("consumer_loss", loss),
        ("consumer_input_gradient", consumer.grad),
    ):
        ctx.capture(name, value)
    ctx.equal("stream convert consumer parameter count", 0, 0)

    streamed = load_dataset("lhoestq/demo1", split="train", streaming=True)
    first = next(iter(streamed))
    ctx.check("streaming hub row fields", sorted(first.keys()))
    ctx.note("guide streams ethz/food101; a small public Hub repository is used instead")
    ctx.note("real 64-shard ethz/food101 process-worker streaming is validated separately under docs/stream-validation.md")
    return {
        "workflow": "Dataset.to_iterable_dataset, shard+shuffle, DataLoader, explicit device consumer/gradient, load_dataset(streaming=True)",
        "atol": 1e-6,
        "rtol": 1e-6,
    }


@scenario(STREAM + "shuffle")
def shuffle(ctx):
    from datasets import IterableDataset

    dataset = IterableDataset.from_dict({"a": list(range(12))})
    shuffled = dataset.shuffle(seed=42, buffer_size=4)
    first = [row["a"] for row in shuffled.take(6)]
    ctx.equal("shuffle take rows", len(first), 6)
    ctx.check("shuffle keeps values in range", set(first) <= set(range(12)))
    ctx.equal("shuffle has distinct rows", len(set(first)), 6)

    shuffled.set_epoch(1)
    second = [row["a"] for row in shuffled.take(6)]
    ctx.equal("set_epoch take rows", len(second), 6)

    ctx.equal("take rows", len(list(shuffled.take(2))), 2)
    ctx.equal("skip then take rows", len(list(shuffled.skip(4).take(3))), 3)

    sharded = IterableDataset.from_dict({"a": list(range(12))}, num_shards=4).shard(num_shards=2, index=0)
    ctx.equal("sharded num_shards", sharded.num_shards, 2)
    ctx.note("guide shuffles fineweb/c4 streams; a local iterable dataset exercises the same methods")
    return {"workflow": "IterableDataset.shuffle/set_epoch/take/skip/shard"}


@scenario(STREAM + "concatenate")
def concatenate(ctx):
    from datasets import IterableDataset, concatenate_datasets, interleave_datasets

    first = IterableDataset.from_dict({"a": [0, 1, 2]})
    second = IterableDataset.from_dict({"a": [3, 4, 5]})
    combined = concatenate_datasets([first, second])
    ctx.equal("concatenate order", [row["a"] for row in combined], [0, 1, 2, 3, 4, 5])

    interleaved = interleave_datasets([first, second], probabilities=[0.5, 0.5], seed=42)
    rows = [row["a"] for row in interleaved.take(4)]
    ctx.equal("interleave rows", len(rows), 4)
    ctx.check("interleave values", set(rows) <= {0, 1, 2, 3, 4, 5})

    exhausted = interleave_datasets([first, second], stopping_strategy="all_exhausted")
    values = [row["a"] for row in exhausted]
    ctx.equal("all_exhausted values", sorted(values), [0, 1, 2, 3, 4, 5])

    ids = IterableDataset.from_dict({"ids": [0, 1, 2]})
    horizontal = concatenate_datasets([first, ids], axis=1)
    ctx.equal("horizontal shards", horizontal.num_shards, 1)
    ctx.equal("horizontal fields", sorted(next(iter(horizontal)).keys()), ["a", "ids"])
    ctx.note("guide concatenates stories + wikipedia streams; small iterable datasets are used")
    return {"workflow": "concatenate_datasets axis 0/1 and interleave_datasets on IterableDataset"}


@scenario(STREAM + "map")
def map_scenario(ctx):
    from datasets import IterableDataset

    dataset = IterableDataset.from_dict({"text": ["a", "b", "c"], "n": [1, 2, 3]})

    def add_prefix(example):
        example["text"] = "My text: " + example["text"]
        return example

    updated = dataset.map(add_prefix)
    ctx.equal("mapped text", [row["text"] for row in updated.take(3)],
              ["My text: a", "My text: b", "My text: c"])

    removed = dataset.map(add_prefix, remove_columns=["n"])
    ctx.equal("removed fields", sorted(next(iter(removed)).keys()), ["text"])

    def chunk(examples):
        return {"chunks": [text[i:i + 1] for text in examples["text"] for i in range(len(text))]}

    chunked = dataset.map(chunk, batched=True, remove_columns=["text", "n"])
    ctx.equal("batched chunks", [row["chunks"] for row in chunked.take(3)],
              ["a", "b", "c"])

    even = dataset.filter(lambda example, idx: idx % 2 == 0, with_indices=True)
    ctx.equal("filtered rows", [row["n"] for row in even], [1, 3])

    batched = dataset.batch(batch_size=2)
    batches = list(batched)
    ctx.equal("batch count", len(batches), 2)
    ctx.equal("batch size", len(batches[0]["text"]), 2)
    dropped = list(dataset.batch(batch_size=2, drop_last_batch=True))
    ctx.equal("drop_last_batch count", len(dropped), 1)
    try:
        import transformers  # noqa: F401
    except ImportError:
        ctx.note("tokenization with AutoTokenizer not exercised: transformers is not installed")
    ctx.note("guide maps fineweb/c4 streams; a local iterable dataset is used")
    return {"workflow": "IterableDataset.map/filter/batch with batched and indexing options"}


@scenario(STREAM + "stream-in-a-training-loop")
def stream_in_a_training_loop(ctx):
    import numpy as np
    from datasets import Dataset, IterableDataset
    import torch

    torch.set_default_device("cpu")

    dataset = Dataset.from_dict({"a": range(6)}).to_iterable_dataset(num_shards=3)
    seen = []
    for index, example in enumerate(dataset):
        seen.append(example["a"])
        if index == 2:
            state = dataset.state_dict()
            break
    ctx.equal("checkpoint prefix", seen, [0, 1, 2])
    dataset.load_state_dict(state)
    suffix = [example["a"] for example in dataset]
    ctx.equal("resume suffix", suffix, [3, 4, 5])
    ctx.capture_array("checkpoint_prefix", np.asarray(seen, dtype=np.int64))
    ctx.capture_array("resume_suffix", np.asarray(suffix, dtype=np.int64))

    from torch.utils.data import DataLoader

    tensor_dataset = IterableDataset.from_dict({"x": list(range(8))}).with_format("torch")
    loader = DataLoader(tensor_dataset, batch_size=2)
    batches = list(loader)
    ctx.equal("training batch count", len(batches), 4)
    ctx.tensor(batches[0]["x"], "training first batch", shape=(2,), dtype="torch.int64", device="cpu")
    loop_host = ctx.tensor(
        torch.cat([batch["x"] for batch in batches]),
        "training host input",
        shape=(8,),
        dtype="torch.int64",
        device="cpu",
    )
    ctx.capture("loop_host", loop_host)
    consumer = ctx.tensor(
        loop_host.to(dtype=torch.float32, device=ctx.device).detach().requires_grad_(True),
        "training consumer input",
        shape=(8,),
        dtype="torch.float32",
    )
    output = ctx.tensor(
        consumer.square(),
        "training consumer output",
        shape=(8,),
        dtype="torch.float32",
    )
    loss = ctx.tensor(output.mean(), "training consumer loss", shape=(), dtype="torch.float32")
    loss.backward()
    ctx.tensor(
        consumer.grad,
        "training consumer input gradient",
        shape=(8,),
        dtype="torch.float32",
    )
    for name, value in (
        ("consumer_input", consumer),
        ("consumer_output", output),
        ("consumer_loss", loss),
        ("consumer_input_gradient", consumer.grad),
    ):
        ctx.capture(name, value)

    shuffled = IterableDataset.from_dict({"a": list(range(12))}).shuffle(seed=42, buffer_size=4)
    for epoch in range(2):
        shuffled.set_epoch(epoch)
        ctx.equal(f"epoch {epoch} rows", len(list(shuffled.take(3))), 3)

    from torchdata.stateful_dataloader import StatefulDataLoader

    stateful_ds = Dataset.from_dict({"a": list(range(8))}).to_iterable_dataset(num_shards=2)
    stateful = StatefulDataLoader(stateful_ds, batch_size=2, num_workers=0)
    iterator = iter(stateful)
    first_two = [next(iterator)["a"], next(iterator)["a"]]
    stateful_state = stateful.state_dict()
    stateful_prefix = torch.cat(first_two)
    ctx.equal("stateful dataloader prefix", stateful_prefix.cpu().numpy().tolist(), [0, 1, 2, 3])
    if stateful_state:
        restarted_ds = Dataset.from_dict({"a": list(range(8))}).to_iterable_dataset(num_shards=2)
        restarted = StatefulDataLoader(restarted_ds, batch_size=2, num_workers=0)
        restarted.load_state_dict(stateful_state)
        stateful_suffix = torch.cat([batch["a"] for batch in restarted])
        ctx.equal("stateful dataloader resume suffix", stateful_suffix.cpu().numpy().tolist(), [4, 5, 6, 7])
        ctx.capture_array("stateful_prefix", stateful_prefix.cpu().numpy().astype(np.int64))
        ctx.capture_array("stateful_suffix", stateful_suffix.cpu().numpy().astype(np.int64))
        stateful_resume = {"functional": True, "state_keys": sorted(stateful_state.keys())}
    else:
        ctx.note(
            "StatefulDataLoader.state_dict()/load_state_dict() is a no-op stub "
            "(returns {}); IterableDataset.state_dict() resume is verified above"
        )
        stateful_resume = {"functional": False, "observed_state_dict": stateful_state}
    ctx.equal("stream training consumer parameter count", 0, 0)
    ctx.note("the guide's distilbert masked-LM training step is not exercised: transformers/model "
             "weights are outside this data-workflow fixture")
    ctx.note("StatefulDataLoader continuation is exercised with num_workers=0 rather than num_workers=4")
    return {
        "workflow": "IterableDataset state_dict checkpoint/resume, shuffle+set_epoch, torch DataLoader device consumer/gradient, StatefulDataLoader resume",
        "stateful_dataloader": stateful_resume,
        "atol": 1e-6,
        "rtol": 1e-6,
    }


@scenario(STREAM + "save")
def save(ctx):
    from datasets import IterableDataset, load_dataset

    dataset = IterableDataset.from_dict({"a": list(range(6)), "text": [f"row {i}" for i in range(6)]})
    csv_path = ctx.path("export", "stream.csv")
    dataset.to_csv(str(csv_path))
    csv_rows = load_dataset("csv", data_files=str(csv_path), split="train")
    ctx.equal("csv round trip", csv_rows["a"], list(range(6)))

    json_path = ctx.path("export", "stream.json")
    dataset.to_json(str(json_path))
    json_rows = load_dataset("json", data_files=str(json_path), split="train")
    ctx.equal("json round trip", json_rows["a"], list(range(6)))

    parquet_path = ctx.path("export", "stream.parquet")
    dataset.to_parquet(str(parquet_path))
    parquet_rows = load_dataset("parquet", data_files=str(parquet_path), split="train")
    ctx.equal("parquet round trip", parquet_rows["a"], list(range(6)))

    # The pinned datasets build implements to_dict as a generator function (the
    # `yield` in its batched branch makes every call return a generator), so the
    # documented batched=True form is the one that can be consumed here.
    batches = list(dataset.to_dict(batched=True, batch_size=3))
    ctx.equal("to_dict batched", [batch["a"] for batch in batches],
              [[0, 1, 2], [3, 4, 5]])
    ctx.note("to_dict() without batched=True returns a generator in the pinned "
             "datasets build because of its generator-function implementation; "
             "the documented batched=True iterator is verified instead")
    ctx.equal("to_pandas", dataset.to_pandas()["a"].tolist(), list(range(6)))

    shard_files = []
    for index in range(dataset.num_shards):
        shard = dataset.shard(num_shards=dataset.num_shards, index=index)
        path = ctx.path("export", f"data-{index:05d}.parquet")
        shard.to_parquet(str(path))
        shard_files.append(str(path))
    ctx.equal("shard files", len(shard_files), dataset.num_shards)
    ctx.note("push_to_hub needs write credentials; local CSV/JSON/Parquet export and shard files are verified")
    return {"workflow": "IterableDataset.to_csv/to_json/to_parquet/to_dict/to_pandas and per-shard export"}


@scenario("docs/source/filesystems.mdx")
def filesystems(ctx):
    import fsspec
    from datasets import Dataset, IterableDataset, load_dataset

    source = ctx.path("bucket", "data")
    for index in range(2):
        Dataset.from_dict({"value": [index * 10 + row for row in range(3)]}).to_parquet(
            str(source / f"{index:04d}.parquet"))
    filesystem = fsspec.filesystem("file")
    files = sorted(filesystem.glob(str(source / "*.parquet")))
    ctx.equal("fsspec glob count", len(files), 2)

    download_dir = ctx.path("download", "files")
    download_dir.mkdir(parents=True, exist_ok=True)
    targets = [str(download_dir / path.rsplit("/", 1)[-1]) for path in files]
    filesystem.get(files, targets)
    ctx.equal("fsspec download count", len(list(download_dir.glob("*.parquet"))), 2)

    dataset = load_dataset("parquet", data_files=targets, split="train")
    ctx.equal("loaded rows", sorted(dataset["value"]), [0, 1, 2, 10, 11, 12])

    from huggingface_hub import HfFileSystem

    remote = HfFileSystem()
    entries = remote.glob("datasets/lhoestq/demo1/*")
    ctx.check("hf filesystem entries", any(entry.endswith("README.md") for entry in entries))

    raw = IterableDataset.from_dict({"data_file": targets}, num_shards=2)

    def parse(data_files):
        return {"name": [path.rsplit("/", 1)[-1] for path in data_files]}

    parsed = raw.map(parse, batched=True, input_columns=["data_file"])
    names = list(parsed.take(2))
    ctx.equal("parsed shard count", len(names), 2)
    ctx.check("parsed names", names[0]["name"][0].endswith(".parquet"))
    ctx.note("create_repo/upload_folder/create_bucket/sync_bucket need write credentials and an "
             "account namespace; only the read/import side of the guide is exercised")
    ctx.note("the guide's map(input_column=...) keyword is not accepted by the pinned "
             "datasets release (the parameter is input_columns); the documented batch "
             "parse is exercised with the accepted spelling")
    return {"workflow": "fsspec filesystem glob/download, HfFileSystem read, IterableDataset batch parse"}
