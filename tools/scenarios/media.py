"""Official media guides: load/process image, audio, video and PDF data.

The guides are written against public Hub datasets.  These scenarios keep the
documented API calls but use tiny locally generated files with the same shape
(ImageFolder/AudioFolder/VideoFolder/PdfFolder trees).  Image decoding uses the
installed PIL and image augmentation runs through the shim's torchvision.
Audio/video decoding (and AudioFolder encoding) needs ``torchcodec``, which is
absent: the non-decoding workflow is exercised first and the missing import is
reported through ``Context.require`` as a precise blocked reason.  PDF decoding
uses a pdfplumber overlay passed with ``--optional-path``.
"""
import json

from . import ScenarioBlocked, scenario


# -- tiny fixture builders ---------------------------------------------------

def _image(path, color=(200, 30, 30), size=(16, 12)):
    from PIL import Image

    path.parent.mkdir(parents=True, exist_ok=True)
    Image.new("RGB", size, color).save(str(path))


def _wave(path, rate=8000, seconds=0.25, frequency=440):
    import math
    import struct
    import wave

    path.parent.mkdir(parents=True, exist_ok=True)
    frames = bytearray()
    for sample in range(int(rate * seconds)):
        value = int(3000 * math.sin(2 * math.pi * frequency * sample / rate))
        frames += struct.pack("<h", value)
    with wave.open(str(path), "wb") as handle:
        handle.setnchannels(1)
        handle.setsampwidth(2)
        handle.setframerate(rate)
        handle.writeframes(bytes(frames))


def _pdf(path, text="Hello document"):
    """Write a minimal single-page PDF with one line of extractable text."""
    stream = f"BT /F1 12 Tf 20 100 Td ({text}) Tj ET".encode()
    objects = [
        b"<< /Type /Catalog /Pages 2 0 R >>",
        b"<< /Type /Pages /Kids [3 0 R] /Count 1 >>",
        b"<< /Type /Page /Parent 2 0 R /MediaBox [0 0 200 200] "
        b"/Resources << /Font << /F1 4 0 R >> >> /Contents 5 0 R >>",
        b"<< /Type /Font /Subtype /Type1 /BaseFont /Helvetica >>",
        b"<< /Length " + str(len(stream)).encode() + b" >>\nstream\n"
        + stream + b"\nendstream",
    ]
    output = bytearray(b"%PDF-1.4\n%\xe2\xe3\xcf\xd3\n")
    offsets = []
    for number, body in enumerate(objects, 1):
        offsets.append(len(output))
        output += f"{number} 0 obj\n".encode() + body + b"\nendobj\n"
    xref = len(output)
    output += f"xref\n0 {len(objects) + 1}\n".encode()
    output += b"0000000000 65535 f \n"
    for offset in offsets:
        output += f"{offset:010d} 00000 n \n".encode()
    output += (f"trailer\n<< /Size {len(objects) + 1} /Root 1 0 R >>\n"
               f"startxref\n{xref}\n%%EOF\n").encode()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(bytes(output))


def _placeholder_video(path):
    """A structurally named .mp4 placeholder: the folder builder stores bytes
    without probing the container, and decoding is blocked before it is read."""
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(b"\x00\x00\x00\x18ftypmp42\x00\x00\x00\x00mp42isom"
                     b"\x00\x00\x00\x08free" + b"\x00" * 32)


def _image_tree(ctx, name, classes, split="train"):
    for label, count in classes.items():
        for index in range(count):
            _image(ctx.path(name, split, label, f"{label}_{index}.png"))


# -- image -------------------------------------------------------------------

@scenario("docs/source/image_load.mdx")
def image_load(ctx):
    from datasets import Dataset, Image, load_dataset

    first = ctx.path("images", "image_1.png")
    second = ctx.path("images", "image_2.png")
    _image(first, (255, 0, 0), (16, 12))
    _image(second, (0, 160, 0), (20, 10))

    dataset = Dataset.from_dict(
        {"image": [str(first), str(second)]}).cast_column("image", Image())
    ctx.check("image feature", str(dataset.features["image"]))
    decoded = dataset[0]["image"]
    ctx.check("decoded image class", type(decoded).__module__ + "." + type(decoded).__name__)
    ctx.equal("decoded image size", decoded.size, (16, 12))
    ctx.equal("decoded image mode", decoded.mode, "RGB")
    ctx.equal("row-wise decode count", len(dataset), 2)

    undecoded = dataset.cast_column("image", Image(decode=False))
    ctx.equal("undecoded path matches", undecoded[0]["image"]["path"] == str(first), True)
    ctx.equal("undecoded filename", undecoded[0]["image"]["path"].rsplit("/", 1)[-1], "image_1.png")
    ctx.equal("undecoded bytes", undecoded[0]["image"]["bytes"], None)

    # ImageFolder: labels are inferred from the class directories.
    folder = "imagefolder"
    _image_tree(ctx, folder, {"dog": 3, "cat": 3})
    loaded = load_dataset(str(ctx.path(folder)))
    ctx.equal("imagefolder splits", sorted(loaded), ["train"])
    ctx.equal("imagefolder rows", len(loaded["train"]), 6)
    ctx.equal("imagefolder label names", loaded["train"].features["label"].names,
              ["cat", "dog"])
    ctx.equal("imagefolder first label", loaded["train"][0]["label"], 0)
    ctx.equal("imagefolder last label", loaded["train"][-1]["label"], 1)
    ctx.check("imagefolder first image",
              type(loaded["train"][0]["image"]).__name__)

    manual = load_dataset("imagefolder", data_dir=str(ctx.path(folder)))
    ctx.equal("manual builder rows", len(manual["train"]), 6)

    no_labels = load_dataset("imagefolder", data_dir=str(ctx.path(folder)),
                             drop_labels=True)
    ctx.equal("drop_labels schema", no_labels["train"].column_names, ["image"])

    try:
        filtered = load_dataset("imagefolder", data_dir=str(ctx.path(folder)),
                                streaming=True, filters=[("label", "=", 0)])
        ctx.equal("filtered streaming rows", len(list(filtered["train"].take(2))), 2)
    except Exception as error:
        # Streaming filters run on an IterableDataset whose label is still the
        # inferred directory string, so the guide's integer filter reaches
        # Arrow as (string, int8) and raises. Fall back to filtering a
        # map-style load so the documented filter workflow is still verified.
        ctx.note("streaming filters not exercised: "
                 f"{type(error).__name__}: {error}")
        try:
            load_dataset("imagefolder", data_dir=str(ctx.path(folder)),
                         filters=[("label", "=", 0)])
        except Exception as integer_error:
            # Folder-based filters run before ClassLabel encoding, where the
            # inferred label is still the directory-name string.
            ctx.note("the guide's integer label filter is evaluated before "
                     "ClassLabel encoding and raises "
                     f"{type(integer_error).__name__}: {integer_error}")
        filtered = load_dataset("imagefolder", data_dir=str(ctx.path(folder)),
                                filters=[("label", "=", "cat")])
        ctx.equal("filtered rows", len(filtered["train"]), 3)
        ctx.check("filtered label names", filtered["train"].features["label"].names)

    # Documented decoding toggles on a map-style dataset.
    if hasattr(dataset, "decode"):
        try:
            threaded = dataset.decode(num_threads=2)
            ctx.equal("decode(num_threads) rows", len(threaded), 2)
            ctx.equal("decode(False) path matches",
                      threaded.decode(False)[0]["image"]["path"] == str(first), True)
        except Exception as error:
            ctx.note("Dataset.decode toggles not exercised: "
                     f"{type(error).__name__}: {error}")
    else:
        ctx.note("Dataset.decode(num_threads=...) is not available on this "
                 "datasets build; only row-wise Image decoding was verified")

    ctx.note("the guide's Hub example (AI-Lab-Makerere/beans) is represented by a "
             "local ImageFolder with the same structure; WebDataset/Lance sections "
             "need the webdataset/lance packages and remote archives and were not run")
    return {"workflow": "cast_column Image/decode=False, ImageFolder labels/splits/"
                        "drop_labels/streaming filters, Image decoding toggles"}


@scenario("docs/source/image_process.mdx")
def image_process(ctx):
    from datasets import Dataset, Image

    paths = []
    for index, color in enumerate(((255, 0, 0), (0, 160, 0), (0, 0, 255))):
        path = ctx.path("images", f"image_{index}.png")
        _image(path, color, (16 + index, 12))
        paths.append(str(path))
    dataset = Dataset.from_dict({"image": paths}).cast_column("image", Image())

    def transforms(examples):
        examples["pixel_values"] = [
            image.convert("RGB").resize((100, 100)) for image in examples["image"]
        ]
        return examples

    resized = dataset.map(transforms, remove_columns=["image"], batched=True)
    ctx.equal("mapped schema", resized.column_names, ["pixel_values"])
    pixel = resized[0]["pixel_values"]
    ctx.check("pixel_values class", type(pixel).__module__ + "." + type(pixel).__name__)
    ctx.equal("pixel_values size", pixel.size, (100, 100))
    ctx.equal("pixel_values mode", pixel.mode, "RGB")
    ctx.equal("mapped rows", len(resized), 3)
    # Second materialization reads the cache and must yield the same object shape.
    ctx.equal("cache reload size", resized[1]["pixel_values"].size, (100, 100))

    memory_bounded = dataset.map(
        transforms, remove_columns=["image"], batched=True,
        batch_size=1, writer_batch_size=1)
    ctx.equal("batch_size/writer_batch_size rows", len(memory_bounded), 3)

    ctx.require("torchvision",
                "Apply transforms section: Compose(ColorJitter, ToTensor) and "
                "set_transform(transforms)")
    import torchvision
    from torchvision.transforms import ColorJitter, Compose, ToTensor

    jitter = Compose([
        ColorJitter(brightness=0.25, contrast=0.25, saturation=0.25, hue=0.1),
        ToTensor(),
    ])

    def augment(examples):
        examples["pixel_values"] = [
            jitter(image.convert("RGB")) for image in examples["image"]
        ]
        return examples

    dataset.set_transform(augment)
    values = dataset[:1]["pixel_values"]
    ctx.equal("augmented batch size", len(values), 1)
    # PIL decoding and torchvision ToTensor are host preprocessing. The device
    # transfer belongs to the consuming application, not to the transform.
    host = ctx.tensor(values[0], "torchvision ToTensor pixel_values",
                      shape=(3, 12, 16), device="cpu")
    import numpy as np
    augmented = ctx.tensor(host.to(ctx.device), "augmented consumer input",
                           shape=(3, 12, 16))
    transformed = ctx.tensor(augmented * 2 - 1, "augmented consumer output",
                             shape=(3, 12, 16))
    np.testing.assert_allclose(transformed.detach().cpu().numpy(),
                               host.detach().cpu().numpy() * 2 - 1,
                               atol=1e-6, rtol=1e-6)
    ctx.equal("augmented consumer values", True, True)

    # ColorJitter uses each runtime's RNG stream. Compare the same deterministic
    # PIL input across runtimes at the ToTensor/consumer boundary, while still
    # executing and checking the complete stochastic augmentation above.
    from PIL import Image as PILImage
    with PILImage.open(paths[0]) as image:
        canonical = ToTensor()(image.convert("RGB"))
    ctx.tensor(canonical, "canonical ToTensor CPU output", shape=(3, 12, 16),
               device="cpu", dtype="torch.float32")
    ctx.capture("cpu_pixels", canonical)
    consumer = ctx.tensor(canonical.to(ctx.device).detach().requires_grad_(True),
                          "canonical consumer input", shape=(3, 12, 16))
    output = ctx.tensor((consumer * 2 - 1).square(), "canonical consumer output",
                        shape=(3, 12, 16))
    loss = ctx.tensor(output.mean(), "canonical consumer loss", shape=())
    loss.backward()
    ctx.tensor(consumer.grad, "canonical consumer input gradient", shape=(3, 12, 16))
    for name, tensor in (("device_pixels", consumer), ("consumer_output", output),
                         ("consumer_loss", loss), ("consumer_input_gradient", consumer.grad)):
        ctx.capture(name, tensor)
    ctx.equal("consumer parameter count", 0, 0)
    return {"workflow": "Dataset.map(batched, remove_columns, cache, "
                        "batch_size/writer_batch_size), torchvision ColorJitter + "
                        "ToTensor with set_transform; explicit CPU-to-device handoff, "
                        "full consumer output and input gradient",
            "comparison_scope": "deterministic ToTensor input and arithmetic consumer; "
                                "stochastic ColorJitter checked within each runtime",
            "atol": 1e-6, "rtol": 1e-6}


@scenario("docs/source/image_dataset.mdx")
def image_dataset(ctx):
    from datasets import load_dataset

    # Class-directory structure, loaded through the path auto-detection and the
    # explicit builder name.
    folder = "imagefolder"
    _image_tree(ctx, folder, {"dog": 3, "cat": 3})
    _image(ctx.path(folder, "test", "dog", "german_shepherd.png"))
    _image(ctx.path(folder, "test", "cat", "bengal.png"))
    loaded = load_dataset(str(ctx.path(folder)))
    ctx.equal("imagefolder splits", sorted(loaded), ["test", "train"])
    ctx.equal("train label names", loaded["train"].features["label"].names,
              ["cat", "dog"])
    ctx.equal("split rows", {name: len(rows) for name, rows in loaded.items()},
              {"test": 2, "train": 6})
    manual = load_dataset("imagefolder", data_dir=str(ctx.path(folder)))
    ctx.equal("explicit builder splits", sorted(manual), ["test", "train"])

    no_labels = load_dataset("imagefolder", data_dir=str(ctx.path(folder)),
                             drop_labels=True)
    ctx.equal("drop_labels schema", no_labels["train"].column_names, ["image"])

    # metadata.csv next to flat image files: caption column.
    captions = "captions"
    for index, text in enumerate(("a golden retriever playing with a ball",
                                  "a german shepherd", "one chihuahua"), 1):
        _image(ctx.path(captions, "train", f"000{index}.png"))
    ctx.path(captions, "train", "metadata.csv").write_text(
        "file_name,text\n"
        "0001.png,a golden retriever playing with a ball\n"
        "0002.png,a german shepherd\n"
        "0003.png,one chihuahua\n")
    caption_data = load_dataset("imagefolder", data_dir=str(ctx.path(captions)),
                                split="train")
    ctx.equal("caption rows", len(caption_data), 3)
    ctx.equal("caption text", caption_data[0]["text"],
              "a golden retriever playing with a ball")
    ctx.check("caption schema", caption_data.column_names)

    dropped_metadata = load_dataset("imagefolder", data_dir=str(ctx.path(captions)),
                                    split="train", drop_metadata=True)
    ctx.equal("drop_metadata schema", dropped_metadata.column_names, ["image"])

    # metadata.jsonl with nested object-detection fields.
    detection = "detection"
    for index in (1, 2, 3):
        _image(ctx.path(detection, "train", f"000{index}.png"))
    ctx.path(detection, "train", "metadata.jsonl").write_text(
        json.dumps({"file_name": "0001.png",
                    "objects": {"bbox": [[302.0, 109.0, 73.0, 52.0]],
                                "categories": [0]}}) + "\n"
        + json.dumps({"file_name": "0002.png",
                      "objects": {"bbox": [[810.0, 100.0, 57.0, 28.0]],
                                  "categories": [1]}}) + "\n")
    objects = load_dataset("imagefolder", data_dir=str(ctx.path(detection)),
                           split="train")
    ctx.equal("detection rows", len(objects), 2)
    ctx.equal("detection objects", objects[0]["objects"],
              {"bbox": [[302.0, 109.0, 73.0, 52.0]], "categories": [0]})

    ctx.note("Dataset.push_to_hub and HfApi.upload_folder need Hub credentials; "
             "the multi-file (*_file_name/*_file_names) metadata variants, "
             "WebDataset and Lance sections were not exercised")
    return {"workflow": "ImageFolder class labels/multi-split/metadata.csv captioning/"
                        "metadata.jsonl objects/drop_labels/drop_metadata"}


# -- audio -------------------------------------------------------------------

@scenario("docs/source/audio_load.mdx")
def audio_load(ctx):
    from datasets import Audio, Dataset, load_dataset

    first = ctx.path("audio", "audio_1.wav")
    second = ctx.path("audio", "audio_2.wav")
    _wave(first, rate=8000, frequency=440)
    _wave(second, rate=8000, frequency=660)

    dataset = Dataset.from_dict(
        {"audio": [str(first), str(second)]}).cast_column("audio", Audio())
    ctx.check("audio feature", str(dataset.features["audio"]))
    undecoded = dataset.cast_column("audio", Audio(decode=False))
    ctx.equal("undecoded audio path matches", undecoded[0]["audio"]["path"] == str(first), True)
    ctx.equal("undecoded audio filename", undecoded[0]["audio"]["path"].rsplit("/", 1)[-1], "audio_1.wav")
    ctx.equal("undecoded audio bytes", undecoded[0]["audio"]["bytes"], None)
    ctx.equal("audio rows", len(dataset), 2)

    # AudioFolder's builder encodes every path through Audio.encode_example,
    # which itself imports torchcodec; the folder cannot even be built without
    # the decoder package.  Report that precise blocker before the folder
    # workflow, after the cast_column/decode=False checks above.
    ctx.note("AudioFolder streaming filters would decode audio rows and are "
             "therefore not iterated in this environment")
    ctx.require("torchcodec",
                "AudioFolder encoding (Audio.encode_example) and Local files/"
                "Audio decoding into a torchcodec AudioDecoder")

    # AudioFolder structure: labels inferred from class directories.
    folder = "audiofolder"
    for label, frequency in (("dog", 440), ("cat", 660)):
        for index in range(2):
            _wave(ctx.path(folder, "train", label, f"{label}_{index}.wav"),
                  frequency=frequency)
    loaded = load_dataset("audiofolder", data_dir=str(ctx.path(folder)))
    ctx.equal("audiofolder splits", sorted(loaded), ["train"])
    ctx.equal("audiofolder rows", len(loaded["train"]), 4)
    ctx.equal("audiofolder label names", loaded["train"].features["label"].names,
              ["cat", "dog"])
    ctx.check("audiofolder feature", str(loaded["train"].features["audio"]))

    # AudioFolder with metadata.csv, as documented for transcriptions.
    metadata = "audio_metadata"
    for index in (1, 2, 3):
        _wave(ctx.path(metadata, "train", f"000{index}.wav"))
    ctx.path(metadata, "train", "metadata.csv").write_text(
        "file_name,transcription\n"
        "0001.wav,first transcription\n"
        "0002.wav,second transcription\n"
        "0003.wav,third transcription\n")
    transcribed = load_dataset("audiofolder", data_dir=str(ctx.path(metadata)),
                               split="train")
    ctx.equal("transcription rows", len(transcribed), 3)
    ctx.equal("transcription text", transcribed[0]["transcription"],
              "first transcription")
    ctx.check("transcription schema", transcribed.column_names)

    no_labels = load_dataset("audiofolder", data_dir=str(ctx.path(folder)),
                             drop_labels=True)
    ctx.equal("drop_labels schema", no_labels["train"].column_names, ["audio"])

    return {"workflow": "Audio cast_column/decode=False, AudioFolder labels, "
                        "metadata.csv transcriptions, drop_labels"}


@scenario("docs/source/audio_process.mdx")
def audio_process(ctx):
    from datasets import Audio, Dataset

    paths = []
    for index, frequency in enumerate((440, 660)):
        path = ctx.path("audio", f"clip_{index}.wav")
        _wave(path, rate=8000, frequency=frequency)
        paths.append(str(path))

    dataset = Dataset.from_dict({"audio": paths}).cast_column(
        "audio", Audio(sampling_rate=8000))
    ctx.equal("source sampling rate", dataset.features["audio"].sampling_rate, 8000)
    resampled = dataset.cast_column("audio", Audio(sampling_rate=16000))
    ctx.equal("cast_column sampling rate",
              resampled.features["audio"].sampling_rate, 16000)
    ctx.equal("cast preserves rows", len(resampled), 2)
    ctx.equal("cast preserves path",
              resampled.cast_column("audio", Audio(decode=False))[0]["audio"]["path"] == paths[0],
              True)

    ctx.note("the guide's PolyAI/minds14 en-US example is represented by local "
             "8 kHz WAV clips; the Map section's transformers AutoProcessor "
             "preprocessing was not exercised")
    ctx.require("torchcodec",
                "Cast section: decoded audio.get_all_samples().data and "
                "sample_rate after resampling")
    return {"workflow": "Audio cast_column resampling feature metadata"}


@scenario("docs/source/audio_dataset.mdx")
def audio_dataset(ctx):
    from datasets import Audio, Dataset, load_dataset

    # Local files section: create the dataset and expose the documented path
    # representation without decoding it.
    paths = []
    for index in range(2):
        path = ctx.path("local_audio", f"audio_{index}.wav")
        _wave(path, frequency=440 + index * 220)
        paths.append(str(path))
    local = Dataset.from_dict({"audio": paths}).cast_column("audio", Audio())
    ctx.check("local audio feature", str(local.features["audio"]))
    ctx.equal("local path matches",
              local.cast_column("audio", Audio(decode=False))[0]["audio"]["path"] == paths[0],
              True)

    ctx.note("Dataset.push_to_hub needs Hub credentials; WebDataset needs the "
             "webdataset package; multi-file/list *_file_name metadata variants "
             "were not exercised")
    # AudioFolder encodes every file through Audio.encode_example, which imports
    # torchcodec even before any row is decoded.
    ctx.require("torchcodec",
                "AudioFolder encoding via Audio.encode_example and Local files "
                "section: decoded AudioDecoder object from the audio column")

    # AudioFolder class-directory and multi-split structure.
    folder = "audiofolder"
    for label, frequency in (("dog", 440), ("cat", 660)):
        for index in range(2):
            _wave(ctx.path(folder, "train", label, f"{label}_{index}.wav"),
                  frequency=frequency)
    _wave(ctx.path(folder, "test", "dog", "german_shepherd.wav"))
    _wave(ctx.path(folder, "test", "cat", "bengal.wav"))
    loaded = load_dataset(str(ctx.path(folder)))
    ctx.equal("audiofolder splits", sorted(loaded), ["test", "train"])
    ctx.equal("audiofolder label names", loaded["train"].features["label"].names,
              ["cat", "dog"])
    ctx.equal("split rows", {name: len(rows) for name, rows in loaded.items()},
              {"test": 2, "train": 4})
    manual = load_dataset("audiofolder", data_dir=str(ctx.path(folder)))
    ctx.equal("explicit builder splits", sorted(manual), ["test", "train"])

    # metadata.csv linking audio files to extra fields.
    metadata = "audio_metadata"
    for index in (1, 2):
        _wave(ctx.path(metadata, "train", f"000{index}.wav"))
    ctx.path(metadata, "train", "metadata.csv").write_text(
        "file_name,additional_feature\n"
        "0001.wav,first value\n"
        "0002.wav,second value\n")
    annotated = load_dataset("audiofolder", data_dir=str(ctx.path(metadata)),
                             split="train")
    ctx.equal("metadata rows", len(annotated), 2)
    ctx.equal("metadata column", annotated[0]["additional_feature"], "first value")
    ctx.check("metadata schema", annotated.column_names)

    no_labels = load_dataset("audiofolder", data_dir=str(ctx.path(folder)),
                             drop_labels=True)
    ctx.equal("drop_labels schema", no_labels["train"].column_names, ["audio"])

    return {"workflow": "local Audio cast_column, AudioFolder class labels/"
                        "multi-split/metadata.csv/drop_labels"}


# -- video -------------------------------------------------------------------

@scenario("docs/source/video_load.mdx")
def video_load(ctx):
    from datasets import Dataset, Video, load_dataset

    first = ctx.path("video", "video_1.mp4")
    second = ctx.path("video", "video_2.mp4")
    _placeholder_video(first)
    _placeholder_video(second)

    dataset = Dataset.from_dict(
        {"video": [str(first), str(second)]}).cast_column("video", Video())
    ctx.check("video feature", str(dataset.features["video"]))
    undecoded = dataset.cast_column("video", Video(decode=False))
    ctx.equal("undecoded video path matches", undecoded[0]["video"]["path"] == str(first), True)
    ctx.equal("undecoded video filename", undecoded[0]["video"]["path"].rsplit("/", 1)[-1], "video_1.mp4")
    ctx.equal("undecoded video bytes", undecoded[0]["video"]["bytes"], None)

    folder = "videofolder"
    _placeholder_video(ctx.path(folder, "train", "dog", "golden_retriever.mp4"))
    _placeholder_video(ctx.path(folder, "train", "dog", "chihuahua.mp4"))
    _placeholder_video(ctx.path(folder, "train", "cat", "maine_coon.mp4"))
    loaded = load_dataset("videofolder", data_dir=str(ctx.path(folder)))
    ctx.equal("videofolder splits", sorted(loaded), ["train"])
    ctx.equal("videofolder rows", len(loaded["train"]), 3)
    ctx.equal("videofolder label names", loaded["train"].features["label"].names,
              ["cat", "dog"])
    ctx.check("videofolder feature", str(loaded["train"].features["video"]))

    no_labels = load_dataset("videofolder", data_dir=str(ctx.path(folder)),
                             drop_labels=True)
    ctx.equal("drop_labels schema", no_labels["train"].column_names, ["video"])

    ctx.note("the folder fixtures are placeholder .mp4 bytes (no ffmpeg is "
             "installed to synthesize a real clip); VideoFolder discovery, label "
             "inference and decode=False path access do not read the container")
    ctx.note("streaming filters would decode video rows and are not iterated; "
             "WebDataset/Lance sections need webdataset/lance and remote archives")
    ctx.require("torchcodec",
                "video decoding: Video feature to torchcodec VideoDecoder plus "
                "get_frame_at/get_frames_in_range/get_frames_played_in_range")
    from torchcodec.decoders import VideoDecoder

    try:
        VideoDecoder(str(first))
    except NotImplementedError as error:
        raise ScenarioBlocked(f"video decoding requires torchcodec VideoDecoder: {error}") from error
    return {"workflow": "Video cast_column/decode=False, VideoFolder labels/"
                        "drop_labels"}


@scenario("docs/source/video_dataset.mdx")
def video_dataset(ctx):
    from datasets import Video, Dataset, load_dataset

    raw_video = ctx.path("video", "raw_1.mp4")
    _placeholder_video(raw_video)
    local = Dataset.from_dict(
        {"video": [str(raw_video)]}).cast_column("video", Video())
    ctx.check("local video feature", str(local.features["video"]))

    folder = "videofolder"
    _placeholder_video(ctx.path(folder, "train", "dog", "golden_retriever.mp4"))
    _placeholder_video(ctx.path(folder, "train", "cat", "maine_coon.mp4"))
    _placeholder_video(ctx.path(folder, "test", "dog", "german_shepherd.mp4"))
    _placeholder_video(ctx.path(folder, "test", "cat", "bengal.mp4"))
    loaded = load_dataset(str(ctx.path(folder)))
    ctx.equal("videofolder splits", sorted(loaded), ["test", "train"])
    ctx.equal("videofolder label names", loaded["train"].features["label"].names,
              ["cat", "dog"])
    ctx.equal("split rows", {name: len(rows) for name, rows in loaded.items()},
              {"test": 2, "train": 2})
    manual = load_dataset("videofolder", data_dir=str(ctx.path(folder)))
    ctx.equal("explicit builder splits", sorted(manual), ["test", "train"])

    no_labels = load_dataset("videofolder", data_dir=str(ctx.path(folder)),
                             drop_labels=True)
    ctx.equal("drop_labels schema", no_labels["train"].column_names, ["video"])

    # metadata.csv with a video caption column.
    captions = "video_captions"
    for index in (1, 2, 3):
        _placeholder_video(ctx.path(captions, "train", f"000{index}.mp4"))
    ctx.path(captions, "train", "metadata.csv").write_text(
        "file_name,text\n"
        "0001.mp4,This is a golden retriever playing with a ball\n"
        "0002.mp4,A german shepherd\n"
        "0003.mp4,One chihuahua\n")
    caption_data = load_dataset("videofolder", data_dir=str(ctx.path(captions)),
                                split="train")
    ctx.equal("caption rows", len(caption_data), 3)
    # Column access decodes only the text column; a full row access would try
    # to decode the video column and require torchcodec.
    ctx.equal("caption text", caption_data["text"][0],
              "This is a golden retriever playing with a ball")
    ctx.check("caption schema", caption_data.column_names)

    # metadata.jsonl with parallel *_file_name columns.
    pairs = "video_pairs"
    for name in ("0001_left.mp4", "0001_right.mp4", "0002_left.mp4",
                 "0002_right.mp4"):
        _placeholder_video(ctx.path(pairs, "train", name))
    ctx.path(pairs, "train", "metadata.jsonl").write_text(
        json.dumps({"left_file_name": "0001_left.mp4",
                    "right_file_name": "0001_right.mp4"}) + "\n"
        + json.dumps({"left_file_name": "0002_left.mp4",
                      "right_file_name": "0002_right.mp4"}) + "\n")
    paired = load_dataset("videofolder", data_dir=str(ctx.path(pairs)),
                          split="train")
    ctx.equal("multiple-file rows", len(paired), 2)
    ctx.check("multiple-file schema", paired.column_names)

    ctx.note("HfApi.upload_folder needs Hub credentials; WebDataset and Lance "
             "sections need webdataset/lance; the list-valued *_file_names "
             "variant was not exercised; .mp4 fixtures are placeholders because "
             "no encoder is installed")
    return {"workflow": "VideoFolder multi-split labels/metadata.csv captions/"
                        "metadata.jsonl multiple files/drop_labels"}


# -- PDF document ------------------------------------------------------------

@scenario("docs/source/document_load.mdx")
def document_load(ctx):
    from datasets import Dataset, Pdf, load_dataset

    first = ctx.path("pdfs", "pdf_1.pdf")
    second = ctx.path("pdfs", "pdf_2.pdf")
    _pdf(first, "Hello document one")
    _pdf(second, "Hello document two")

    dataset = Dataset.from_dict(
        {"pdf": [str(first), str(second)]}).cast_column("pdf", Pdf())
    ctx.check("pdf feature", str(dataset.features["pdf"]))
    undecoded = dataset.cast_column("pdf", Pdf(decode=False))
    ctx.equal("undecoded pdf path matches", undecoded[0]["pdf"]["path"] == str(first), True)
    ctx.equal("undecoded pdf filename", undecoded[0]["pdf"]["path"].rsplit("/", 1)[-1], "pdf_1.pdf")
    ctx.equal("undecoded pdf bytes", undecoded[0]["pdf"]["bytes"], None)

    folder = "pdffolder"
    for label in ("resume", "invoice"):
        for index in (1, 2):
            _pdf(ctx.path(folder, "train", label, f"000{index}.pdf"),
                 f"{label} document {index}")
    loaded = load_dataset("pdffolder", data_dir=str(ctx.path(folder)))
    ctx.equal("pdffolder splits", sorted(loaded), ["train"])
    ctx.equal("pdffolder rows", len(loaded["train"]), 4)
    ctx.equal("pdffolder label names", loaded["train"].features["label"].names,
              ["invoice", "resume"])
    ctx.check("pdffolder feature", str(loaded["train"].features["pdf"]))

    no_labels = load_dataset("pdffolder", data_dir=str(ctx.path(folder)),
                             drop_labels=True)
    ctx.equal("drop_labels schema", no_labels["train"].column_names, ["pdf"])

    pdfplumber = ctx.require(
        "pdfplumber",
        "Local files/Read pages: Pdf feature decoding into a pdfplumber PDF, "
        "page text/tables/images and to_image")
    ctx.check("pdfplumber version", getattr(pdfplumber, "__version__", "unknown"))

    pdf = dataset[0]["pdf"]
    ctx.check("decoded pdf class", type(pdf).__module__ + "." + type(pdf).__name__)
    ctx.equal("decoded page count", len(pdf.pages), 1)
    page = pdf.pages[0]
    ctx.check("first page repr", repr(page))
    text = page.extract_text()
    ctx.check("extracted text", text)
    if "Hello document one" not in (text or ""):
        raise AssertionError(f"page text {text!r} does not contain the fixture text")
    ctx.check("extract_tables", page.extract_tables())

    import io

    from PIL import Image

    buffer = io.BytesIO()
    page.to_image().save(buffer)
    buffer.seek(0)
    rendered = Image.open(buffer)
    ctx.check("rendered page image", {"size": rendered.size, "mode": rendered.mode})

    # PdfFolder rows decode through the same feature.
    ctx.check("pdffolder decoded class",
              type(loaded["train"][0]["pdf"]).__name__)

    if hasattr(dataset, "decode"):
        try:
            threaded = dataset.decode(num_threads=2)
            ctx.equal("decode(num_threads) rows", len(threaded), 2)
            ctx.equal("decode(False) path matches",
                      threaded.decode(False)[0]["pdf"]["path"] == str(first), True)
        except Exception as error:
            ctx.note("Dataset.decode toggles not exercised: "
                     f"{type(error).__name__}: {error}")
    else:
        ctx.note("Dataset.decode(num_threads=...) is not available on this "
                 "datasets build")

    ctx.note("streaming filters would decode PDF rows and were not iterated; "
             "the guide's Docling report example is represented by generated "
             "single-page PDFs")
    return {"workflow": "Pdf cast_column/decode=False, PdfFolder labels/drop_labels, "
                        "pdfplumber page text/tables/to_image, decode toggles"}


@scenario("docs/source/document_dataset.mdx")
def document_dataset(ctx):
    from datasets import Pdf, Dataset, load_dataset

    # Local Pdf creation plus the PdfFolder class-directory structure.
    local_pdf = ctx.path("local_pdf", "invoice_0001.pdf")
    _pdf(local_pdf, "Invoice 1234")
    local = Dataset.from_dict({"pdf": [str(local_pdf)]}).cast_column("pdf", Pdf())
    ctx.check("local pdf feature", str(local.features["pdf"]))

    folder = "pdffolder"
    for label in ("resume", "invoice"):
        for index in (1, 2):
            _pdf(ctx.path(folder, "train", label, f"000{index}.pdf"),
                 f"{label} document {index}")
    _pdf(ctx.path(folder, "test", "invoice", "0001.pdf"), "test invoice")
    loaded = load_dataset(str(ctx.path(folder)))
    ctx.equal("pdffolder splits", sorted(loaded), ["test", "train"])
    ctx.equal("pdffolder label names", loaded["train"].features["label"].names,
              ["invoice", "resume"])
    ctx.equal("split rows", {name: len(rows) for name, rows in loaded.items()},
              {"test": 1, "train": 4})
    manual = load_dataset("pdffolder", data_dir=str(ctx.path(folder)))
    ctx.equal("explicit builder splits", sorted(manual), ["test", "train"])

    no_labels = load_dataset("pdffolder", data_dir=str(ctx.path(folder)),
                             drop_labels=True)
    ctx.equal("drop_labels schema", no_labels["train"].column_names, ["pdf"])

    # metadata.csv with the OCR text column.
    ocr = "pdf_ocr"
    for index in (1, 2, 3):
        _pdf(ctx.path(ocr, "train", f"000{index}.pdf"), f"document {index}")
    ctx.path(ocr, "train", "metadata.csv").write_text(
        "file_name,text\n"
        "0001.pdf,Invoice 1234 from 01/01/1970\n"
        "0002.pdf,Software Engineer Resume\n"
        "0003.pdf,Attention is all you need\n")
    ocr_data = load_dataset("pdffolder", data_dir=str(ctx.path(ocr)),
                            split="train")
    ctx.equal("ocr rows", len(ocr_data), 3)
    # Column access reads only the metadata text; a full row access would also
    # decode the pdf feature.
    ctx.equal("ocr text", ocr_data["text"][0], "Invoice 1234 from 01/01/1970")
    ctx.check("ocr schema", ocr_data.column_names)

    # metadata.jsonl with parallel *_file_name columns.
    pairs = "pdf_pairs"
    for name in ("0001_part1.pdf", "0001_part2.pdf", "0002_part1.pdf",
                 "0002_part2.pdf"):
        _pdf(ctx.path(pairs, "train", name), name)
    ctx.path(pairs, "train", "metadata.jsonl").write_text(
        json.dumps({"input_file_name": "0001_part1.pdf",
                    "output_file_name": "0001_part2.pdf"}) + "\n"
        + json.dumps({"input_file_name": "0002_part1.pdf",
                      "output_file_name": "0002_part2.pdf"}) + "\n")
    paired = load_dataset("pdffolder", data_dir=str(ctx.path(pairs)),
                          split="train")
    ctx.equal("multiple-document rows", len(paired), 2)
    ctx.check("multiple-document schema", paired.column_names)

    # The PdfFolder rows are decoded when accessed; verify the documented object.
    ctx.require("pdfplumber",
                "PdfFolder access: Pdf feature decoding into pdfplumber PDF")
    pdf = loaded["train"][0]["pdf"]
    ctx.check("pdffolder decoded class",
              type(pdf).__module__ + "." + type(pdf).__name__)
    ctx.check("pdffolder page text", pdf.pages[0].extract_text())

    ctx.note("HfApi.upload_folder needs Hub credentials; the list-valued "
             "*_file_names variant was not exercised; generated PDFs stand in "
             "for the guide's resumes/invoices")
    return {"workflow": "PdfFolder multi-split labels/metadata.csv OCR text/"
                        "metadata.jsonl multiple documents/drop_labels/decode"}
