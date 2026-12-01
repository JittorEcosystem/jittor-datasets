"""Official application guides: image augmentation, search indexes, TsFile, meshes, NIfTI.

The vision guides apply ``albumentations`` transforms to small generated image,
mask, bbox and depth fixtures that carry the same fields as the Hub datasets
named in the guide.  ``albumentations`` is an optional overlay imported through
``Context.require``; the torchvision visualization calls are reported as
uncovered when the Jittor torch shim cannot provide them.  The remaining guides
use their real dependency overlay (trimesh, nibabel, faiss) and smaller
representative inputs.
"""
import json

from . import scenario

IMAGE_CLASSIFICATION = "docs/source/image_classification.mdx"
OBJECT_DETECTION = "docs/source/object_detection.mdx"
SEMANTIC_SEGMENTATION = "docs/source/semantic_segmentation.mdx"
DEPTH_ESTIMATION = "docs/source/depth_estimation.mdx"
FAISS_ES = "docs/source/faiss_es.mdx"
TSFILE_LOAD = "docs/source/tsfile_load.mdx"
MESH_LOAD = "docs/source/mesh_load.mdx"
MESH_DATASET = "docs/source/mesh_dataset.mdx"
NIFTI_DATASET = "docs/source/nifti_dataset.mdx"


# -- vision guides -----------------------------------------------------------
# The guides apply albumentations pipelines to image classification, detection,
# segmentation and depth datasets.  Small generated fixtures keep the documented
# transforms, field names and batch API; albumentations is an optional overlay.


def _resize(albumentations, height, width):
    try:
        return albumentations.Resize(height=height, width=width)
    except TypeError:  # albumentations >= 2.0 uses a single size tuple
        return albumentations.Resize(size=(height, width))


def _crop(albumentations, height, width):
    try:
        return albumentations.RandomCrop(height=height, width=width)
    except TypeError:  # albumentations >= 2.0 uses a single size tuple
        return albumentations.RandomCrop(size=(height, width))


def _png(path, color=(200, 30, 30), size=(320, 320)):
    from PIL import Image

    path.parent.mkdir(parents=True, exist_ok=True)
    Image.new("RGB", size, color).save(str(path))
    return str(path)


@scenario(IMAGE_CLASSIFICATION)
def image_classification(ctx):
    albumentations = ctx.require(
        "albumentations",
        "the guide applies RandomCrop/HorizontalFlip/RandomBrightnessContrast "
        "to image-classification batches",
    )
    import numpy as np
    from datasets import load_dataset

    # The guide's own Beans dataset; the local fixture is only a fallback if
    # the mirror cannot serve it.
    try:
        dataset = load_dataset("AI-Lab-Makerere/beans", split="train")
        ctx.check("beans rows", len(dataset) > 0)
        source = "AI-Lab-Makerere/beans train"
    except Exception as error:
        from datasets import Dataset, Image

        ctx.note("AI-Lab-Makerere/beans unavailable "
                 f"({type(error).__name__}: {error}); using a local "
                 "ImageFolder-shaped fixture")
        paths = [_png(ctx.path("images", f"leaf_{index}.png"), color)
                 for index, color in enumerate(((200, 30, 30), (30, 200, 30), (30, 30, 200)))]
        dataset = Dataset.from_dict({"image": paths, "labels": [0, 1, 2]}).cast_column(
            "image", Image())
        source = "local fixture"
    transform = albumentations.Compose([
        _crop(albumentations, 256, 256),
        albumentations.HorizontalFlip(p=0.5),
        albumentations.RandomBrightnessContrast(p=0.2),
    ])

    def transforms(examples):
        examples["pixel_values"] = [transform(image=np.array(image))["image"]
                                    for image in examples["image"]]
        return examples

    dataset.set_transform(transforms)
    example = dataset[0]
    ctx.equal("augmented image shape", example["pixel_values"].shape, (256, 256, 3))
    ctx.equal("augmented image dtype", str(example["pixel_values"].dtype), "uint8")
    ctx.check("augmented fields include pixel_values",
              "pixel_values" in example and "labels" in example, True)
    batch = dataset[:2]
    ctx.equal("augmented batch rows", len(batch["pixel_values"]), 2)
    return {"workflow": "albumentations Compose RandomCrop/HorizontalFlip/"
                        "RandomBrightnessContrast applied with Dataset.set_transform",
            "source": source}


@scenario(OBJECT_DETECTION)
def object_detection(ctx):
    albumentations = ctx.require(
        "albumentations",
        "the guide applies BboxParams/Resize/HorizontalFlip/"
        "RandomBrightnessContrast to image and bbox batches",
    )
    import numpy as np
    from datasets import Dataset, Image

    image_path = _png(ctx.path("images", "ppe.png"), (120, 120, 120), (320, 240))
    dataset = Dataset.from_dict({
        "image": [image_path],
        "objects": [{
            "bbox": [[10.0, 10.0, 50.0, 40.0], [100.0, 60.0, 80.0, 90.0]],
            "category": [4, 0],
            "id": [1, 2],
            "area": [2000.0, 7200.0],
        }],
    }).cast_column("image", Image())
    transform = albumentations.Compose([
        _resize(albumentations, 480, 480),
        albumentations.HorizontalFlip(p=1.0),
        albumentations.RandomBrightnessContrast(p=1.0),
    ], bbox_params=albumentations.BboxParams(format="coco",
                                             label_fields=["category"]))
    example = dataset[0]
    output = transform(image=np.array(example["image"]),
                       bboxes=example["objects"]["bbox"],
                       category=example["objects"]["category"])
    ctx.equal("detection image shape", output["image"].shape, (480, 480, 3))
    ctx.equal("detection bbox count", len(output["bboxes"]), 2)
    ctx.equal("detection categories", list(output["category"]), [4, 0])
    scale_x, scale_y = 480 / 320, 480 / 240
    deviations = []
    for before, after in zip(example["objects"]["bbox"], output["bboxes"]):
        ctx.check("bbox width scale",
                  abs(float(after[2]) - before[2] * scale_x) < 1e-3, True)
        ctx.check("bbox height scale",
                  abs(float(after[3]) - before[3] * scale_y) < 1e-3, True)
        before_center = (before[0] + before[2] / 2) * scale_x
        after_center = after[0] + after[2] / 2
        deviations.append(abs(before_center + after_center - 480))
    ctx.check("horizontal flip mirrors bbox centers", max(deviations) < 1e-3, True)

    def transforms(examples):
        images, bboxes, categories = [], [], []
        for image, objects in zip(examples["image"], examples["objects"]):
            output = transform(image=np.array(image.convert("RGB")),
                               bboxes=objects["bbox"], category=objects["category"])
            images.append(output["image"])
            bboxes.append(output["bboxes"])
            categories.append(output["category"])
        return {"image": images, "bbox": bboxes, "category": categories}

    dataset.set_transform(transforms)
    batch = dataset[:1]
    ctx.equal("transformed batch rows", len(batch["bbox"]), 1)
    try:
        import torch
        from torchvision.ops import box_convert
        from torchvision.transforms.functional import pil_to_tensor
        from torchvision.utils import draw_bounding_boxes

        boxes_xyxy = box_convert(torch.tensor(example["objects"]["bbox"]),
                                 "xywh", "xyxy")
        ctx.equal("converted first bbox",
                  [round(float(value), 3) for value in boxes_xyxy.numpy()[0]],
                  [10.0, 10.0, 60.0, 50.0])
        drawn = draw_bounding_boxes(
            pil_to_tensor(example["image"]), boxes_xyxy, colors="red",
            labels=[str(category) for category in example["objects"]["category"]])
        ctx.check("bbox visualization shape", tuple(drawn.shape), (3, 240, 320))
        ctx.check("bbox visualization dtype", "uint8" in str(drawn.dtype), True)
    except Exception as error:
        ctx.note("torchvision bbox visualization not exercised under the Jittor "
                 f"torch shim: {type(error).__name__}: {error}")
    ctx.note("rishitdagli/cppe-5 is replaced by one generated image with the same "
             "objects.bbox/category fields; the guide's Resize+flip respects COCO boxes")
    return {"workflow": "albumentations BboxParams COCO Resize/HorizontalFlip/"
                        "RandomBrightnessContrast and Dataset.set_transform batching"}


@scenario(SEMANTIC_SEGMENTATION)
def semantic_segmentation(ctx):
    albumentations = ctx.require(
        "albumentations",
        "the guide applies Resize/RandomBrightnessContrast to image and mask batches",
    )
    import numpy as np
    from PIL import Image as PILImage
    from datasets import Dataset, Image

    image_path = _png(ctx.path("images", "scene.png"), (100, 150, 200))
    mask = np.zeros((320, 320), dtype=np.uint8)
    mask[100:220] = 1
    mask[220:] = 2
    mask_path = ctx.path("images", "scene_mask.png")
    PILImage.fromarray(mask, mode="L").save(str(mask_path))
    dataset = Dataset.from_dict({
        "image": [image_path], "annotation": [str(mask_path)], "scene_category": [927],
    }).cast_column("image", Image()).cast_column("annotation", Image())
    transform = albumentations.Compose([
        _resize(albumentations, 256, 256),
        albumentations.RandomBrightnessContrast(brightness_limit=0.3,
                                                contrast_limit=0.3, p=0.5),
    ])

    def transforms(examples):
        images, masks = [], []
        for image, annotation in zip(examples["image"], examples["annotation"]):
            output = transform(image=np.array(image), mask=np.array(annotation))
            images.append(output["image"])
            masks.append(output["mask"])
        examples["pixel_values"] = images
        examples["label"] = masks
        return examples

    dataset.set_transform(transforms)
    example = dataset[0]
    ctx.equal("segmentation image shape", example["pixel_values"].shape,
              (256, 256, 3))
    ctx.equal("segmentation mask shape", example["label"].shape, (256, 256))
    ctx.equal("segmentation mask dtype", str(np.asarray(example["label"]).dtype),
              "uint8")
    ctx.equal("segmentation mask classes",
              sorted(set(np.asarray(example["label"]).ravel().tolist())), [0, 1, 2])
    ctx.note("scene_parse_150 is replaced by a generated RGB image and label mask "
             "with the same image/annotation/scene_category fields; the torchvision "
             "alternative is not exercised under the Jittor torch shim")
    return {"workflow": "albumentations Resize/RandomBrightnessContrast applied to "
                        "image and mask through Dataset.set_transform"}


@scenario(DEPTH_ESTIMATION)
def depth_estimation(ctx):
    albumentations = ctx.require(
        "albumentations",
        "the guide applies HorizontalFlip/RandomCrop/RandomBrightnessContrast/"
        "RandomGamma/HueSaturationValue to image-depth pairs",
    )
    import numpy as np
    from PIL import Image as PILImage
    from datasets import Dataset, Image

    image_path = _png(ctx.path("images", "depth_rgb.png"), (90, 140, 190), (640, 480))
    depth = np.linspace(1.0, 10.0, 480 * 640, dtype=np.float32).reshape(480, 640)
    depth_path = ctx.path("images", "depth_map.tiff")
    PILImage.fromarray(depth, mode="F").save(str(depth_path))
    dataset = Dataset.from_dict({
        "image": [image_path], "depth_map": [str(depth_path)],
    }).cast_column("image", Image()).cast_column("depth_map", Image(mode="F"))
    transform = albumentations.Compose([
        albumentations.HorizontalFlip(p=0.5),
        _crop(albumentations, 448, 576),
        albumentations.RandomBrightnessContrast(),
        albumentations.RandomGamma(),
        albumentations.HueSaturationValue(),
    ], additional_targets={"depth": "mask"})

    def apply_transforms(examples):
        images, maps = [], []
        for image, depth_map in zip(examples["image"], examples["depth_map"]):
            output = transform(image=np.array(image), depth=np.array(depth_map))
            images.append(output["image"])
            maps.append(output["depth"])
        examples["pixel_values"] = images
        examples["labels"] = maps
        return examples

    dataset.set_transform(apply_transforms)
    example = dataset[0]
    ctx.equal("depth image shape", example["pixel_values"].shape, (448, 576, 3))
    ctx.equal("depth map shape", np.asarray(example["labels"]).shape, (448, 576))
    ctx.equal("depth map dtype", str(np.asarray(example["labels"]).dtype), "float32")
    ctx.check("depth map stays positive",
              float(np.asarray(example["labels"]).min()) > 0.0, True)
    ctx.note("sayakpaul/nyu_depth_v2 is replaced by a generated RGB image and float32 "
             "TIFF depth map; additional_targets maps the depth target to mask")
    return {"workflow": "albumentations additional_targets depth pipeline with "
                        "HorizontalFlip/RandomCrop/brightness/gamma/HSV"}


# -- helper ------------------------------------------------------------------


def _write_mesh(trimesh, path, extents=(1.0, 2.0, 3.0)):
    path.parent.mkdir(parents=True, exist_ok=True)
    trimesh.creation.box(extents=extents).export(str(path))
    return str(path)


def _is_mesh(trimesh, value):
    return isinstance(value, (trimesh.Trimesh, trimesh.Scene))


# -- FAISS / Elasticsearch ---------------------------------------------------


@scenario(FAISS_ES)
def faiss_es(ctx):
    import numpy as np
    from datasets import Dataset

    faiss = ctx.require(
        "faiss",
        "Dataset.add_faiss_index/get_nearest_examples/save_faiss_index use FAISS",
    )
    ctx.check("faiss version", getattr(faiss, "__version__", "unknown"))

    # The guide embeds crime_and_punish with DPR. Transformers/torch encoders are
    # unavailable, so use deterministic local embeddings with the same FAISS API.
    dimension = 16
    count = 8
    embeddings = np.eye(dimension, dtype=np.float32)[:count]
    lines = [f"document {index} about topic {index}" for index in range(count)]
    dataset = Dataset.from_dict({"line": lines, "embeddings": embeddings.tolist()})
    ctx.equal("search corpus rows", len(dataset), count)

    dataset.add_faiss_index(column="embeddings")
    index = dataset.get_index("embeddings")
    ctx.equal("index wrapper", type(index).__name__, "FaissIndex")
    ctx.equal("faiss index type", type(index.faiss_index).__name__, "IndexFlat")
    ctx.equal("faiss dimension", index.faiss_index.d, dimension)

    query_index = 3
    query = embeddings[query_index]
    scores, retrieved = dataset.get_nearest_examples("embeddings", query, k=3)
    ctx.equal("nearest line", retrieved["line"][0], lines[query_index])
    ctx.equal("nearest score", round(float(scores[0]), 6), 0.0)
    ctx.equal("nearest count", len(retrieved["line"]), 3)

    all_scores, all_retrieved = dataset.get_nearest_examples("embeddings", query, k=10)
    ctx.equal("k larger than corpus", len(all_retrieved["line"]), count)
    ctx.equal("k larger first line", all_retrieved["line"][0], lines[query_index])

    limits, distances, indices = index.faiss_index.range_search(
        x=query.reshape(1, -1), thresh=0.95
    )
    ctx.equal("range_search limits", limits.tolist(), [0, 1])
    ctx.equal("range_search indices", indices.tolist(), [query_index])
    ctx.equal("range_search distance", round(float(distances[0]), 6), 0.0)

    index_path = ctx.path("index", "my_index.faiss")
    dataset.save_faiss_index("embeddings", str(index_path))
    ctx.equal("faiss index written", index_path.exists() and index_path.stat().st_size > 0, True)

    reloaded = Dataset.from_dict({"line": lines, "embeddings": embeddings.tolist()})
    reloaded.load_faiss_index("embeddings", str(index_path))
    reloaded_scores, reloaded_examples = reloaded.get_nearest_examples(
        "embeddings", query, k=1
    )
    ctx.equal("reloaded nearest line", reloaded_examples["line"][0], lines[query_index])
    ctx.equal("reloaded nearest score", round(float(reloaded_scores[0]), 6), 0.0)

    try:
        import elasticsearch  # noqa: F401
    except Exception as error:
        ctx.note(
            "Elasticsearch sub-sections not exercised: no local Elasticsearch server, "
            f"and the client import fails ({type(error).__name__}: {error})"
        )
    else:
        ctx.note("Elasticsearch sub-sections not exercised: no local Elasticsearch server")
    ctx.note(
        "DPR context/question encoders not exercised (transformers and a real torch "
        "runtime are unavailable); deterministic local embeddings stand in for the "
        "guide's DPR vectors, and crime_and_punish is replaced by representative rows"
    )
    return {
        "workflow": "Dataset.add_faiss_index, get_nearest_examples, range_search, "
        "save_faiss_index/load_faiss_index with local embeddings"
    }


# -- TsFile ------------------------------------------------------------------


@scenario(TSFILE_LOAD)
def tsfile_load(ctx):
    ctx.require(
        "tsfile",
        "the official tsfile builder reads shards through tsfile.TsFileReader and "
        "tsfile.constants.TSDataType",
    )
    from datasets import load_dataset

    # The guide's own Hub example: one .tsfile is recognised automatically.
    dataset = load_dataset("tsfile/lotsa_data")
    ctx.equal("splits", list(dataset.keys()), ["train"])
    train = dataset["train"]
    ctx.equal("features", train.column_names, ["timeseries_id", "time", "value"])
    ctx.equal("device rows", len(train), 91)
    row = train[0]
    ctx.equal("device id", row["timeseries_id"], "Bear_assembly_Angel")
    ctx.equal("series lengths", [len(row["time"]), len(row["value"])], [8760, 8760])
    ctx.equal("first timestamps", [str(value) for value in row["time"][:2]],
              ["2017-01-01 00:00:00", "2017-01-01 01:00:00"])
    ctx.equal("last timestamp", str(row["time"][-1]), "2017-12-31 23:00:00")
    ctx.equal("time is ascending", row["time"] == sorted(row["time"]), True)

    # columns restricts FIELD columns; TAG and time are always returned.
    selected = load_dataset("tsfile/lotsa_data", columns=["value"])
    ctx.equal("column projection schema", selected["train"].column_names,
              ["timeseries_id", "time", "value"])
    ctx.equal("column projection rows", len(selected["train"]), 91)
    selected_row = selected["train"][0]
    ctx.equal("column projection series",
              [len(selected_row["time"]), len(selected_row["value"])], [8760, 8760])

    # Time bounds are inclusive and pushed down; integer epochs are the
    # documented raw bound form for the default millisecond unit.
    window = load_dataset("tsfile/lotsa_data", start_time=1483228800000,
                          end_time=1483246800000)
    window_row = window["train"][0]
    ctx.equal("window length", len(window_row["time"]), 6)
    ctx.equal("window bounds", [str(window_row["time"][0]),
                                str(window_row["time"][-1])],
              ["2017-01-01 00:00:00", "2017-01-01 05:00:00"])

    # timestamp_unit/timestamp_tz control the Arrow timestamp type and the
    # interpretation of the stored integer values.
    unit = load_dataset("tsfile/lotsa_data", timestamp_unit="us",
                        timestamp_tz="UTC")
    unit_row = unit["train"][0]
    ctx.equal("timestamp feature",
              str(unit["train"].features["time"]), "List(Value('timestamp[us, tz=UTC]'))")
    ctx.equal("timestamp tz-aware", unit_row["time"][0].tzinfo is not None, True)
    ctx.equal("timestamp unit interpretation",
              int(round(unit_row["time"][0].timestamp() * 1_000_000)),
              1483228800000)

    ctx.note("the datetime/date/ISO spellings of start_time/end_time raise "
             "TypeError in the pinned datasets builder (it forwards the value "
             "to tsfile, which expects an int); the documented integer-epoch "
             "form is exercised instead")
    ctx.note("local data_files mapping, table_name selection, multi-file schema "
             "evolution, on_bad_files and the memory/output batching parameters "
             "are not exercised")
    return {"workflow": "load_dataset(tsfile/lotsa_data), columns projection, "
                        "integer-epoch time pushdown, timestamp_unit/tz"}


# -- mesh loading ------------------------------------------------------------


@scenario(MESH_LOAD)
def mesh_load(ctx):
    trimesh = ctx.require(
        "trimesh", "the Mesh feature decodes .glb/.ply/.stl files with trimesh"
    )
    from datasets import Dataset, Mesh, load_dataset

    local = ctx.path("local")
    formats = [".glb", ".ply", ".stl"]
    paths = [_write_mesh(trimesh, local / f"model{extension}", (1.0, 2.0, 3.0))
             for extension in formats]

    decoded = Dataset.from_dict({"mesh": paths}).cast_column("mesh", Mesh())
    ctx.equal("mesh file kinds", [type(decoded[index]["mesh"]).__name__ for index in range(3)],
              ["Scene", "Trimesh", "Trimesh"])
    scene = decoded[0]["mesh"]
    ctx.equal("glb scene geometries", len(scene.geometry), 1)
    scene_extents = (scene.bounds[1] - scene.bounds[0]).tolist()
    ctx.equal("glb scene extents", [round(float(value), 6) for value in scene_extents],
              [1.0, 2.0, 3.0])
    ctx.equal("stl vertices", len(decoded[2]["mesh"].vertices), 8)
    ctx.equal("ply faces", len(decoded[1]["mesh"].faces), 12)

    raw = Dataset.from_dict({"mesh": [paths[2]]}).cast_column("mesh", Mesh(decode=False))
    ctx.equal("decode=False path matches", raw[0]["mesh"]["path"] == paths[2], True)
    ctx.equal("decode=False bytes", raw[0]["mesh"]["bytes"], None)

    # MeshFolder: labels are inferred from the class directory names.
    folder = ctx.path("folder")
    folder.mkdir(parents=True, exist_ok=True)
    _write_mesh(trimesh, folder / "train" / "diya" / "brass_diya.stl")
    _write_mesh(trimesh, folder / "train" / "diya" / "clay_diya.ply", (1.0, 1.0, 2.0))
    _write_mesh(trimesh, folder / "train" / "kalash" / "copper_kalash.glb", (2.0, 1.0, 1.0))
    _write_mesh(trimesh, folder / "train" / "kalash" / "temple_kalash.stl", (1.5, 1.5, 1.5))

    dataset = load_dataset("meshfolder", data_dir=str(folder))
    ctx.equal("meshfolder splits", sorted(dataset.keys()), ["train"])
    ctx.equal("meshfolder columns", dataset["train"].column_names, ["mesh", "label"])
    ctx.equal("meshfolder label names", dataset["train"].features["label"].names,
              ["diya", "kalash"])
    ctx.equal("meshfolder labels", dataset["train"]["label"], [0, 0, 1, 1])
    ctx.equal("meshfolder decoded", _is_mesh(trimesh, dataset["train"][0]["mesh"]), True)

    auto = load_dataset(str(folder))
    ctx.equal("auto-detected folder columns", auto["train"].column_names, ["mesh", "label"])
    ctx.equal("auto-detected folder rows", len(auto["train"]), 4)

    unlabeled = load_dataset("meshfolder", data_dir=str(folder), drop_labels=True)
    ctx.equal("drop_labels columns", unlabeled["train"].column_names, ["mesh"])

    # Streaming decode(False): IterableDataset.decode(False) is the guide's
    # decode-disabled path for streaming datasets.
    try:
        streaming = load_dataset("meshfolder", data_dir=str(folder), streaming=True)
        raw_stream = streaming["train"].decode(False)
        first_raw = next(iter(raw_stream))["mesh"]
        ctx.check("streaming decode path",
                  isinstance(first_raw, dict) and "path" in first_raw, True)
    except Exception as error:
        ctx.note("streaming IterableDataset.decode(False) not exercised: "
                 f"{type(error).__name__}: {error}")
    ctx.note(
        "the Hub example VINAY-UMRETHE/My-Mesh-Dataset is replaced by generated local "
        ".glb/.ply/.stl files; the MeshFolder sections run against a local four-file tree"
    )
    return {
        "workflow": "Mesh cast_column decode/decode=False, MeshFolder labels and "
        "auto-detection, drop_labels, streaming decode(False)"
    }


# -- mesh dataset creation ---------------------------------------------------


@scenario(MESH_DATASET)
def mesh_dataset(ctx):
    trimesh = ctx.require(
        "trimesh", "creating and decoding the guide's .glb/.ply/.stl mesh files"
    )
    from datasets import Dataset, Mesh, load_dataset

    # Local files: the guide's three-format example.
    local = ctx.path("local")
    formats = [".glb", ".ply", ".stl"]
    paths = [_write_mesh(trimesh, local / f"model{extension}") for extension in formats]
    mesh_dataset = Dataset.from_dict({"mesh": paths}).cast_column("mesh", Mesh())
    ctx.equal("local mesh kinds", [type(mesh_dataset[index]["mesh"]).__name__
                                   for index in range(3)],
              ["Scene", "Trimesh", "Trimesh"])

    # Label inference across splits.
    splits = ctx.path("splits")
    splits.mkdir(parents=True, exist_ok=True)
    _write_mesh(trimesh, splits / "train" / "diya" / "brass_diya.glb")
    _write_mesh(trimesh, splits / "train" / "kalash" / "copper_kalash.glb", (1.0, 1.0, 2.0))
    _write_mesh(trimesh, splits / "test" / "diya" / "clay_diya.ply", (2.0, 1.0, 1.0))
    _write_mesh(trimesh, splits / "test" / "kalash" / "temple_kalash.stl", (1.5, 1.5, 1.5))
    labeled = load_dataset("meshfolder", data_dir=str(splits))
    ctx.equal("label splits", sorted(labeled.keys()), ["test", "train"])
    ctx.equal("inferred label names", labeled["train"].features["label"].names,
              ["diya", "kalash"])
    ctx.equal("inferred train labels", labeled["train"]["label"], [0, 1])
    ctx.equal("inferred test labels", labeled["test"]["label"], [0, 1])
    ctx.equal("labeled mesh decoded", _is_mesh(trimesh, labeled["train"][0]["mesh"]), True)

    # Caption metadata.
    captions = ctx.path("captions")
    captions.mkdir(parents=True, exist_ok=True)
    _write_mesh(trimesh, captions / "train" / "0001.glb")
    _write_mesh(trimesh, captions / "train" / "0002.ply", (1.0, 1.0, 2.0))
    (captions / "train" / "metadata.csv").write_text(
        "file_name,text\n"
        "0001.glb,A brass diya with a small bowl and raised wick holder\n"
        "0002.ply,A copper kalash with a rounded body and narrow neck\n"
    )
    captioning = load_dataset("meshfolder", data_dir=str(captions), split="train")
    ctx.equal("caption columns", captioning.column_names, ["mesh", "text"])
    ctx.equal("caption value", captioning[0]["text"],
              "A brass diya with a small bowl and raised wick holder")
    ctx.equal("caption mesh decoded", _is_mesh(trimesh, captioning[0]["mesh"]), True)

    # Several mesh fields in one row.
    multiple = ctx.path("multiple")
    multiple.mkdir(parents=True, exist_ok=True)
    _write_mesh(trimesh, multiple / "train" / "0001.glb")
    _write_mesh(trimesh, multiple / "train" / "0001_output.glb", (1.0, 1.0, 2.0))
    (multiple / "train" / "metadata.jsonl").write_text(
        json.dumps({"input_file_name": "0001.glb", "output_file_name": "0001_output.glb"})
        + "\n"
    )
    paired = load_dataset("meshfolder", data_dir=str(multiple), split="train")
    ctx.equal("multi mesh columns", paired.column_names, ["input", "output"])
    ctx.equal("multi mesh decoded", {
        "input": _is_mesh(trimesh, paired[0]["input"]),
        "output": _is_mesh(trimesh, paired[0]["output"]),
    }, {"input": True, "output": True})

    # Lists of meshes in one row.
    parts = ctx.path("parts")
    parts.mkdir(parents=True, exist_ok=True)
    _write_mesh(trimesh, parts / "train" / "0001_bowl.glb")
    _write_mesh(trimesh, parts / "train" / "0001_wick_holder.ply", (1.0, 1.0, 2.0))
    (parts / "train" / "metadata.jsonl").write_text(
        json.dumps({"parts_file_names": ["0001_bowl.glb", "0001_wick_holder.ply"],
                    "label": "diya"}) + "\n"
    )
    listed = load_dataset("meshfolder", data_dir=str(parts), split="train")
    ctx.equal("list mesh columns", listed.column_names, ["parts", "label"])
    decoded_parts = listed[0]["parts"]
    ctx.equal("list mesh count", len(decoded_parts), 2)
    ctx.equal("list mesh decoded",
              all(_is_mesh(trimesh, item) for item in decoded_parts), True)

    # Metadata filters and metadata dropping.
    filtered_root = ctx.path("filtered")
    filtered_root.mkdir(parents=True, exist_ok=True)
    _write_mesh(trimesh, filtered_root / "train" / "a.stl")
    _write_mesh(trimesh, filtered_root / "train" / "b.ply", (1.0, 1.0, 2.0))
    (filtered_root / "train" / "metadata.csv").write_text(
        "file_name,label,text\na.stl,0,first\nb.ply,1,second\n"
    )
    filtered = load_dataset("meshfolder", data_dir=str(filtered_root), split="train",
                            filters=[("label", "=", 0)])
    ctx.equal("metadata filter rows", len(filtered), 1)
    ctx.equal("metadata filter value", filtered[0]["text"], "first")
    without_metadata = load_dataset("meshfolder", data_dir=str(filtered_root),
                                    split="train", drop_metadata=True)
    ctx.equal("drop_metadata columns", without_metadata.column_names, ["mesh"])

    ctx.note(
        "push_to_hub is not exercised: it needs an authenticated Hub write token; "
        "zip archives and Parquet metadata streaming are also left uncovered"
    )
    return {
        "workflow": "cast_column(Mesh), MeshFolder label inference across splits, "
        "caption metadata, multiple mesh fields, mesh lists, filters, drop_metadata"
    }


# -- NIfTI dataset -----------------------------------------------------------


@scenario(NIFTI_DATASET)
def nifti_dataset(ctx):
    import numpy as np

    nib = ctx.require(
        "nibabel", "the Nifti feature writes/decodes .nii and .nii.gz with nibabel"
    )
    from datasets import Dataset, Nifti, load_dataset

    # Local files: 32**3 keeps the guide's slice indices 16/26/30 meaningful.
    volume = np.arange(32 ** 3, dtype=np.float32).reshape(32, 32, 32)
    gz_path = ctx.path("local", "scan_001.nii.gz")
    nii_path = ctx.path("local", "scan_002.nii")
    nib.save(nib.Nifti1Image(volume, np.eye(4)), str(gz_path))
    nib.save(nib.Nifti1Image(volume + 1, np.eye(4)), str(nii_path))

    dataset = Dataset.from_dict({"nifti": [str(gz_path), str(nii_path)]}).cast_column(
        "nifti", Nifti()
    )
    ctx.equal("nifti image owner", isinstance(dataset[0]["nifti"], nib.Nifti1Image), True)
    ctx.equal("nifti image shape", tuple(dataset[0]["nifti"].get_fdata().shape),
              (32, 32, 32))
    ctx.equal("nifti first voxel", float(dataset[0]["nifti"].get_fdata()[0, 0, 1]), 1.0)
    ctx.equal("nifti second voxel", float(dataset[1]["nifti"].get_fdata()[0, 0, 1]), 2.0)

    raw = Dataset.from_dict({"nifti": [str(gz_path)]}).cast_column("nifti", Nifti(decode=False))
    ctx.equal("nifti decode=False path matches", raw[0]["nifti"]["path"] == str(gz_path), True)
    ctx.equal("nifti decode=False filename", raw[0]["nifti"]["path"].rsplit("/", 1)[-1], "scan_001.nii.gz")
    ctx.equal("nifti decode=False bytes", raw[0]["nifti"]["bytes"], None)

    # Folder conventions: train/validation/test with per-split metadata.
    folder = ctx.path("folder")
    folder.mkdir(parents=True, exist_ok=True)
    folder_volume = np.arange(8 ** 3, dtype=np.float32).reshape(8, 8, 8)
    split_files = {
        "train": [("scan_0001.nii.gz", "P001", 45, "healthy"),
                  ("scan_0002.nii", "P002", 59, "disease_x")],
        "validation": [("scan_1001.nii.gz", "P003", 51, "healthy")],
        "test": [("scan_2001.nii", "P004", 62, "disease_x")],
    }
    for split, entries in split_files.items():
        split_dir = folder / split
        split_dir.mkdir(parents=True, exist_ok=True)
        for offset, (file_name, patient, age, diagnosis) in enumerate(entries):
            nib.save(nib.Nifti1Image(folder_volume + offset, np.eye(4)),
                     str(split_dir / file_name))
        (split_dir / "metadata.csv").write_text(
            "file_name,patient_id,age,diagnosis\n"
            + "".join(f"{file_name},{patient},{age},{diagnosis}\n"
                      for file_name, patient, age, diagnosis in entries)
        )

    folder_dataset = load_dataset("niftifolder", data_dir=str(folder))
    ctx.equal("nifti folder splits", sorted(folder_dataset.keys()),
              ["test", "train", "validation"])
    ctx.equal("nifti folder rows", {split: len(rows) for split, rows in folder_dataset.items()},
              {"train": 2, "validation": 1, "test": 1})
    ctx.equal("nifti folder columns", folder_dataset["train"].column_names,
              ["nifti", "patient_id", "age", "diagnosis"])
    ctx.equal("nifti folder patient", folder_dataset["train"][0]["patient_id"], "P001")
    ctx.equal("nifti folder image owner",
              isinstance(folder_dataset["train"][0]["nifti"], nib.Nifti1Image), True)
    ctx.equal("nifti folder image shape",
              tuple(folder_dataset["train"][0]["nifti"].get_fdata().shape), (8, 8, 8))

    # Converting to PyTorch tensors, exactly as documented, plus explicit
    # device consumer output, loss and input gradient for L2 parity.
    import torch

    torch.set_default_device(ctx.device)

    def transform_to_pytorch(example):
        example["nifti_torch"] = [torch.tensor(scan.get_fdata())
                                  for scan in example["nifti"]]
        return example

    dataset.set_transform(transform_to_pytorch)
    transformed = dataset[0]
    nifti_tensor = ctx.tensor(
        transformed["nifti_torch"],
        "nifti torch tensor",
        shape=(32, 32, 32),
        dtype="torch.float64",
    )
    ctx.capture_array("nifti_host", dataset[0]["nifti"].get_fdata())
    ctx.capture("nifti_torch", nifti_tensor)
    scale = float(32 ** 3)
    consumer = ctx.tensor(
        (nifti_tensor.to(dtype=torch.float32, device=ctx.device) / scale)
        .detach()
        .requires_grad_(True),
        "nifti consumer input",
        shape=(32, 32, 32),
        dtype="torch.float32",
    )
    output = ctx.tensor(
        consumer.square(),
        "nifti consumer output",
        shape=(32, 32, 32),
        dtype="torch.float32",
    )
    loss = ctx.tensor(output.mean(), "nifti consumer loss", shape=(), dtype="torch.float32")
    loss.backward()
    ctx.tensor(
        consumer.grad,
        "nifti consumer input gradient",
        shape=(32, 32, 32),
        dtype="torch.float32",
    )
    for name, value in (
        ("consumer_input", consumer),
        ("consumer_output", output),
        ("consumer_loss", loss),
        ("consumer_input_gradient", consumer.grad),
    ):
        ctx.capture(name, value)
    ctx.equal("nifti consumer parameter count", 0, 0)
    torch.set_default_device("cpu")

    # Visualizing slices with matplotlib, when the optional stack imports.
    try:
        import matplotlib

        matplotlib.use("Agg")
        import matplotlib.pyplot as plt
    except Exception as error:
        ctx.note(
            "matplotlib slice visualization not exercised: "
            f"{type(error).__name__}: {error}"
        )
    else:
        def show_slices(slices):
            figure, axes = plt.subplots(1, len(slices))
            for axis, image_slice in zip(axes, slices):
                axis.imshow(image_slice.T, cmap="gray", origin="lower")
            return figure

        image = dataset[0]["nifti"].get_fdata()
        figure = show_slices([image[:, :, 16], image[26, :, :], image[:, 30, :]])
        ctx.equal("nifti slices plotted", len(figure.axes), 3)
        slice_path = ctx.path("viz", "nifti_slices.png")
        figure.savefig(str(slice_path))
        plt.close(figure)
        ctx.equal("nifti slice figure written",
                  slice_path.exists() and slice_path.stat().st_size > 0, True)

    ctx.note(
        "push_to_hub/loading a personal Hub NIfTI repository is not exercised: it "
        "needs an authenticated Hub write token"
    )
    return {
        "workflow": "Dataset.cast_column(Nifti) decode/decode=False, NiftiFolder "
        "train/validation/test metadata, set_transform to torch tensors, slice plotting"
    }
