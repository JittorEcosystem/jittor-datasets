"""Official "Use with PyTorch" guide scenario."""
import numpy as np

from . import scenario

TASK = "docs/source/use_with_pytorch.mdx"


@scenario(TASK)
def use_with_pytorch(ctx):
    import torch
    from datasets import Array2D, ClassLabel, Dataset, Features, Image, load_from_disk
    from torch.utils.data import DataLoader

    # Make every implicitly created tensor follow the runtime device, so the
    # CUDA evidence is produced by real device placement rather than defaults.
    torch.set_default_device(ctx.device)
    device = torch.device(ctx.device)
    dataset = Dataset.from_dict({"data": [[1, 2], [3, 4]]}).with_format("torch", device=device)
    ctx.tensor(dataset[0]["data"], "row tensor", shape=(2,))
    ctx.tensor(dataset[:2]["data"], "batch tensor", shape=(2, 2))

    fixed = Dataset.from_dict({"data": [[[1, 2], [3, 4]], [[5, 6], [7, 8]]]}).with_format("torch")
    ctx.tensor(fixed[0]["data"], "fixed nd array", shape=(2, 2))
    varying = Dataset.from_dict({"data": [[[1, 2], [3]], [[4, 5, 6], [7, 8]]]}).with_format("torch")
    row = varying[0]["data"]
    ctx.equal("varying shapes", [tuple(item.shape) for item in row], [(2,), (1,)])

    array_features = Features({"data": Array2D(shape=(2, 2), dtype="int32")})
    arrayed = Dataset.from_dict({"data": [[[1, 2], [3, 4]], [[5, 6], [7, 8]]]},
                                features=array_features).with_format("torch")
    ctx.tensor(arrayed[:2]["data"], "Array2D batch", shape=(2, 2, 2))

    labels = Dataset.from_dict({"label": [0, 0, 1]},
                               features=Features({"label": ClassLabel(names=["negative", "positive"])}))
    ctx.tensor(labels.with_format("torch")[:3]["label"], "class label tensor", shape=(3,))

    from PIL import Image as PILImage

    image_path = ctx.path("images", "sample.png")
    PILImage.new("RGB", (16, 12), (255, 0, 0)).save(image_path)
    images = Dataset.from_dict({"image": [str(image_path)] * 2},
                               features=Features({"image": Image()})).with_format("torch")
    image = images[0]["image"]
    ctx.tensor(image, "decoded image tensor", shape=(3, 12, 16))
    ctx.tensor(images[:2]["image"], "decoded image batch", shape=(2, 3, 12, 16))

    numpy_data = np.random.rand(16)
    numpy_label = np.random.randint(0, 2, size=16)
    data = Dataset.from_dict({"data": numpy_data, "label": numpy_label}).with_format("torch")
    loader = DataLoader(data, batch_size=4)
    batches = list(loader)
    ctx.equal("dataloader batches", len(batches), 4)
    ctx.tensor(batches[0]["data"], "dataloader data", shape=(4,))
    ctx.tensor(batches[0]["label"], "dataloader label", shape=(4,))

    directory = ctx.path("disk", "saved")
    Dataset.from_dict({"data": np.arange(10_000)}).save_to_disk(str(directory))
    reloaded = load_from_disk(str(directory)).with_format("torch")
    parallel = DataLoader(reloaded, batch_size=32, num_workers=2)
    first_batch = next(iter(parallel))
    ctx.tensor(first_batch["data"], "worker dataloader batch", shape=(32,))

    iterable = Dataset.from_dict({"data": np.arange(128)}).to_iterable_dataset(num_shards=4)
    streaming = DataLoader(iterable, batch_size=32)
    streamed = next(iter(streaming))
    ctx.tensor(streamed["data"], "streamed dataloader batch", shape=(32,))

    from datasets.distributed import split_dataset_by_node

    sharded = split_dataset_by_node(Dataset.from_dict({"data": list(range(10))}),
                                    rank=0, world_size=2)
    other = split_dataset_by_node(Dataset.from_dict({"data": list(range(10))}),
                                  rank=1, world_size=2)
    ctx.equal("distributed rank sizes", [len(sharded), len(other)], [5, 5])

    try:
        from torchdata.stateful_dataloader import StatefulDataLoader
    except Exception as error:
        ctx.note("StatefulDataLoader checkpoint/resume not exercised: "
                 f"{type(error).__name__}: {error}")
    else:
        loader = StatefulDataLoader(
            Dataset.from_dict({"data": np.arange(64)}).to_iterable_dataset(num_shards=2),
            batch_size=8)
        state = loader.state_dict()
        partial = next(iter(loader))
        loader.load_state_dict(state)
        ctx.tensor(partial["data"], "stateful dataloader batch", shape=(8,))
    return {"workflow": "torch format device placement, nd arrays, feature tensors, DataLoader, "
                        "workers, streaming, distributed split, checkpoint"}
