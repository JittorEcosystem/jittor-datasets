# Validation records

[中文](validation.md) · [English](validation.en.md)

Tasks are ordered by recommended implementation priority; start from the top. Representative configurations and results by task and device.

[Support matrix](support.en.md) · [Testing](testing.en.md)

<a id="unit-tests"></a>

## Unit tests

| Device | Selected scope | Result | Evidence | Not covered |
|---|---|---|---|---|
| CPU | test:tests/test_formatting.py; test_nodes: tests/test_formatting.py::ArrowExtractorTest::test_numpy_extractor, tests/test_formatting.py::ArrowExtractorTest::test_numpy_extractor_flat_numeric_with_nulls, tests/test_formatting.py::ArrowExtractorTest::test_numpy_extractor_nested, tests/test_formatting.py::ArrowExtractorTest::test_numpy_extractor_nested_with_nulls, tests/test_formatting.py::ArrowExtractorTest::test_numpy_extractor_temporal, tests/test_formatting.py::ArrowExtractorTest::test_pandas_extractor, tests/test_formatting.py::ArrowExtractorTest::test_pandas_extractor_nested, tests/test_formatting.py::ArrowExtractorTest::test_pandas_extractor_temporal, tests/test_formatting.py::ArrowExtractorTest::test_polars_extractor, tests/test_formatting.py::ArrowExtractorTest::test_polars_nested, tests/test_formatting.py::ArrowExtractorTest::test_polars_temporal, tests/test_formatting.py::ArrowExtractorTest::test_python_extractor, tests/test_formatting.py::LazyDictTest::test_lazy_dict_copy, tests/test_formatting.py::test_torch_formatter_sets_default_dtypes[None], tests/test_formatting.py::test_torch_formatter_sets_default_dtypes[cast_schema1], tests/test_formatting.py::test_torch_formatter_sets_default_dtypes[cast_schema2], tests/test_formatting.py::test_torch_formatter_sets_default_dtypes[cast_schema3]; declared_scope: 官方离线选择：tests/test_splits.py、tests/test_formatting.py::ArrowExtractorTest、::LazyDictTest / configured offline selection: tests/test_splits.py and the ArrowExtractorTest/LazyDictTest classes of tests/test_formatting.py | Verified | [Execution summary](#execution-official-configured-cpu) | — |
| CPU | test:tests/test_splits.py; test_nodes: tests/test_splits.py::test_split_dict_to_yaml_list[split_dict0], tests/test_splits.py::test_split_dict_to_yaml_list[split_dict1], tests/test_splits.py::test_split_dict_to_yaml_list[split_dict2], tests/test_splits.py::test_split_dict_to_yaml_list[split_dict3], tests/test_splits.py::test_split_dict_asdict_has_dataset_name[split_info0], tests/test_splits.py::test_split_dict_asdict_has_dataset_name[split_info1], tests/test_splits.py::test_split_dict_asdict_has_dataset_name[split_info2], tests/test_splits.py::test_named_split_inequality; declared_scope: 官方离线选择：tests/test_splits.py、tests/test_formatting.py::ArrowExtractorTest、::LazyDictTest / configured offline selection: tests/test_splits.py and the ArrowExtractorTest/LazyDictTest classes of tests/test_formatting.py | Verified | [Execution summary](#execution-official-configured-cpu) | — |
| NVIDIA / CUDA | test:tests/test_formatting.py; scope: 官方配置选择在主机 CPU 执行 / the configured official selection runs on the host CPU; declared_scope: 官方离线选择：tests/test_splits.py、tests/test_formatting.py::ArrowExtractorTest、::LazyDictTest / configured offline selection: tests/test_splits.py and the ArrowExtractorTest/LazyDictTest classes of tests/test_formatting.py | Not applicable | — | — |
| NVIDIA / CUDA | test:tests/test_splits.py; scope: 官方配置选择在主机 CPU 执行 / the configured official selection runs on the host CPU; declared_scope: 官方离线选择：tests/test_splits.py、tests/test_formatting.py::ArrowExtractorTest、::LazyDictTest / configured offline selection: tests/test_splits.py and the ArrowExtractorTest/LazyDictTest classes of tests/test_formatting.py | Not applicable | — | — |
| AMD / ROCm | test:tests/test_formatting.py; scope: 官方配置选择在主机 CPU 执行 / the configured official selection runs on the host CPU; declared_scope: 官方离线选择：tests/test_splits.py、tests/test_formatting.py::ArrowExtractorTest、::LazyDictTest / configured offline selection: tests/test_splits.py and the ArrowExtractorTest/LazyDictTest classes of tests/test_formatting.py | Not applicable | — | — |
| AMD / ROCm | test:tests/test_splits.py; scope: 官方配置选择在主机 CPU 执行 / the configured official selection runs on the host CPU; declared_scope: 官方离线选择：tests/test_splits.py、tests/test_formatting.py::ArrowExtractorTest、::LazyDictTest / configured offline selection: tests/test_splits.py and the ArrowExtractorTest/LazyDictTest classes of tests/test_formatting.py | Not applicable | — | — |
| Ascend | test:tests/test_formatting.py; scope: 官方配置选择在主机 CPU 执行 / the configured official selection runs on the host CPU; declared_scope: 官方离线选择：tests/test_splits.py、tests/test_formatting.py::ArrowExtractorTest、::LazyDictTest / configured offline selection: tests/test_splits.py and the ArrowExtractorTest/LazyDictTest classes of tests/test_formatting.py | Not applicable | — | — |
| Ascend | test:tests/test_splits.py; scope: 官方配置选择在主机 CPU 执行 / the configured official selection runs on the host CPU; declared_scope: 官方离线选择：tests/test_splits.py、tests/test_formatting.py::ArrowExtractorTest、::LazyDictTest / configured offline selection: tests/test_splits.py and the ArrowExtractorTest/LazyDictTest classes of tests/test_formatting.py | Not applicable | — | — |

<a id="docs-source-loading-mdx-hugging-face-hub"></a>

## Load datasets from the Hub

[Official task](https://github.com/huggingface/datasets/blob/921c2a7c0c9494e86fd145e03f68d12fa4ef90a2/docs/source/loading.mdx#hugging-face-hub)

| Device | Selected scope | Result | Evidence | Not covered |
|---|---|---|---|---|
| CPU | task:docs/source/loading.mdx#hugging-face-hub; selection: workflow: docs/source/loading.mdx#hugging-face-hub; input: documented representative configuration; device: cpu; declared_scope: Hub 加载：lhoestq/demo1 的 split/revision 与 data_files 映射 / Hub loading: lhoestq/demo1 with split/revision and data_files mapping | Verified | [Execution summary](#execution-guide-docs-source-loading-mdx-hugging-face-hub-cpu) | — |
| NVIDIA / CUDA | task:docs/source/loading.mdx#hugging-face-hub; scope: 主机侧数据/IO 工作流，官方 guide 不涉及张量设备放置 / host-side data and I/O workflow; the official guide documents no tensor device placement; declared_scope: Hub 加载：lhoestq/demo1 的 split/revision 与 data_files 映射 / Hub loading: lhoestq/demo1 with split/revision and data_files mapping | Not applicable | — | — |
| AMD / ROCm | task:docs/source/loading.mdx#hugging-face-hub; scope: 主机侧数据/IO 工作流，官方 guide 不涉及张量设备放置 / host-side data and I/O workflow; the official guide documents no tensor device placement; declared_scope: Hub 加载：lhoestq/demo1 的 split/revision 与 data_files 映射 / Hub loading: lhoestq/demo1 with split/revision and data_files mapping | Not applicable | — | — |
| Ascend | task:docs/source/loading.mdx#hugging-face-hub; scope: 主机侧数据/IO 工作流，官方 guide 不涉及张量设备放置 / host-side data and I/O workflow; the official guide documents no tensor device placement; declared_scope: Hub 加载：lhoestq/demo1 的 split/revision 与 data_files 映射 / Hub loading: lhoestq/demo1 with split/revision and data_files mapping | Not applicable | — | — |

<a id="docs-source-loading-mdx-local-and-remote-files"></a>

## Load local and remote data files

[Official task](https://github.com/huggingface/datasets/blob/921c2a7c0c9494e86fd145e03f68d12fa4ef90a2/docs/source/loading.mdx#local-and-remote-files)

| Device | Selected scope | Result | Evidence | Not covered |
|---|---|---|---|---|
| CPU | task:docs/source/loading.mdx#local-and-remote-files; selection: workflow: docs/source/loading.mdx#local-and-remote-files; input: documented representative configuration; device: cpu; declared_scope: 本地 CSV/JSON/Parquet/Arrow 与远程 HTTP、hf:// 文件 / local CSV/JSON/Parquet/Arrow and remote HTTP, hf:// files | Verified | [Execution summary](#execution-guide-docs-source-loading-mdx-local-and-remote-files-cpu) | — |
| NVIDIA / CUDA | task:docs/source/loading.mdx#local-and-remote-files; scope: 主机侧数据/IO 工作流，官方 guide 不涉及张量设备放置 / host-side data and I/O workflow; the official guide documents no tensor device placement; declared_scope: 本地 CSV/JSON/Parquet/Arrow 与远程 HTTP、hf:// 文件 / local CSV/JSON/Parquet/Arrow and remote HTTP, hf:// files | Not applicable | — | — |
| AMD / ROCm | task:docs/source/loading.mdx#local-and-remote-files; scope: 主机侧数据/IO 工作流，官方 guide 不涉及张量设备放置 / host-side data and I/O workflow; the official guide documents no tensor device placement; declared_scope: 本地 CSV/JSON/Parquet/Arrow 与远程 HTTP、hf:// 文件 / local CSV/JSON/Parquet/Arrow and remote HTTP, hf:// files | Not applicable | — | — |
| Ascend | task:docs/source/loading.mdx#local-and-remote-files; scope: 主机侧数据/IO 工作流，官方 guide 不涉及张量设备放置 / host-side data and I/O workflow; the official guide documents no tensor device placement; declared_scope: 本地 CSV/JSON/Parquet/Arrow 与远程 HTTP、hf:// 文件 / local CSV/JSON/Parquet/Arrow and remote HTTP, hf:// files | Not applicable | — | — |

<a id="docs-source-loading-mdx-in-memory-data"></a>

## Create datasets from in-memory data

[Official task](https://github.com/huggingface/datasets/blob/921c2a7c0c9494e86fd145e03f68d12fa4ef90a2/docs/source/loading.mdx#in-memory-data)

| Device | Selected scope | Result | Evidence | Not covered |
|---|---|---|---|---|
| CPU | task:docs/source/loading.mdx#in-memory-data; selection: workflow: docs/source/loading.mdx#in-memory-data; input: documented representative configuration; device: cpu; declared_scope: from_dict/from_list/from_generator/from_pandas 及分片生成器 DataLoader / from_dict/from_list/from_generator/from_pandas and sharded generator DataLoader | Verified | [Execution summary](#execution-guide-docs-source-loading-mdx-in-memory-data-cpu) | — |
| NVIDIA / CUDA | task:docs/source/loading.mdx#in-memory-data; scope: 主机侧数据/IO 工作流，官方 guide 不涉及张量设备放置 / host-side data and I/O workflow; the official guide documents no tensor device placement; declared_scope: from_dict/from_list/from_generator/from_pandas 及分片生成器 DataLoader / from_dict/from_list/from_generator/from_pandas and sharded generator DataLoader | Not applicable | — | — |
| AMD / ROCm | task:docs/source/loading.mdx#in-memory-data; scope: 主机侧数据/IO 工作流，官方 guide 不涉及张量设备放置 / host-side data and I/O workflow; the official guide documents no tensor device placement; declared_scope: from_dict/from_list/from_generator/from_pandas 及分片生成器 DataLoader / from_dict/from_list/from_generator/from_pandas and sharded generator DataLoader | Not applicable | — | — |
| Ascend | task:docs/source/loading.mdx#in-memory-data; scope: 主机侧数据/IO 工作流，官方 guide 不涉及张量设备放置 / host-side data and I/O workflow; the official guide documents no tensor device placement; declared_scope: from_dict/from_list/from_generator/from_pandas 及分片生成器 DataLoader / from_dict/from_list/from_generator/from_pandas and sharded generator DataLoader | Not applicable | — | — |

<a id="docs-source-process-mdx-sort-shuffle-select-split-and-shard"></a>

## Select, reorder and split data

[Official task](https://github.com/huggingface/datasets/blob/921c2a7c0c9494e86fd145e03f68d12fa4ef90a2/docs/source/process.mdx#sort-shuffle-select-split-and-shard)

| Device | Selected scope | Result | Evidence | Not covered |
|---|---|---|---|---|
| CPU | task:docs/source/process.mdx#sort-shuffle-select-split-and-shard; selection: workflow: docs/source/process.mdx#sort-shuffle-select-split-and-shard; input: documented representative configuration; device: cpu; declared_scope: MRPC 上的 sort/shuffle/select/filter/train_test_split/shard / sort, shuffle, select, filter, split and shard on MRPC | Verified | [Execution summary](#execution-guide-docs-source-process-mdx-sort-shuffle-select-split-and-shard-cpu) | — |
| NVIDIA / CUDA | task:docs/source/process.mdx#sort-shuffle-select-split-and-shard; scope: 主机侧数据/IO 工作流，官方 guide 不涉及张量设备放置 / host-side data and I/O workflow; the official guide documents no tensor device placement; declared_scope: MRPC 上的 sort/shuffle/select/filter/train_test_split/shard / sort, shuffle, select, filter, split and shard on MRPC | Not applicable | — | — |
| AMD / ROCm | task:docs/source/process.mdx#sort-shuffle-select-split-and-shard; scope: 主机侧数据/IO 工作流，官方 guide 不涉及张量设备放置 / host-side data and I/O workflow; the official guide documents no tensor device placement; declared_scope: MRPC 上的 sort/shuffle/select/filter/train_test_split/shard / sort, shuffle, select, filter, split and shard on MRPC | Not applicable | — | — |
| Ascend | task:docs/source/process.mdx#sort-shuffle-select-split-and-shard; scope: 主机侧数据/IO 工作流，官方 guide 不涉及张量设备放置 / host-side data and I/O workflow; the official guide documents no tensor device placement; declared_scope: MRPC 上的 sort/shuffle/select/filter/train_test_split/shard / sort, shuffle, select, filter, split and shard on MRPC | Not applicable | — | — |

<a id="docs-source-process-mdx-map"></a>

## Batched mapping and preprocessing

[Official task](https://github.com/huggingface/datasets/blob/921c2a7c0c9494e86fd145e03f68d12fa4ef90a2/docs/source/process.mdx#map)

| Device | Selected scope | Result | Evidence | Not covered |
|---|---|---|---|---|
| CPU | task:docs/source/process.mdx#map; selection: workflow: docs/source/process.mdx#map; input: documented representative configuration; device: cpu; declared_scope: 单条/批量/with_indices/remove_columns/num_proc 映射与 DatasetDict.map / single, batched, indexed, num_proc map and DatasetDict.map; scope_exclusions: transformers pipeline augmentation, async API inference, rank/GPU and distributed barriers are not exercised in this fixed CPU environment | Partially verified | [Execution summary](#execution-guide-docs-source-process-mdx-map-cpu) | transformers pipeline augmentation, async API inference, rank/GPU and distributed barriers are not exercised in this fixed CPU environment |
| NVIDIA / CUDA | task:docs/source/process.mdx#map; scope: 主机侧数据/IO 工作流，官方 guide 不涉及张量设备放置 / host-side data and I/O workflow; the official guide documents no tensor device placement; declared_scope: 单条/批量/with_indices/remove_columns/num_proc 映射与 DatasetDict.map / single, batched, indexed, num_proc map and DatasetDict.map; scope_exclusions: transformers pipeline augmentation, async API inference, rank/GPU and distributed barriers are not exercised in this fixed CPU environment | Not applicable | — | transformers pipeline augmentation, async API inference, rank/GPU and distributed barriers are not exercised in this fixed CPU environment |
| AMD / ROCm | task:docs/source/process.mdx#map; scope: 主机侧数据/IO 工作流，官方 guide 不涉及张量设备放置 / host-side data and I/O workflow; the official guide documents no tensor device placement; declared_scope: 单条/批量/with_indices/remove_columns/num_proc 映射与 DatasetDict.map / single, batched, indexed, num_proc map and DatasetDict.map; scope_exclusions: transformers pipeline augmentation, async API inference, rank/GPU and distributed barriers are not exercised in this fixed CPU environment | Not applicable | — | transformers pipeline augmentation, async API inference, rank/GPU and distributed barriers are not exercised in this fixed CPU environment |
| Ascend | task:docs/source/process.mdx#map; scope: 主机侧数据/IO 工作流，官方 guide 不涉及张量设备放置 / host-side data and I/O workflow; the official guide documents no tensor device placement; declared_scope: 单条/批量/with_indices/remove_columns/num_proc 映射与 DatasetDict.map / single, batched, indexed, num_proc map and DatasetDict.map; scope_exclusions: transformers pipeline augmentation, async API inference, rank/GPU and distributed barriers are not exercised in this fixed CPU environment | Not applicable | — | transformers pipeline augmentation, async API inference, rank/GPU and distributed barriers are not exercised in this fixed CPU environment |

<a id="docs-source-process-mdx-rename-remove-cast-and-flatten"></a>

## Transform columns and data types

[Official task](https://github.com/huggingface/datasets/blob/921c2a7c0c9494e86fd145e03f68d12fa4ef90a2/docs/source/process.mdx#rename-remove-cast-and-flatten)

| Device | Selected scope | Result | Evidence | Not covered |
|---|---|---|---|---|
| CPU | task:docs/source/process.mdx#rename-remove-cast-and-flatten; selection: workflow: docs/source/process.mdx#rename-remove-cast-and-flatten; input: documented representative configuration; device: cpu; declared_scope: rename/remove/select/cast 与 flatten / rename, remove, select, cast and flatten | Partially verified | [Execution summary](#execution-guide-docs-source-process-mdx-rename-remove-cast-and-flatten-cpu) | Audio cast_column not exercised: To support encoding audio data, please install 'torchcodec'. |
| NVIDIA / CUDA | task:docs/source/process.mdx#rename-remove-cast-and-flatten; scope: 主机侧数据/IO 工作流，官方 guide 不涉及张量设备放置 / host-side data and I/O workflow; the official guide documents no tensor device placement; declared_scope: rename/remove/select/cast 与 flatten / rename, remove, select, cast and flatten | Not applicable | — | Audio cast_column not exercised: To support encoding audio data, please install 'torchcodec'. |
| AMD / ROCm | task:docs/source/process.mdx#rename-remove-cast-and-flatten; scope: 主机侧数据/IO 工作流，官方 guide 不涉及张量设备放置 / host-side data and I/O workflow; the official guide documents no tensor device placement; declared_scope: rename/remove/select/cast 与 flatten / rename, remove, select, cast and flatten | Not applicable | — | Audio cast_column not exercised: To support encoding audio data, please install 'torchcodec'. |
| Ascend | task:docs/source/process.mdx#rename-remove-cast-and-flatten; scope: 主机侧数据/IO 工作流，官方 guide 不涉及张量设备放置 / host-side data and I/O workflow; the official guide documents no tensor device placement; declared_scope: rename/remove/select/cast 与 flatten / rename, remove, select, cast and flatten | Not applicable | — | Audio cast_column not exercised: To support encoding audio data, please install 'torchcodec'. |

<a id="docs-source-process-mdx-concatenate"></a>

## Concatenate and interleave datasets

[Official task](https://github.com/huggingface/datasets/blob/921c2a7c0c9494e86fd145e03f68d12fa4ef90a2/docs/source/process.mdx#concatenate)

| Device | Selected scope | Result | Evidence | Not covered |
|---|---|---|---|---|
| CPU | task:docs/source/process.mdx#concatenate; selection: workflow: docs/source/process.mdx#concatenate; input: documented representative configuration; device: cpu; declared_scope: axis 0/1 拼接与 interleave 策略 / concatenate axis 0/1 and interleave strategies | Verified | [Execution summary](#execution-guide-docs-source-process-mdx-concatenate-cpu) | — |
| NVIDIA / CUDA | task:docs/source/process.mdx#concatenate; scope: 主机侧数据/IO 工作流，官方 guide 不涉及张量设备放置 / host-side data and I/O workflow; the official guide documents no tensor device placement; declared_scope: axis 0/1 拼接与 interleave 策略 / concatenate axis 0/1 and interleave strategies | Not applicable | — | — |
| AMD / ROCm | task:docs/source/process.mdx#concatenate; scope: 主机侧数据/IO 工作流，官方 guide 不涉及张量设备放置 / host-side data and I/O workflow; the official guide documents no tensor device placement; declared_scope: axis 0/1 拼接与 interleave 策略 / concatenate axis 0/1 and interleave strategies | Not applicable | — | — |
| Ascend | task:docs/source/process.mdx#concatenate; scope: 主机侧数据/IO 工作流，官方 guide 不涉及张量设备放置 / host-side data and I/O workflow; the official guide documents no tensor device placement; declared_scope: axis 0/1 拼接与 interleave 策略 / concatenate axis 0/1 and interleave strategies | Not applicable | — | — |

<a id="docs-source-process-mdx-save"></a>

## Dataset persistence and export

[Official task](https://github.com/huggingface/datasets/blob/921c2a7c0c9494e86fd145e03f68d12fa4ef90a2/docs/source/process.mdx#save)

| Device | Selected scope | Result | Evidence | Not covered |
|---|---|---|---|---|
| CPU | task:docs/source/process.mdx#save; selection: workflow: docs/source/process.mdx#save; input: documented representative configuration; device: cpu; declared_scope: 本地 Arrow/CSV/JSON/Parquet 持久化与加载 / local Arrow/CSV/JSON/Parquet persistence and reload; scope_exclusions: push_to_hub and hf:// export need write credentials; local Arrow/CSV/JSON/Parquet persistence is verified | Partially verified | [Execution summary](#execution-guide-docs-source-process-mdx-save-cpu) | push_to_hub and hf:// export need write credentials; local Arrow/CSV/JSON/Parquet persistence is verified |
| NVIDIA / CUDA | task:docs/source/process.mdx#save; scope: 主机侧数据/IO 工作流，官方 guide 不涉及张量设备放置 / host-side data and I/O workflow; the official guide documents no tensor device placement; declared_scope: 本地 Arrow/CSV/JSON/Parquet 持久化与加载 / local Arrow/CSV/JSON/Parquet persistence and reload; scope_exclusions: push_to_hub and hf:// export need write credentials; local Arrow/CSV/JSON/Parquet persistence is verified | Not applicable | — | push_to_hub and hf:// export need write credentials; local Arrow/CSV/JSON/Parquet persistence is verified |
| AMD / ROCm | task:docs/source/process.mdx#save; scope: 主机侧数据/IO 工作流，官方 guide 不涉及张量设备放置 / host-side data and I/O workflow; the official guide documents no tensor device placement; declared_scope: 本地 Arrow/CSV/JSON/Parquet 持久化与加载 / local Arrow/CSV/JSON/Parquet persistence and reload; scope_exclusions: push_to_hub and hf:// export need write credentials; local Arrow/CSV/JSON/Parquet persistence is verified | Not applicable | — | push_to_hub and hf:// export need write credentials; local Arrow/CSV/JSON/Parquet persistence is verified |
| Ascend | task:docs/source/process.mdx#save; scope: 主机侧数据/IO 工作流，官方 guide 不涉及张量设备放置 / host-side data and I/O workflow; the official guide documents no tensor device placement; declared_scope: 本地 Arrow/CSV/JSON/Parquet 持久化与加载 / local Arrow/CSV/JSON/Parquet persistence and reload; scope_exclusions: push_to_hub and hf:// export need write credentials; local Arrow/CSV/JSON/Parquet persistence is verified | Not applicable | — | push_to_hub and hf:// export need write credentials; local Arrow/CSV/JSON/Parquet persistence is verified |

<a id="docs-source-process-mdx-format"></a>

## Tensor and tabular formatting

[Official task](https://github.com/huggingface/datasets/blob/921c2a7c0c9494e86fd145e03f68d12fa4ef90a2/docs/source/process.mdx#format)

| Device | Selected scope | Result | Evidence | Not covered |
|---|---|---|---|---|
| CPU | task:docs/source/process.mdx#format; selection: workflow: docs/source/process.mdx#format; input: documented representative configuration; device: cpu; declared_scope: torch/numpy/pandas/arrow 格式与 with_transform / torch, numpy, pandas and arrow formats with with_transform；固定 BERT tokenizer 自定义转换、完整 AMR 解码重采样归一化、显式设备交接与消费者输出/输入梯度 / fixed BERT tokenizer transform, complete AMR decode/resample/normalization, explicit device handoff and consumer outputs/input gradients | Verified | [Execution summary](#execution-guide-docs-source-process-mdx-format-cpu) | — |
| NVIDIA / CUDA | task:docs/source/process.mdx#format; selection: workflow: docs/source/process.mdx#format; input: documented representative configuration; device: cuda; declared_scope: torch/numpy/pandas/arrow 格式与 with_transform / torch, numpy, pandas and arrow formats with with_transform；固定 BERT tokenizer 自定义转换、完整 AMR 解码重采样归一化、显式设备交接与消费者输出/输入梯度 / fixed BERT tokenizer transform, complete AMR decode/resample/normalization, explicit device handoff and consumer outputs/input gradients | Verified | [Execution summary](#execution-guide-docs-source-process-mdx-format-cuda) | — |
| AMD / ROCm | task:docs/source/process.mdx#format; scope: 本集群无 AMD ROCm 硬件 / no AMD ROCm hardware on this cluster; declared_scope: torch/numpy/pandas/arrow 格式与 with_transform / torch, numpy, pandas and arrow formats with with_transform；固定 BERT tokenizer 自定义转换、完整 AMR 解码重采样归一化、显式设备交接与消费者输出/输入梯度 / fixed BERT tokenizer transform, complete AMR decode/resample/normalization, explicit device handoff and consumer outputs/input gradients | Blocked | — | — |
| Ascend | task:docs/source/process.mdx#format; scope: 本集群无 Ascend 硬件 / no Ascend hardware on this cluster; declared_scope: torch/numpy/pandas/arrow 格式与 with_transform / torch, numpy, pandas and arrow formats with with_transform；固定 BERT tokenizer 自定义转换、完整 AMR 解码重采样归一化、显式设备交接与消费者输出/输入梯度 / fixed BERT tokenizer transform, complete AMR decode/resample/normalization, explicit device handoff and consumer outputs/input gradients | Blocked | — | — |

<a id="docs-source-use-with-pytorch-mdx"></a>

## Use with PyTorch

[Official task](https://github.com/huggingface/datasets/blob/921c2a7c0c9494e86fd145e03f68d12fa4ef90a2/docs/source/use_with_pytorch.mdx)

| Device | Selected scope | Result | Evidence | Not covered |
|---|---|---|---|---|
| CPU | task:docs/source/use_with_pytorch.mdx; selection: workflow: docs/source/use_with_pytorch.mdx; input: documented representative configuration; device: cpu; declared_scope: torch 格式设备放置、DataLoader、流式与分布式切分 / torch device placement, DataLoader, streaming and distributed split；完整选定格式、16/10000/128 行加载及设备消费者、num_workers=0 恢复的全新进程后续轨迹 / complete selected formats, 16/10000/128 loaded rows and device consumers, fresh-process continuation for a num_workers=0 iterable checkpoint | Partially verified | [Execution summary](#execution-guide-docs-source-use-with-pytorch-mdx-cpu) | Official PyTorch workers are processes. The current formatted compat pipeline creates Jittor Vars and disables background workers, fetching serially on the main thread. Full data parity does not establish process-worker equivalence.; Rank 0/1 partition APIs are evaluated in one host process; this is not distributed CUDA training. |
| NVIDIA / CUDA | task:docs/source/use_with_pytorch.mdx; selection: workflow: docs/source/use_with_pytorch.mdx; input: documented representative configuration; device: cuda; declared_scope: torch 格式设备放置、DataLoader、流式与分布式切分 / torch device placement, DataLoader, streaming and distributed split；完整选定格式、16/10000/128 行加载及设备消费者、num_workers=0 恢复的全新进程后续轨迹 / complete selected formats, 16/10000/128 loaded rows and device consumers, fresh-process continuation for a num_workers=0 iterable checkpoint | Partially verified | [Execution summary](#execution-guide-docs-source-use-with-pytorch-mdx-cuda) | Official PyTorch workers are processes. The current formatted compat pipeline creates Jittor Vars and disables background workers, fetching serially on the main thread. Full data parity does not establish process-worker equivalence.; Rank 0/1 partition APIs are evaluated in one host process; this is not distributed CUDA training. |
| AMD / ROCm | task:docs/source/use_with_pytorch.mdx; scope: 本集群无 AMD ROCm 硬件 / no AMD ROCm hardware on this cluster; declared_scope: torch 格式设备放置、DataLoader、流式与分布式切分 / torch device placement, DataLoader, streaming and distributed split；完整选定格式、16/10000/128 行加载及设备消费者、num_workers=0 恢复的全新进程后续轨迹 / complete selected formats, 16/10000/128 loaded rows and device consumers, fresh-process continuation for a num_workers=0 iterable checkpoint | Blocked | — | Official PyTorch workers are processes. The current formatted compat pipeline creates Jittor Vars and disables background workers, fetching serially on the main thread. Full data parity does not establish process-worker equivalence.; Rank 0/1 partition APIs are evaluated in one host process; this is not distributed CUDA training. |
| Ascend | task:docs/source/use_with_pytorch.mdx; scope: 本集群无 Ascend 硬件 / no Ascend hardware on this cluster; declared_scope: torch 格式设备放置、DataLoader、流式与分布式切分 / torch device placement, DataLoader, streaming and distributed split；完整选定格式、16/10000/128 行加载及设备消费者、num_workers=0 恢复的全新进程后续轨迹 / complete selected formats, 16/10000/128 loaded rows and device consumers, fresh-process continuation for a num_workers=0 iterable checkpoint | Blocked | — | Official PyTorch workers are processes. The current formatted compat pipeline creates Jittor Vars and disables background workers, fetching serially on the main thread. Full data parity does not establish process-worker equivalence.; Rank 0/1 partition APIs are evaluated in one host process; this is not distributed CUDA training. |

<a id="docs-source-nlp-load-mdx"></a>

## Load text data

[Official task](https://github.com/huggingface/datasets/blob/921c2a7c0c9494e86fd145e03f68d12fa4ef90a2/docs/source/nlp_load.mdx)

| Device | Selected scope | Result | Evidence | Not covered |
|---|---|---|---|---|
| CPU | task:docs/source/nlp_load.mdx; selection: workflow: docs/source/nlp_load.mdx; input: documented representative configuration; device: cpu; declared_scope: 文本文件、目录、段落/文档采样、grep 模式与远程文本 / text files, directories, paragraph/document sampling, grep pattern and remote text; scope_exclusions: allenai/c4 shard pattern substituted with two local text shards; huggingface.co remote URL served through hf-mirror.com | Partially verified | [Execution summary](#execution-guide-docs-source-nlp-load-mdx-cpu) | allenai/c4 shard pattern substituted with two local text shards; huggingface.co remote URL served through hf-mirror.com; xml loader not exercised: datasets 5.0.1 Xml builder passes a FilesIterable to open() (FileNotFoundError: [Errno 2] No such file or directory: '&lt;datasets.utils.file_utils.FilesIterable object at 0x790fff9ff010>') |
| NVIDIA / CUDA | task:docs/source/nlp_load.mdx; scope: 主机侧数据/IO 工作流，官方 guide 不涉及张量设备放置 / host-side data and I/O workflow; the official guide documents no tensor device placement; declared_scope: 文本文件、目录、段落/文档采样、grep 模式与远程文本 / text files, directories, paragraph/document sampling, grep pattern and remote text; scope_exclusions: allenai/c4 shard pattern substituted with two local text shards; huggingface.co remote URL served through hf-mirror.com | Not applicable | — | allenai/c4 shard pattern substituted with two local text shards; huggingface.co remote URL served through hf-mirror.com; xml loader not exercised: datasets 5.0.1 Xml builder passes a FilesIterable to open() (FileNotFoundError: [Errno 2] No such file or directory: '&lt;datasets.utils.file_utils.FilesIterable object at 0x790fff9ff010>') |
| AMD / ROCm | task:docs/source/nlp_load.mdx; scope: 主机侧数据/IO 工作流，官方 guide 不涉及张量设备放置 / host-side data and I/O workflow; the official guide documents no tensor device placement; declared_scope: 文本文件、目录、段落/文档采样、grep 模式与远程文本 / text files, directories, paragraph/document sampling, grep pattern and remote text; scope_exclusions: allenai/c4 shard pattern substituted with two local text shards; huggingface.co remote URL served through hf-mirror.com | Not applicable | — | allenai/c4 shard pattern substituted with two local text shards; huggingface.co remote URL served through hf-mirror.com; xml loader not exercised: datasets 5.0.1 Xml builder passes a FilesIterable to open() (FileNotFoundError: [Errno 2] No such file or directory: '&lt;datasets.utils.file_utils.FilesIterable object at 0x790fff9ff010>') |
| Ascend | task:docs/source/nlp_load.mdx; scope: 主机侧数据/IO 工作流，官方 guide 不涉及张量设备放置 / host-side data and I/O workflow; the official guide documents no tensor device placement; declared_scope: 文本文件、目录、段落/文档采样、grep 模式与远程文本 / text files, directories, paragraph/document sampling, grep pattern and remote text; scope_exclusions: allenai/c4 shard pattern substituted with two local text shards; huggingface.co remote URL served through hf-mirror.com | Not applicable | — | allenai/c4 shard pattern substituted with two local text shards; huggingface.co remote URL served through hf-mirror.com; xml loader not exercised: datasets 5.0.1 Xml builder passes a FilesIterable to open() (FileNotFoundError: [Errno 2] No such file or directory: '&lt;datasets.utils.file_utils.FilesIterable object at 0x790fff9ff010>') |

<a id="docs-source-nlp-process-mdx"></a>

## Process text data

[Official task](https://github.com/huggingface/datasets/blob/921c2a7c0c9494e86fd145e03f68d12fa4ef90a2/docs/source/nlp_process.mdx)

| Device | Selected scope | Result | Evidence | Not covered |
|---|---|---|---|---|
| CPU | task:docs/source/nlp_process.mdx; selection: workflow: docs/source/nlp_process.mdx; input: documented representative configuration; device: cpu; declared_scope: 分词、截断/填充、返回 NumPy 以及与数据集映射 / tokenization, truncation/padding, NumPy return and dataset mapping; scope_exclusions: transformers 未将 Jittor 前端识别为 PyTorch，使用其 tokenizer-only 路径；guide 仅需 AutoTokenizer / transformers does not detect the Jittor frontend as PyTorch and uses its tokenizer-only path; the guide only requires AutoTokenizer | Partially verified | [Execution summary](#execution-guide-docs-source-nlp-process-mdx-cpu) | transformers 未将 Jittor 前端识别为 PyTorch，使用其 tokenizer-only 路径；guide 仅需 AutoTokenizer / transformers does not detect the Jittor frontend as PyTorch and uses its tokenizer-only path; the guide only requires AutoTokenizer |
| NVIDIA / CUDA | task:docs/source/nlp_process.mdx; scope: 主机侧数据/IO 工作流，官方 guide 不涉及张量设备放置 / host-side data and I/O workflow; the official guide documents no tensor device placement; declared_scope: 分词、截断/填充、返回 NumPy 以及与数据集映射 / tokenization, truncation/padding, NumPy return and dataset mapping; scope_exclusions: transformers 未将 Jittor 前端识别为 PyTorch，使用其 tokenizer-only 路径；guide 仅需 AutoTokenizer / transformers does not detect the Jittor frontend as PyTorch and uses its tokenizer-only path; the guide only requires AutoTokenizer | Not applicable | — | transformers 未将 Jittor 前端识别为 PyTorch，使用其 tokenizer-only 路径；guide 仅需 AutoTokenizer / transformers does not detect the Jittor frontend as PyTorch and uses its tokenizer-only path; the guide only requires AutoTokenizer |
| AMD / ROCm | task:docs/source/nlp_process.mdx; scope: 主机侧数据/IO 工作流，官方 guide 不涉及张量设备放置 / host-side data and I/O workflow; the official guide documents no tensor device placement; declared_scope: 分词、截断/填充、返回 NumPy 以及与数据集映射 / tokenization, truncation/padding, NumPy return and dataset mapping; scope_exclusions: transformers 未将 Jittor 前端识别为 PyTorch，使用其 tokenizer-only 路径；guide 仅需 AutoTokenizer / transformers does not detect the Jittor frontend as PyTorch and uses its tokenizer-only path; the guide only requires AutoTokenizer | Not applicable | — | transformers 未将 Jittor 前端识别为 PyTorch，使用其 tokenizer-only 路径；guide 仅需 AutoTokenizer / transformers does not detect the Jittor frontend as PyTorch and uses its tokenizer-only path; the guide only requires AutoTokenizer |
| Ascend | task:docs/source/nlp_process.mdx; scope: 主机侧数据/IO 工作流，官方 guide 不涉及张量设备放置 / host-side data and I/O workflow; the official guide documents no tensor device placement; declared_scope: 分词、截断/填充、返回 NumPy 以及与数据集映射 / tokenization, truncation/padding, NumPy return and dataset mapping; scope_exclusions: transformers 未将 Jittor 前端识别为 PyTorch，使用其 tokenizer-only 路径；guide 仅需 AutoTokenizer / transformers does not detect the Jittor frontend as PyTorch and uses its tokenizer-only path; the guide only requires AutoTokenizer | Not applicable | — | transformers 未将 Jittor 前端识别为 PyTorch，使用其 tokenizer-only 路径；guide 仅需 AutoTokenizer / transformers does not detect the Jittor frontend as PyTorch and uses its tokenizer-only path; the guide only requires AutoTokenizer |

<a id="docs-source-tabular-load-mdx"></a>

## Load tabular data

[Official task](https://github.com/huggingface/datasets/blob/921c2a7c0c9494e86fd145e03f68d12fa4ef90a2/docs/source/tabular_load.mdx)

| Device | Selected scope | Result | Evidence | Not covered |
|---|---|---|---|---|
| CPU | task:docs/source/tabular_load.mdx; selection: workflow: docs/source/tabular_load.mdx; input: documented representative configuration; device: cpu; declared_scope: CSV/Parquet/HDF5 表格加载 / CSV, Parquet and HDF5 tabular loading; scope_exclusions: huggingface.co remote CSV base URL routed through hf-mirror.com; HDF5 file written with h5py from the optional overlay; NYT covid CSV replaced with a three-row in-memory states table; PostgreSQL section is documentation-only and not exercised | Partially verified | [Execution summary](#execution-guide-docs-source-tabular-load-mdx-cpu) | huggingface.co remote CSV base URL routed through hf-mirror.com; HDF5 file written with h5py from the optional overlay; NYT covid CSV replaced with a three-row in-memory states table; PostgreSQL section is documentation-only and not exercised |
| NVIDIA / CUDA | task:docs/source/tabular_load.mdx; scope: 主机侧数据/IO 工作流，官方 guide 不涉及张量设备放置 / host-side data and I/O workflow; the official guide documents no tensor device placement; declared_scope: CSV/Parquet/HDF5 表格加载 / CSV, Parquet and HDF5 tabular loading; scope_exclusions: huggingface.co remote CSV base URL routed through hf-mirror.com; HDF5 file written with h5py from the optional overlay; NYT covid CSV replaced with a three-row in-memory states table; PostgreSQL section is documentation-only and not exercised | Not applicable | — | huggingface.co remote CSV base URL routed through hf-mirror.com; HDF5 file written with h5py from the optional overlay; NYT covid CSV replaced with a three-row in-memory states table; PostgreSQL section is documentation-only and not exercised |
| AMD / ROCm | task:docs/source/tabular_load.mdx; scope: 主机侧数据/IO 工作流，官方 guide 不涉及张量设备放置 / host-side data and I/O workflow; the official guide documents no tensor device placement; declared_scope: CSV/Parquet/HDF5 表格加载 / CSV, Parquet and HDF5 tabular loading; scope_exclusions: huggingface.co remote CSV base URL routed through hf-mirror.com; HDF5 file written with h5py from the optional overlay; NYT covid CSV replaced with a three-row in-memory states table; PostgreSQL section is documentation-only and not exercised | Not applicable | — | huggingface.co remote CSV base URL routed through hf-mirror.com; HDF5 file written with h5py from the optional overlay; NYT covid CSV replaced with a three-row in-memory states table; PostgreSQL section is documentation-only and not exercised |
| Ascend | task:docs/source/tabular_load.mdx; scope: 主机侧数据/IO 工作流，官方 guide 不涉及张量设备放置 / host-side data and I/O workflow; the official guide documents no tensor device placement; declared_scope: CSV/Parquet/HDF5 表格加载 / CSV, Parquet and HDF5 tabular loading; scope_exclusions: huggingface.co remote CSV base URL routed through hf-mirror.com; HDF5 file written with h5py from the optional overlay; NYT covid CSV replaced with a three-row in-memory states table; PostgreSQL section is documentation-only and not exercised | Not applicable | — | huggingface.co remote CSV base URL routed through hf-mirror.com; HDF5 file written with h5py from the optional overlay; NYT covid CSV replaced with a three-row in-memory states table; PostgreSQL section is documentation-only and not exercised |

<a id="docs-source-cache-mdx"></a>

## Cache management

[Official task](https://github.com/huggingface/datasets/blob/921c2a7c0c9494e86fd145e03f68d12fa4ef90a2/docs/source/cache.mdx)

| Device | Selected scope | Result | Evidence | Not covered |
|---|---|---|---|---|
| CPU | task:docs/source/cache.mdx; selection: workflow: docs/source/cache.mdx; input: documented representative configuration; device: cpu; declared_scope: 缓存目录、环境变量、强制重下与清理 / cache directory, environment variables, redownload and cleanup; scope_exclusions: HF_HUB_CACHE relocation belongs to huggingface_hub and is not re-tested here; HF_DATASETS_IN_MEMORY_MAX_SIZE mirrors config.IN_MEMORY_MAX_SIZE, which takes precedence; only the config value is asserted | Partially verified | [Execution summary](#execution-guide-docs-source-cache-mdx-cpu) | HF_HUB_CACHE relocation belongs to huggingface_hub and is not re-tested here; HF_DATASETS_IN_MEMORY_MAX_SIZE mirrors config.IN_MEMORY_MAX_SIZE, which takes precedence; only the config value is asserted |
| NVIDIA / CUDA | task:docs/source/cache.mdx; scope: 主机侧数据/IO 工作流，官方 guide 不涉及张量设备放置 / host-side data and I/O workflow; the official guide documents no tensor device placement; declared_scope: 缓存目录、环境变量、强制重下与清理 / cache directory, environment variables, redownload and cleanup; scope_exclusions: HF_HUB_CACHE relocation belongs to huggingface_hub and is not re-tested here; HF_DATASETS_IN_MEMORY_MAX_SIZE mirrors config.IN_MEMORY_MAX_SIZE, which takes precedence; only the config value is asserted | Not applicable | — | HF_HUB_CACHE relocation belongs to huggingface_hub and is not re-tested here; HF_DATASETS_IN_MEMORY_MAX_SIZE mirrors config.IN_MEMORY_MAX_SIZE, which takes precedence; only the config value is asserted |
| AMD / ROCm | task:docs/source/cache.mdx; scope: 主机侧数据/IO 工作流，官方 guide 不涉及张量设备放置 / host-side data and I/O workflow; the official guide documents no tensor device placement; declared_scope: 缓存目录、环境变量、强制重下与清理 / cache directory, environment variables, redownload and cleanup; scope_exclusions: HF_HUB_CACHE relocation belongs to huggingface_hub and is not re-tested here; HF_DATASETS_IN_MEMORY_MAX_SIZE mirrors config.IN_MEMORY_MAX_SIZE, which takes precedence; only the config value is asserted | Not applicable | — | HF_HUB_CACHE relocation belongs to huggingface_hub and is not re-tested here; HF_DATASETS_IN_MEMORY_MAX_SIZE mirrors config.IN_MEMORY_MAX_SIZE, which takes precedence; only the config value is asserted |
| Ascend | task:docs/source/cache.mdx; scope: 主机侧数据/IO 工作流，官方 guide 不涉及张量设备放置 / host-side data and I/O workflow; the official guide documents no tensor device placement; declared_scope: 缓存目录、环境变量、强制重下与清理 / cache directory, environment variables, redownload and cleanup; scope_exclusions: HF_HUB_CACHE relocation belongs to huggingface_hub and is not re-tested here; HF_DATASETS_IN_MEMORY_MAX_SIZE mirrors config.IN_MEMORY_MAX_SIZE, which takes precedence; only the config value is asserted | Not applicable | — | HF_HUB_CACHE relocation belongs to huggingface_hub and is not re-tested here; HF_DATASETS_IN_MEMORY_MAX_SIZE mirrors config.IN_MEMORY_MAX_SIZE, which takes precedence; only the config value is asserted |

<a id="docs-source-loading-mdx-offline"></a>

## Offline dataset loading

[Official task](https://github.com/huggingface/datasets/blob/921c2a7c0c9494e86fd145e03f68d12fa4ef90a2/docs/source/loading.mdx#offline)

| Device | Selected scope | Result | Evidence | Not covered |
|---|---|---|---|---|
| CPU | task:docs/source/loading.mdx#offline; selection: workflow: docs/source/loading.mdx#offline; input: documented representative configuration; device: cpu; declared_scope: 离线缓存重载 / offline cache reload | Verified | [Execution summary](#execution-guide-docs-source-loading-mdx-offline-cpu) | — |
| NVIDIA / CUDA | task:docs/source/loading.mdx#offline; scope: 主机侧数据/IO 工作流，官方 guide 不涉及张量设备放置 / host-side data and I/O workflow; the official guide documents no tensor device placement; declared_scope: 离线缓存重载 / offline cache reload | Not applicable | — | — |
| AMD / ROCm | task:docs/source/loading.mdx#offline; scope: 主机侧数据/IO 工作流，官方 guide 不涉及张量设备放置 / host-side data and I/O workflow; the official guide documents no tensor device placement; declared_scope: 离线缓存重载 / offline cache reload | Not applicable | — | — |
| Ascend | task:docs/source/loading.mdx#offline; scope: 主机侧数据/IO 工作流，官方 guide 不涉及张量设备放置 / host-side data and I/O workflow; the official guide documents no tensor device placement; declared_scope: 离线缓存重载 / offline cache reload | Not applicable | — | — |

<a id="docs-source-loading-mdx-slice-splits"></a>

## Load selected dataset splits

[Official task](https://github.com/huggingface/datasets/blob/921c2a7c0c9494e86fd145e03f68d12fa4ef90a2/docs/source/loading.mdx#slice-splits)

| Device | Selected scope | Result | Evidence | Not covered |
|---|---|---|---|---|
| CPU | task:docs/source/loading.mdx#slice-splits; selection: workflow: docs/source/loading.mdx#slice-splits; input: documented representative configuration; device: cpu; declared_scope: 字符串与 ReadInstruction 切片、百分比和交叉验证折 / string and ReadInstruction slices, percentages and folds | Verified | [Execution summary](#execution-guide-docs-source-loading-mdx-slice-splits-cpu) | — |
| NVIDIA / CUDA | task:docs/source/loading.mdx#slice-splits; scope: 主机侧数据/IO 工作流，官方 guide 不涉及张量设备放置 / host-side data and I/O workflow; the official guide documents no tensor device placement; declared_scope: 字符串与 ReadInstruction 切片、百分比和交叉验证折 / string and ReadInstruction slices, percentages and folds | Not applicable | — | — |
| AMD / ROCm | task:docs/source/loading.mdx#slice-splits; scope: 主机侧数据/IO 工作流，官方 guide 不涉及张量设备放置 / host-side data and I/O workflow; the official guide documents no tensor device placement; declared_scope: 字符串与 ReadInstruction 切片、百分比和交叉验证折 / string and ReadInstruction slices, percentages and folds | Not applicable | — | — |
| Ascend | task:docs/source/loading.mdx#slice-splits; scope: 主机侧数据/IO 工作流，官方 guide 不涉及张量设备放置 / host-side data and I/O workflow; the official guide documents no tensor device placement; declared_scope: 字符串与 ReadInstruction 切片、百分比和交叉验证折 / string and ReadInstruction slices, percentages and folds | Not applicable | — | — |

<a id="docs-source-loading-mdx-multiprocessing"></a>

## Multiprocess dataset loading

[Official task](https://github.com/huggingface/datasets/blob/921c2a7c0c9494e86fd145e03f68d12fa4ef90a2/docs/source/loading.mdx#multiprocessing)

| Device | Selected scope | Result | Evidence | Not covered |
|---|---|---|---|---|
| CPU | task:docs/source/loading.mdx#multiprocessing; selection: workflow: docs/source/loading.mdx#multiprocessing; input: documented representative configuration; device: cpu; declared_scope: 本地分片与 Hub 数据的 num_proc 加载 / num_proc loading of local shards and Hub data | Verified | [Execution summary](#execution-guide-docs-source-loading-mdx-multiprocessing-cpu) | — |
| NVIDIA / CUDA | task:docs/source/loading.mdx#multiprocessing; scope: 主机侧数据/IO 工作流，官方 guide 不涉及张量设备放置 / host-side data and I/O workflow; the official guide documents no tensor device placement; declared_scope: 本地分片与 Hub 数据的 num_proc 加载 / num_proc loading of local shards and Hub data | Not applicable | — | — |
| AMD / ROCm | task:docs/source/loading.mdx#multiprocessing; scope: 主机侧数据/IO 工作流，官方 guide 不涉及张量设备放置 / host-side data and I/O workflow; the official guide documents no tensor device placement; declared_scope: 本地分片与 Hub 数据的 num_proc 加载 / num_proc loading of local shards and Hub data | Not applicable | — | — |
| Ascend | task:docs/source/loading.mdx#multiprocessing; scope: 主机侧数据/IO 工作流，官方 guide 不涉及张量设备放置 / host-side data and I/O workflow; the official guide documents no tensor device placement; declared_scope: 本地分片与 Hub 数据的 num_proc 加载 / num_proc loading of local shards and Hub data | Not applicable | — | — |

<a id="docs-source-stream-mdx-convert-from-a-dataset"></a>

## Create streaming datasets

[Official task](https://github.com/huggingface/datasets/blob/921c2a7c0c9494e86fd145e03f68d12fa4ef90a2/docs/source/stream.mdx#convert-from-a-dataset)

| Device | Selected scope | Result | Evidence | Not covered |
|---|---|---|---|---|
| CPU | task:docs/source/stream.mdx#convert-from-a-dataset; selection: workflow: docs/source/stream.mdx#convert-from-a-dataset; input: documented representative configuration; device: cpu; declared_scope: to_iterable_dataset、分片、shuffle、列索引与设备消费者/梯度 / to_iterable_dataset, sharding, shuffle, column indexing and explicit device consumer/gradient; scope_exclusions: guide streams ethz/food101; a small public Hub repository is used instead | Partially verified | [Execution summary](#execution-guide-docs-source-stream-mdx-convert-from-a-dataset-cpu) | real 64-shard ethz/food101 process-worker streaming is validated separately under docs/stream-validation.md |
| NVIDIA / CUDA | task:docs/source/stream.mdx#convert-from-a-dataset; selection: workflow: docs/source/stream.mdx#convert-from-a-dataset; input: documented representative configuration; device: cuda; declared_scope: to_iterable_dataset、分片、shuffle、列索引与设备消费者/梯度 / to_iterable_dataset, sharding, shuffle, column indexing and explicit device consumer/gradient; scope_exclusions: guide streams ethz/food101; a small public Hub repository is used instead | Partially verified | [Execution summary](#execution-guide-docs-source-stream-mdx-convert-from-a-dataset-cuda) | real 64-shard ethz/food101 process-worker streaming is validated separately under docs/stream-validation.md |
| AMD / ROCm | task:docs/source/stream.mdx#convert-from-a-dataset; scope: 本集群无 AMD ROCm 硬件 / no AMD ROCm hardware on this cluster; declared_scope: to_iterable_dataset、分片、shuffle、列索引与设备消费者/梯度 / to_iterable_dataset, sharding, shuffle, column indexing and explicit device consumer/gradient; scope_exclusions: guide streams ethz/food101; a small public Hub repository is used instead | Blocked | — | real 64-shard ethz/food101 process-worker streaming is validated separately under docs/stream-validation.md |
| Ascend | task:docs/source/stream.mdx#convert-from-a-dataset; scope: 本集群无 Ascend 硬件 / no Ascend hardware on this cluster; declared_scope: to_iterable_dataset、分片、shuffle、列索引与设备消费者/梯度 / to_iterable_dataset, sharding, shuffle, column indexing and explicit device consumer/gradient; scope_exclusions: guide streams ethz/food101; a small public Hub repository is used instead | Blocked | — | real 64-shard ethz/food101 process-worker streaming is validated separately under docs/stream-validation.md |

<a id="docs-source-stream-mdx-shuffle"></a>

## Reorder and split streaming data

[Official task](https://github.com/huggingface/datasets/blob/921c2a7c0c9494e86fd145e03f68d12fa4ef90a2/docs/source/stream.mdx#shuffle)

| Device | Selected scope | Result | Evidence | Not covered |
|---|---|---|---|---|
| CPU | task:docs/source/stream.mdx#shuffle; selection: workflow: docs/source/stream.mdx#shuffle; input: documented representative configuration; device: cpu; declared_scope: shuffle 缓冲、set_epoch、take/skip/shard / shuffle buffer, set_epoch, take/skip/shard; scope_exclusions: guide shuffles fineweb/c4 streams; a local iterable dataset exercises the same methods | Partially verified | [Execution summary](#execution-guide-docs-source-stream-mdx-shuffle-cpu) | guide shuffles fineweb/c4 streams; a local iterable dataset exercises the same methods |
| NVIDIA / CUDA | task:docs/source/stream.mdx#shuffle; scope: 主机侧数据/IO 工作流，官方 guide 不涉及张量设备放置 / host-side data and I/O workflow; the official guide documents no tensor device placement; declared_scope: shuffle 缓冲、set_epoch、take/skip/shard / shuffle buffer, set_epoch, take/skip/shard; scope_exclusions: guide shuffles fineweb/c4 streams; a local iterable dataset exercises the same methods | Not applicable | — | guide shuffles fineweb/c4 streams; a local iterable dataset exercises the same methods |
| AMD / ROCm | task:docs/source/stream.mdx#shuffle; scope: 主机侧数据/IO 工作流，官方 guide 不涉及张量设备放置 / host-side data and I/O workflow; the official guide documents no tensor device placement; declared_scope: shuffle 缓冲、set_epoch、take/skip/shard / shuffle buffer, set_epoch, take/skip/shard; scope_exclusions: guide shuffles fineweb/c4 streams; a local iterable dataset exercises the same methods | Not applicable | — | guide shuffles fineweb/c4 streams; a local iterable dataset exercises the same methods |
| Ascend | task:docs/source/stream.mdx#shuffle; scope: 主机侧数据/IO 工作流，官方 guide 不涉及张量设备放置 / host-side data and I/O workflow; the official guide documents no tensor device placement; declared_scope: shuffle 缓冲、set_epoch、take/skip/shard / shuffle buffer, set_epoch, take/skip/shard; scope_exclusions: guide shuffles fineweb/c4 streams; a local iterable dataset exercises the same methods | Not applicable | — | guide shuffles fineweb/c4 streams; a local iterable dataset exercises the same methods |

<a id="docs-source-stream-mdx-concatenate"></a>

## Combine streaming datasets

[Official task](https://github.com/huggingface/datasets/blob/921c2a7c0c9494e86fd145e03f68d12fa4ef90a2/docs/source/stream.mdx#concatenate)

| Device | Selected scope | Result | Evidence | Not covered |
|---|---|---|---|---|
| CPU | task:docs/source/stream.mdx#concatenate; selection: workflow: docs/source/stream.mdx#concatenate; input: documented representative configuration; device: cpu; declared_scope: IterableDataset 拼接、axis=1 与 interleave / IterableDataset concatenation, axis=1 and interleave; scope_exclusions: guide concatenates stories + wikipedia streams; small iterable datasets are used | Partially verified | [Execution summary](#execution-guide-docs-source-stream-mdx-concatenate-cpu) | guide concatenates stories + wikipedia streams; small iterable datasets are used |
| NVIDIA / CUDA | task:docs/source/stream.mdx#concatenate; scope: 主机侧数据/IO 工作流，官方 guide 不涉及张量设备放置 / host-side data and I/O workflow; the official guide documents no tensor device placement; declared_scope: IterableDataset 拼接、axis=1 与 interleave / IterableDataset concatenation, axis=1 and interleave; scope_exclusions: guide concatenates stories + wikipedia streams; small iterable datasets are used | Not applicable | — | guide concatenates stories + wikipedia streams; small iterable datasets are used |
| AMD / ROCm | task:docs/source/stream.mdx#concatenate; scope: 主机侧数据/IO 工作流，官方 guide 不涉及张量设备放置 / host-side data and I/O workflow; the official guide documents no tensor device placement; declared_scope: IterableDataset 拼接、axis=1 与 interleave / IterableDataset concatenation, axis=1 and interleave; scope_exclusions: guide concatenates stories + wikipedia streams; small iterable datasets are used | Not applicable | — | guide concatenates stories + wikipedia streams; small iterable datasets are used |
| Ascend | task:docs/source/stream.mdx#concatenate; scope: 主机侧数据/IO 工作流，官方 guide 不涉及张量设备放置 / host-side data and I/O workflow; the official guide documents no tensor device placement; declared_scope: IterableDataset 拼接、axis=1 与 interleave / IterableDataset concatenation, axis=1 and interleave; scope_exclusions: guide concatenates stories + wikipedia streams; small iterable datasets are used | Not applicable | — | guide concatenates stories + wikipedia streams; small iterable datasets are used |

<a id="docs-source-stream-mdx-map"></a>

## Streaming transformations and batching

[Official task](https://github.com/huggingface/datasets/blob/921c2a7c0c9494e86fd145e03f68d12fa4ef90a2/docs/source/stream.mdx#map)

| Device | Selected scope | Result | Evidence | Not covered |
|---|---|---|---|---|
| CPU | task:docs/source/stream.mdx#map; selection: workflow: docs/source/stream.mdx#map; input: documented representative configuration; device: cpu; declared_scope: IterableDataset 的 map/filter/batch / IterableDataset map, filter and batch; scope_exclusions: guide maps fineweb/c4 streams; a local iterable dataset is used | Partially verified | [Execution summary](#execution-guide-docs-source-stream-mdx-map-cpu) | guide maps fineweb/c4 streams; a local iterable dataset is used |
| NVIDIA / CUDA | task:docs/source/stream.mdx#map; scope: 主机侧数据/IO 工作流，官方 guide 不涉及张量设备放置 / host-side data and I/O workflow; the official guide documents no tensor device placement; declared_scope: IterableDataset 的 map/filter/batch / IterableDataset map, filter and batch; scope_exclusions: guide maps fineweb/c4 streams; a local iterable dataset is used | Not applicable | — | guide maps fineweb/c4 streams; a local iterable dataset is used |
| AMD / ROCm | task:docs/source/stream.mdx#map; scope: 主机侧数据/IO 工作流，官方 guide 不涉及张量设备放置 / host-side data and I/O workflow; the official guide documents no tensor device placement; declared_scope: IterableDataset 的 map/filter/batch / IterableDataset map, filter and batch; scope_exclusions: guide maps fineweb/c4 streams; a local iterable dataset is used | Not applicable | — | guide maps fineweb/c4 streams; a local iterable dataset is used |
| Ascend | task:docs/source/stream.mdx#map; scope: 主机侧数据/IO 工作流，官方 guide 不涉及张量设备放置 / host-side data and I/O workflow; the official guide documents no tensor device placement; declared_scope: IterableDataset 的 map/filter/batch / IterableDataset map, filter and batch; scope_exclusions: guide maps fineweb/c4 streams; a local iterable dataset is used | Not applicable | — | guide maps fineweb/c4 streams; a local iterable dataset is used |

<a id="docs-source-stream-mdx-stream-in-a-training-loop"></a>

## Streaming training data and resume

[Official task](https://github.com/huggingface/datasets/blob/921c2a7c0c9494e86fd145e03f68d12fa4ef90a2/docs/source/stream.mdx#stream-in-a-training-loop)

| Device | Selected scope | Result | Evidence | Not covered |
|---|---|---|---|---|
| CPU | task:docs/source/stream.mdx#stream-in-a-training-loop; selection: workflow: docs/source/stream.mdx#stream-in-a-training-loop; input: documented representative configuration; device: cpu; declared_scope: DataLoader 迭代、set_epoch、IterableDataset state_dict 与 StatefulDataLoader (num_workers=0) 恢复及设备消费者/梯度 / DataLoader iteration, set_epoch, IterableDataset state_dict and StatefulDataLoader (num_workers=0) resume, and explicit device consumer/gradient; scope_exclusions: the guide's distilbert masked-LM training step is not exercised: transformers/model weights are outside this data-workflow fixture | Partially verified | [Execution summary](#execution-guide-docs-source-stream-mdx-stream-in-a-training-loop-cpu) | StatefulDataLoader continuation is exercised with num_workers=0 rather than num_workers=4 |
| NVIDIA / CUDA | task:docs/source/stream.mdx#stream-in-a-training-loop; selection: workflow: docs/source/stream.mdx#stream-in-a-training-loop; input: documented representative configuration; device: cuda; declared_scope: DataLoader 迭代、set_epoch、IterableDataset state_dict 与 StatefulDataLoader (num_workers=0) 恢复及设备消费者/梯度 / DataLoader iteration, set_epoch, IterableDataset state_dict and StatefulDataLoader (num_workers=0) resume, and explicit device consumer/gradient; scope_exclusions: the guide's distilbert masked-LM training step is not exercised: transformers/model weights are outside this data-workflow fixture | Partially verified | [Execution summary](#execution-guide-docs-source-stream-mdx-stream-in-a-training-loop-cuda) | StatefulDataLoader continuation is exercised with num_workers=0 rather than num_workers=4 |
| AMD / ROCm | task:docs/source/stream.mdx#stream-in-a-training-loop; scope: 本集群无 AMD ROCm 硬件 / no AMD ROCm hardware on this cluster; declared_scope: DataLoader 迭代、set_epoch、IterableDataset state_dict 与 StatefulDataLoader (num_workers=0) 恢复及设备消费者/梯度 / DataLoader iteration, set_epoch, IterableDataset state_dict and StatefulDataLoader (num_workers=0) resume, and explicit device consumer/gradient; scope_exclusions: the guide's distilbert masked-LM training step is not exercised: transformers/model weights are outside this data-workflow fixture | Blocked | — | StatefulDataLoader continuation is exercised with num_workers=0 rather than num_workers=4 |
| Ascend | task:docs/source/stream.mdx#stream-in-a-training-loop; scope: 本集群无 Ascend 硬件 / no Ascend hardware on this cluster; declared_scope: DataLoader 迭代、set_epoch、IterableDataset state_dict 与 StatefulDataLoader (num_workers=0) 恢复及设备消费者/梯度 / DataLoader iteration, set_epoch, IterableDataset state_dict and StatefulDataLoader (num_workers=0) resume, and explicit device consumer/gradient; scope_exclusions: the guide's distilbert masked-LM training step is not exercised: transformers/model weights are outside this data-workflow fixture | Blocked | — | StatefulDataLoader continuation is exercised with num_workers=0 rather than num_workers=4 |

<a id="docs-source-stream-mdx-save"></a>

## Persist and export streaming data

[Official task](https://github.com/huggingface/datasets/blob/921c2a7c0c9494e86fd145e03f68d12fa4ef90a2/docs/source/stream.mdx#save)

| Device | Selected scope | Result | Evidence | Not covered |
|---|---|---|---|---|
| CPU | task:docs/source/stream.mdx#save; selection: workflow: docs/source/stream.mdx#save; input: documented representative configuration; device: cpu; declared_scope: CSV/JSON/Parquet 导出、分片导出与内存对象 / CSV/JSON/Parquet export, shard export and in-memory objects; scope_exclusions: push_to_hub needs write credentials; local CSV/JSON/Parquet export and shard files are verified | Partially verified | [Execution summary](#execution-guide-docs-source-stream-mdx-save-cpu) | to_dict() without batched=True returns a generator in the pinned datasets build because of its generator-function implementation; the documented batched=True iterator is verified instead; push_to_hub needs write credentials; local CSV/JSON/Parquet export and shard files are verified |
| NVIDIA / CUDA | task:docs/source/stream.mdx#save; scope: 主机侧数据/IO 工作流，官方 guide 不涉及张量设备放置 / host-side data and I/O workflow; the official guide documents no tensor device placement; declared_scope: CSV/JSON/Parquet 导出、分片导出与内存对象 / CSV/JSON/Parquet export, shard export and in-memory objects; scope_exclusions: push_to_hub needs write credentials; local CSV/JSON/Parquet export and shard files are verified | Not applicable | — | to_dict() without batched=True returns a generator in the pinned datasets build because of its generator-function implementation; the documented batched=True iterator is verified instead; push_to_hub needs write credentials; local CSV/JSON/Parquet export and shard files are verified |
| AMD / ROCm | task:docs/source/stream.mdx#save; scope: 主机侧数据/IO 工作流，官方 guide 不涉及张量设备放置 / host-side data and I/O workflow; the official guide documents no tensor device placement; declared_scope: CSV/JSON/Parquet 导出、分片导出与内存对象 / CSV/JSON/Parquet export, shard export and in-memory objects; scope_exclusions: push_to_hub needs write credentials; local CSV/JSON/Parquet export and shard files are verified | Not applicable | — | to_dict() without batched=True returns a generator in the pinned datasets build because of its generator-function implementation; the documented batched=True iterator is verified instead; push_to_hub needs write credentials; local CSV/JSON/Parquet export and shard files are verified |
| Ascend | task:docs/source/stream.mdx#save; scope: 主机侧数据/IO 工作流，官方 guide 不涉及张量设备放置 / host-side data and I/O workflow; the official guide documents no tensor device placement; declared_scope: CSV/JSON/Parquet 导出、分片导出与内存对象 / CSV/JSON/Parquet export, shard export and in-memory objects; scope_exclusions: push_to_hub needs write credentials; local CSV/JSON/Parquet export and shard files are verified | Not applicable | — | to_dict() without batched=True returns a generator in the pinned datasets build because of its generator-function implementation; the documented batched=True iterator is verified instead; push_to_hub needs write credentials; local CSV/JSON/Parquet export and shard files are verified |

<a id="docs-source-filesystems-mdx"></a>

## Cloud storage

[Official task](https://github.com/huggingface/datasets/blob/921c2a7c0c9494e86fd145e03f68d12fa4ef90a2/docs/source/filesystems.mdx)

| Device | Selected scope | Result | Evidence | Not covered |
|---|---|---|---|---|
| CPU | task:docs/source/filesystems.mdx; selection: workflow: docs/source/filesystems.mdx; input: documented representative configuration; device: cpu; declared_scope: fsspec 本地 glob/下载、公开 HfFileSystem 读取与 IterableDataset 批解析 / local fsspec glob/download, public HfFileSystem reads and IterableDataset batch parsing | Partially verified | [Execution summary](#execution-guide-docs-source-filesystems-mdx-cpu) | create_repo/upload_folder/create_bucket/sync_bucket need write credentials and an account namespace; only the read/import side of the guide is exercised; the guide's map(input_column=...) keyword is not accepted by the pinned datasets release (the parameter is input_columns); the documented batch parse is exercised with the accepted spelling |
| NVIDIA / CUDA | task:docs/source/filesystems.mdx; scope: 主机侧数据/IO 工作流，官方 guide 不涉及张量设备放置 / host-side data and I/O workflow; the official guide documents no tensor device placement; declared_scope: fsspec 本地 glob/下载、公开 HfFileSystem 读取与 IterableDataset 批解析 / local fsspec glob/download, public HfFileSystem reads and IterableDataset batch parsing | Not applicable | — | create_repo/upload_folder/create_bucket/sync_bucket need write credentials and an account namespace; only the read/import side of the guide is exercised; the guide's map(input_column=...) keyword is not accepted by the pinned datasets release (the parameter is input_columns); the documented batch parse is exercised with the accepted spelling |
| AMD / ROCm | task:docs/source/filesystems.mdx; scope: 主机侧数据/IO 工作流，官方 guide 不涉及张量设备放置 / host-side data and I/O workflow; the official guide documents no tensor device placement; declared_scope: fsspec 本地 glob/下载、公开 HfFileSystem 读取与 IterableDataset 批解析 / local fsspec glob/download, public HfFileSystem reads and IterableDataset batch parsing | Not applicable | — | create_repo/upload_folder/create_bucket/sync_bucket need write credentials and an account namespace; only the read/import side of the guide is exercised; the guide's map(input_column=...) keyword is not accepted by the pinned datasets release (the parameter is input_columns); the documented batch parse is exercised with the accepted spelling |
| Ascend | task:docs/source/filesystems.mdx; scope: 主机侧数据/IO 工作流，官方 guide 不涉及张量设备放置 / host-side data and I/O workflow; the official guide documents no tensor device placement; declared_scope: fsspec 本地 glob/下载、公开 HfFileSystem 读取与 IterableDataset 批解析 / local fsspec glob/download, public HfFileSystem reads and IterableDataset batch parsing | Not applicable | — | create_repo/upload_folder/create_bucket/sync_bucket need write credentials and an account namespace; only the read/import side of the guide is exercised; the guide's map(input_column=...) keyword is not accepted by the pinned datasets release (the parameter is input_columns); the documented batch parse is exercised with the accepted spelling |

<a id="docs-source-use-with-numpy-mdx"></a>

## Use with NumPy

[Official task](https://github.com/huggingface/datasets/blob/921c2a7c0c9494e86fd145e03f68d12fa4ef90a2/docs/source/use_with_numpy.mdx)

| Device | Selected scope | Result | Evidence | Not covered |
|---|---|---|---|---|
| CPU | task:docs/source/use_with_numpy.mdx; selection: workflow: docs/source/use_with_numpy.mdx; input: documented representative configuration; device: cpu; declared_scope: numpy 格式、DatasetDict、Array2D 与批迭代 / numpy format, DatasetDict, Array2D and batch iteration; scope_exclusions: ylecun/mnist loaded as test[:64] instead of the full train split | Partially verified | [Execution summary](#execution-guide-docs-source-use-with-numpy-mdx-cpu) | ylecun/mnist loaded as test[:64] instead of the full train split |
| NVIDIA / CUDA | task:docs/source/use_with_numpy.mdx; scope: 主机侧数据/IO 工作流，官方 guide 不涉及张量设备放置 / host-side data and I/O workflow; the official guide documents no tensor device placement; declared_scope: numpy 格式、DatasetDict、Array2D 与批迭代 / numpy format, DatasetDict, Array2D and batch iteration; scope_exclusions: ylecun/mnist loaded as test[:64] instead of the full train split | Not applicable | — | ylecun/mnist loaded as test[:64] instead of the full train split |
| AMD / ROCm | task:docs/source/use_with_numpy.mdx; scope: 主机侧数据/IO 工作流，官方 guide 不涉及张量设备放置 / host-side data and I/O workflow; the official guide documents no tensor device placement; declared_scope: numpy 格式、DatasetDict、Array2D 与批迭代 / numpy format, DatasetDict, Array2D and batch iteration; scope_exclusions: ylecun/mnist loaded as test[:64] instead of the full train split | Not applicable | — | ylecun/mnist loaded as test[:64] instead of the full train split |
| Ascend | task:docs/source/use_with_numpy.mdx; scope: 主机侧数据/IO 工作流，官方 guide 不涉及张量设备放置 / host-side data and I/O workflow; the official guide documents no tensor device placement; declared_scope: numpy 格式、DatasetDict、Array2D 与批迭代 / numpy format, DatasetDict, Array2D and batch iteration; scope_exclusions: ylecun/mnist loaded as test[:64] instead of the full train split | Not applicable | — | ylecun/mnist loaded as test[:64] instead of the full train split |

<a id="docs-source-use-with-pandas-mdx"></a>

## Use with Pandas

[Official task](https://github.com/huggingface/datasets/blob/921c2a7c0c9494e86fd145e03f68d12fa4ef90a2/docs/source/use_with_pandas.mdx)

| Device | Selected scope | Result | Evidence | Not covered |
|---|---|---|---|---|
| CPU | task:docs/source/use_with_pandas.mdx; selection: workflow: docs/source/use_with_pandas.mdx; input: documented representative configuration; device: cpu; declared_scope: pandas 格式、DataFrame 映射与导入导出 / pandas format, DataFrame map and import/export | Verified | [Execution summary](#execution-guide-docs-source-use-with-pandas-mdx-cpu) | — |
| NVIDIA / CUDA | task:docs/source/use_with_pandas.mdx; scope: 主机侧数据/IO 工作流，官方 guide 不涉及张量设备放置 / host-side data and I/O workflow; the official guide documents no tensor device placement; declared_scope: pandas 格式、DataFrame 映射与导入导出 / pandas format, DataFrame map and import/export | Not applicable | — | — |
| AMD / ROCm | task:docs/source/use_with_pandas.mdx; scope: 主机侧数据/IO 工作流，官方 guide 不涉及张量设备放置 / host-side data and I/O workflow; the official guide documents no tensor device placement; declared_scope: pandas 格式、DataFrame 映射与导入导出 / pandas format, DataFrame map and import/export | Not applicable | — | — |
| Ascend | task:docs/source/use_with_pandas.mdx; scope: 主机侧数据/IO 工作流，官方 guide 不涉及张量设备放置 / host-side data and I/O workflow; the official guide documents no tensor device placement; declared_scope: pandas 格式、DataFrame 映射与导入导出 / pandas format, DataFrame map and import/export | Not applicable | — | — |

<a id="docs-source-use-with-pyarrow-mdx"></a>

## Use with PyArrow

[Official task](https://github.com/huggingface/datasets/blob/921c2a7c0c9494e86fd145e03f68d12fa4ef90a2/docs/source/use_with_pyarrow.mdx)

| Device | Selected scope | Result | Evidence | Not covered |
|---|---|---|---|---|
| CPU | task:docs/source/use_with_pyarrow.mdx; selection: workflow: docs/source/use_with_pyarrow.mdx; input: documented representative configuration; device: cpu; declared_scope: Arrow 表、格式与导入导出 / Arrow tables, format and import/export | Verified | [Execution summary](#execution-guide-docs-source-use-with-pyarrow-mdx-cpu) | — |
| NVIDIA / CUDA | task:docs/source/use_with_pyarrow.mdx; scope: 主机侧数据/IO 工作流，官方 guide 不涉及张量设备放置 / host-side data and I/O workflow; the official guide documents no tensor device placement; declared_scope: Arrow 表、格式与导入导出 / Arrow tables, format and import/export | Not applicable | — | — |
| AMD / ROCm | task:docs/source/use_with_pyarrow.mdx; scope: 主机侧数据/IO 工作流，官方 guide 不涉及张量设备放置 / host-side data and I/O workflow; the official guide documents no tensor device placement; declared_scope: Arrow 表、格式与导入导出 / Arrow tables, format and import/export | Not applicable | — | — |
| Ascend | task:docs/source/use_with_pyarrow.mdx; scope: 主机侧数据/IO 工作流，官方 guide 不涉及张量设备放置 / host-side data and I/O workflow; the official guide documents no tensor device placement; declared_scope: Arrow 表、格式与导入导出 / Arrow tables, format and import/export | Not applicable | — | — |

<a id="docs-source-use-with-polars-mdx"></a>

## Use with Polars

[Official task](https://github.com/huggingface/datasets/blob/921c2a7c0c9494e86fd145e03f68d12fa4ef90a2/docs/source/use_with_polars.mdx)

| Device | Selected scope | Result | Evidence | Not covered |
|---|---|---|---|---|
| CPU | task:docs/source/use_with_polars.mdx; selection: workflow: docs/source/use_with_polars.mdx; input: documented representative configuration; device: cpu; declared_scope: Polars 格式、表达式与导入导出 / Polars format, expressions and import/export; scope_exclusions: ServiceNow-AI/R1-Distill-SFT 'v0' substituted with two in-memory solutions; the Polars str.extract expression is unchanged | Partially verified | [Execution summary](#execution-guide-docs-source-use-with-polars-mdx-cpu) | ServiceNow-AI/R1-Distill-SFT 'v0' substituted with two in-memory solutions; the Polars str.extract expression is unchanged |
| NVIDIA / CUDA | task:docs/source/use_with_polars.mdx; scope: 主机侧数据/IO 工作流，官方 guide 不涉及张量设备放置 / host-side data and I/O workflow; the official guide documents no tensor device placement; declared_scope: Polars 格式、表达式与导入导出 / Polars format, expressions and import/export; scope_exclusions: ServiceNow-AI/R1-Distill-SFT 'v0' substituted with two in-memory solutions; the Polars str.extract expression is unchanged | Not applicable | — | ServiceNow-AI/R1-Distill-SFT 'v0' substituted with two in-memory solutions; the Polars str.extract expression is unchanged |
| AMD / ROCm | task:docs/source/use_with_polars.mdx; scope: 主机侧数据/IO 工作流，官方 guide 不涉及张量设备放置 / host-side data and I/O workflow; the official guide documents no tensor device placement; declared_scope: Polars 格式、表达式与导入导出 / Polars format, expressions and import/export; scope_exclusions: ServiceNow-AI/R1-Distill-SFT 'v0' substituted with two in-memory solutions; the Polars str.extract expression is unchanged | Not applicable | — | ServiceNow-AI/R1-Distill-SFT 'v0' substituted with two in-memory solutions; the Polars str.extract expression is unchanged |
| Ascend | task:docs/source/use_with_polars.mdx; scope: 主机侧数据/IO 工作流，官方 guide 不涉及张量设备放置 / host-side data and I/O workflow; the official guide documents no tensor device placement; declared_scope: Polars 格式、表达式与导入导出 / Polars format, expressions and import/export; scope_exclusions: ServiceNow-AI/R1-Distill-SFT 'v0' substituted with two in-memory solutions; the Polars str.extract expression is unchanged | Not applicable | — | ServiceNow-AI/R1-Distill-SFT 'v0' substituted with two in-memory solutions; the Polars str.extract expression is unchanged |

<a id="docs-source-image-load-mdx"></a>

## Load image data

[Official task](https://github.com/huggingface/datasets/blob/921c2a7c0c9494e86fd145e03f68d12fa4ef90a2/docs/source/image_load.mdx)

| Device | Selected scope | Result | Evidence | Not covered |
|---|---|---|---|---|
| CPU | task:docs/source/image_load.mdx; selection: workflow: docs/source/image_load.mdx; input: documented representative configuration; device: cpu; declared_scope: Image 解码开关与 ImageFolder 加载 / Image decode toggles and ImageFolder loading; scope_exclusions: the guide's Hub example (AI-Lab-Makerere/beans) is represented by a local ImageFolder with the same structure; WebDataset/Lance sections need the webdataset/lance packages and remote archives and were not run | Partially verified | [Execution summary](#execution-guide-docs-source-image-load-mdx-cpu) | streaming filters not exercised: ArrowNotImplementedError: Function 'equal' has no kernel matching input types (string, int8); the guide's integer label filter is evaluated before ClassLabel encoding and raises DatasetGenerationError: An error occurred while generating the dataset; Dataset.decode(num_threads=...) is not available on this datasets build; only row-wise Image decoding was verified; the guide's Hub example (AI-Lab-Makerere/beans) is represented by a local ImageFolder with the same structure; WebDataset/Lance sections need the webdataset/lance packages and remote archives and were not run |
| NVIDIA / CUDA | task:docs/source/image_load.mdx; scope: 主机侧数据/IO 工作流，官方 guide 不涉及张量设备放置 / host-side data and I/O workflow; the official guide documents no tensor device placement; declared_scope: Image 解码开关与 ImageFolder 加载 / Image decode toggles and ImageFolder loading; scope_exclusions: the guide's Hub example (AI-Lab-Makerere/beans) is represented by a local ImageFolder with the same structure; WebDataset/Lance sections need the webdataset/lance packages and remote archives and were not run | Not applicable | — | streaming filters not exercised: ArrowNotImplementedError: Function 'equal' has no kernel matching input types (string, int8); the guide's integer label filter is evaluated before ClassLabel encoding and raises DatasetGenerationError: An error occurred while generating the dataset; Dataset.decode(num_threads=...) is not available on this datasets build; only row-wise Image decoding was verified; the guide's Hub example (AI-Lab-Makerere/beans) is represented by a local ImageFolder with the same structure; WebDataset/Lance sections need the webdataset/lance packages and remote archives and were not run |
| AMD / ROCm | task:docs/source/image_load.mdx; scope: 主机侧数据/IO 工作流，官方 guide 不涉及张量设备放置 / host-side data and I/O workflow; the official guide documents no tensor device placement; declared_scope: Image 解码开关与 ImageFolder 加载 / Image decode toggles and ImageFolder loading; scope_exclusions: the guide's Hub example (AI-Lab-Makerere/beans) is represented by a local ImageFolder with the same structure; WebDataset/Lance sections need the webdataset/lance packages and remote archives and were not run | Not applicable | — | streaming filters not exercised: ArrowNotImplementedError: Function 'equal' has no kernel matching input types (string, int8); the guide's integer label filter is evaluated before ClassLabel encoding and raises DatasetGenerationError: An error occurred while generating the dataset; Dataset.decode(num_threads=...) is not available on this datasets build; only row-wise Image decoding was verified; the guide's Hub example (AI-Lab-Makerere/beans) is represented by a local ImageFolder with the same structure; WebDataset/Lance sections need the webdataset/lance packages and remote archives and were not run |
| Ascend | task:docs/source/image_load.mdx; scope: 主机侧数据/IO 工作流，官方 guide 不涉及张量设备放置 / host-side data and I/O workflow; the official guide documents no tensor device placement; declared_scope: Image 解码开关与 ImageFolder 加载 / Image decode toggles and ImageFolder loading; scope_exclusions: the guide's Hub example (AI-Lab-Makerere/beans) is represented by a local ImageFolder with the same structure; WebDataset/Lance sections need the webdataset/lance packages and remote archives and were not run | Not applicable | — | streaming filters not exercised: ArrowNotImplementedError: Function 'equal' has no kernel matching input types (string, int8); the guide's integer label filter is evaluated before ClassLabel encoding and raises DatasetGenerationError: An error occurred while generating the dataset; Dataset.decode(num_threads=...) is not available on this datasets build; only row-wise Image decoding was verified; the guide's Hub example (AI-Lab-Makerere/beans) is represented by a local ImageFolder with the same structure; WebDataset/Lance sections need the webdataset/lance packages and remote archives and were not run |

<a id="docs-source-image-process-mdx"></a>

## Process image data

[Official task](https://github.com/huggingface/datasets/blob/921c2a7c0c9494e86fd145e03f68d12fa4ef90a2/docs/source/image_process.mdx)

| Device | Selected scope | Result | Evidence | Not covered |
|---|---|---|---|---|
| CPU | task:docs/source/image_process.mdx; selection: workflow: docs/source/image_process.mdx; input: documented representative configuration; device: cpu; declared_scope: PIL 映射与 torchvision Compose(ColorJitter, ToTensor) / PIL map and torchvision Compose(ColorJitter, ToTensor)；显式 CPU→目标设备交接及消费者完整输出、loss 与输入梯度 / explicit CPU-to-device handoff and complete consumer output, loss and input gradient | Verified | [Execution summary](#execution-guide-docs-source-image-process-mdx-cpu) | — |
| NVIDIA / CUDA | task:docs/source/image_process.mdx; selection: workflow: docs/source/image_process.mdx; input: documented representative configuration; device: cuda; declared_scope: PIL 映射与 torchvision Compose(ColorJitter, ToTensor) / PIL map and torchvision Compose(ColorJitter, ToTensor)；显式 CPU→目标设备交接及消费者完整输出、loss 与输入梯度 / explicit CPU-to-device handoff and complete consumer output, loss and input gradient | Verified | [Execution summary](#execution-guide-docs-source-image-process-mdx-cuda) | — |
| AMD / ROCm | task:docs/source/image_process.mdx; scope: CPU 预处理后的显式设备交接尚未在该后端验证 / explicit device handoff after CPU preprocessing has not been verified on this backend; declared_scope: PIL 映射与 torchvision Compose(ColorJitter, ToTensor) / PIL map and torchvision Compose(ColorJitter, ToTensor)；显式 CPU→目标设备交接及消费者完整输出、loss 与输入梯度 / explicit CPU-to-device handoff and complete consumer output, loss and input gradient | Unverified | — | — |
| Ascend | task:docs/source/image_process.mdx; scope: CPU 预处理后的显式设备交接尚未在该后端验证 / explicit device handoff after CPU preprocessing has not been verified on this backend; declared_scope: PIL 映射与 torchvision Compose(ColorJitter, ToTensor) / PIL map and torchvision Compose(ColorJitter, ToTensor)；显式 CPU→目标设备交接及消费者完整输出、loss 与输入梯度 / explicit CPU-to-device handoff and complete consumer output, loss and input gradient | Unverified | — | — |

<a id="docs-source-image-dataset-mdx"></a>

## Create an image dataset

[Official task](https://github.com/huggingface/datasets/blob/921c2a7c0c9494e86fd145e03f68d12fa4ef90a2/docs/source/image_dataset.mdx)

| Device | Selected scope | Result | Evidence | Not covered |
|---|---|---|---|---|
| CPU | task:docs/source/image_dataset.mdx; selection: workflow: docs/source/image_dataset.mdx; input: documented representative configuration; device: cpu; declared_scope: ImageFolder 结构与元数据、自动检测 / ImageFolder layout, metadata and auto-detection; scope_exclusions: Dataset.push_to_hub and HfApi.upload_folder need Hub credentials; the multi-file (*_file_name/*_file_names) metadata variants, WebDataset and Lance sections were not exercised | Partially verified | [Execution summary](#execution-guide-docs-source-image-dataset-mdx-cpu) | Dataset.push_to_hub and HfApi.upload_folder need Hub credentials; the multi-file (*_file_name/*_file_names) metadata variants, WebDataset and Lance sections were not exercised |
| NVIDIA / CUDA | task:docs/source/image_dataset.mdx; scope: 主机侧数据/IO 工作流，官方 guide 不涉及张量设备放置 / host-side data and I/O workflow; the official guide documents no tensor device placement; declared_scope: ImageFolder 结构与元数据、自动检测 / ImageFolder layout, metadata and auto-detection; scope_exclusions: Dataset.push_to_hub and HfApi.upload_folder need Hub credentials; the multi-file (*_file_name/*_file_names) metadata variants, WebDataset and Lance sections were not exercised | Not applicable | — | Dataset.push_to_hub and HfApi.upload_folder need Hub credentials; the multi-file (*_file_name/*_file_names) metadata variants, WebDataset and Lance sections were not exercised |
| AMD / ROCm | task:docs/source/image_dataset.mdx; scope: 主机侧数据/IO 工作流，官方 guide 不涉及张量设备放置 / host-side data and I/O workflow; the official guide documents no tensor device placement; declared_scope: ImageFolder 结构与元数据、自动检测 / ImageFolder layout, metadata and auto-detection; scope_exclusions: Dataset.push_to_hub and HfApi.upload_folder need Hub credentials; the multi-file (*_file_name/*_file_names) metadata variants, WebDataset and Lance sections were not exercised | Not applicable | — | Dataset.push_to_hub and HfApi.upload_folder need Hub credentials; the multi-file (*_file_name/*_file_names) metadata variants, WebDataset and Lance sections were not exercised |
| Ascend | task:docs/source/image_dataset.mdx; scope: 主机侧数据/IO 工作流，官方 guide 不涉及张量设备放置 / host-side data and I/O workflow; the official guide documents no tensor device placement; declared_scope: ImageFolder 结构与元数据、自动检测 / ImageFolder layout, metadata and auto-detection; scope_exclusions: Dataset.push_to_hub and HfApi.upload_folder need Hub credentials; the multi-file (*_file_name/*_file_names) metadata variants, WebDataset and Lance sections were not exercised | Not applicable | — | Dataset.push_to_hub and HfApi.upload_folder need Hub credentials; the multi-file (*_file_name/*_file_names) metadata variants, WebDataset and Lance sections were not exercised |

<a id="docs-source-audio-load-mdx"></a>

## Load audio data

[Official task](https://github.com/huggingface/datasets/blob/921c2a7c0c9494e86fd145e03f68d12fa4ef90a2/docs/source/audio_load.mdx)

| Device | Selected scope | Result | Evidence | Not covered |
|---|---|---|---|---|
| CPU | task:docs/source/audio_load.mdx; scope: official workflow needs 'torchcodec' (AudioFolder encoding (Audio.encode_example) and Local files/Audio decoding into a torchcodec AudioDecoder): ModuleNotFoundError: No module named 'torchcodec'; declared_scope: 官方 workflow 被阻塞 / official workflow blocked | Blocked | — | — |
| NVIDIA / CUDA | task:docs/source/audio_load.mdx; scope: 阻塞在 CPU 侧依赖；官方 guide 不涉及张量设备放置 / blocked on a CPU-side dependency; the official guide documents no tensor device placement; declared_scope: 官方 workflow 被阻塞 / official workflow blocked | Not applicable | — | — |
| AMD / ROCm | task:docs/source/audio_load.mdx; scope: 阻塞在 CPU 侧依赖；官方 guide 不涉及张量设备放置 / blocked on a CPU-side dependency; the official guide documents no tensor device placement; declared_scope: 官方 workflow 被阻塞 / official workflow blocked | Not applicable | — | — |
| Ascend | task:docs/source/audio_load.mdx; scope: 阻塞在 CPU 侧依赖；官方 guide 不涉及张量设备放置 / blocked on a CPU-side dependency; the official guide documents no tensor device placement; declared_scope: 官方 workflow 被阻塞 / official workflow blocked | Not applicable | — | — |

<a id="docs-source-audio-process-mdx"></a>

## Process audio data

[Official task](https://github.com/huggingface/datasets/blob/921c2a7c0c9494e86fd145e03f68d12fa4ef90a2/docs/source/audio_process.mdx)

| Device | Selected scope | Result | Evidence | Not covered |
|---|---|---|---|---|
| CPU | task:docs/source/audio_process.mdx; scope: official workflow needs 'torchcodec' (Cast section: decoded audio.get_all_samples().data and sample_rate after resampling): ModuleNotFoundError: No module named 'torchcodec'; declared_scope: 官方 workflow 被阻塞 / official workflow blocked | Blocked | — | — |
| NVIDIA / CUDA | task:docs/source/audio_process.mdx; scope: 阻塞在 CPU 侧依赖；官方 guide 不涉及张量设备放置 / blocked on a CPU-side dependency; the official guide documents no tensor device placement; declared_scope: 官方 workflow 被阻塞 / official workflow blocked | Not applicable | — | — |
| AMD / ROCm | task:docs/source/audio_process.mdx; scope: 阻塞在 CPU 侧依赖；官方 guide 不涉及张量设备放置 / blocked on a CPU-side dependency; the official guide documents no tensor device placement; declared_scope: 官方 workflow 被阻塞 / official workflow blocked | Not applicable | — | — |
| Ascend | task:docs/source/audio_process.mdx; scope: 阻塞在 CPU 侧依赖；官方 guide 不涉及张量设备放置 / blocked on a CPU-side dependency; the official guide documents no tensor device placement; declared_scope: 官方 workflow 被阻塞 / official workflow blocked | Not applicable | — | — |

<a id="docs-source-audio-dataset-mdx"></a>

## Create an audio dataset

[Official task](https://github.com/huggingface/datasets/blob/921c2a7c0c9494e86fd145e03f68d12fa4ef90a2/docs/source/audio_dataset.mdx)

| Device | Selected scope | Result | Evidence | Not covered |
|---|---|---|---|---|
| CPU | task:docs/source/audio_dataset.mdx; scope: official workflow needs 'torchcodec' (AudioFolder encoding via Audio.encode_example and Local files section: decoded AudioDecoder object from the audio column): ModuleNotFoundError: No module named 'torchcodec'; declared_scope: 官方 workflow 被阻塞 / official workflow blocked | Blocked | — | — |
| NVIDIA / CUDA | task:docs/source/audio_dataset.mdx; scope: 阻塞在 CPU 侧依赖；官方 guide 不涉及张量设备放置 / blocked on a CPU-side dependency; the official guide documents no tensor device placement; declared_scope: 官方 workflow 被阻塞 / official workflow blocked | Not applicable | — | — |
| AMD / ROCm | task:docs/source/audio_dataset.mdx; scope: 阻塞在 CPU 侧依赖；官方 guide 不涉及张量设备放置 / blocked on a CPU-side dependency; the official guide documents no tensor device placement; declared_scope: 官方 workflow 被阻塞 / official workflow blocked | Not applicable | — | — |
| Ascend | task:docs/source/audio_dataset.mdx; scope: 阻塞在 CPU 侧依赖；官方 guide 不涉及张量设备放置 / blocked on a CPU-side dependency; the official guide documents no tensor device placement; declared_scope: 官方 workflow 被阻塞 / official workflow blocked | Not applicable | — | — |

<a id="docs-source-video-load-mdx"></a>

## Load video data

[Official task](https://github.com/huggingface/datasets/blob/921c2a7c0c9494e86fd145e03f68d12fa4ef90a2/docs/source/video_load.mdx)

| Device | Selected scope | Result | Evidence | Not covered |
|---|---|---|---|---|
| CPU | task:docs/source/video_load.mdx; scope: official workflow needs 'torchcodec' (video decoding: Video feature to torchcodec VideoDecoder plus get_frame_at/get_frames_in_range/get_frames_played_in_range): ModuleNotFoundError: No module named 'torchcodec'; declared_scope: 官方 workflow 被阻塞 / official workflow blocked | Blocked | — | — |
| NVIDIA / CUDA | task:docs/source/video_load.mdx; scope: 阻塞在 CPU 侧依赖；官方 guide 不涉及张量设备放置 / blocked on a CPU-side dependency; the official guide documents no tensor device placement; declared_scope: 官方 workflow 被阻塞 / official workflow blocked | Not applicable | — | — |
| AMD / ROCm | task:docs/source/video_load.mdx; scope: 阻塞在 CPU 侧依赖；官方 guide 不涉及张量设备放置 / blocked on a CPU-side dependency; the official guide documents no tensor device placement; declared_scope: 官方 workflow 被阻塞 / official workflow blocked | Not applicable | — | — |
| Ascend | task:docs/source/video_load.mdx; scope: 阻塞在 CPU 侧依赖；官方 guide 不涉及张量设备放置 / blocked on a CPU-side dependency; the official guide documents no tensor device placement; declared_scope: 官方 workflow 被阻塞 / official workflow blocked | Not applicable | — | — |

<a id="docs-source-video-dataset-mdx"></a>

## Create a video dataset

[Official task](https://github.com/huggingface/datasets/blob/921c2a7c0c9494e86fd145e03f68d12fa4ef90a2/docs/source/video_dataset.mdx)

| Device | Selected scope | Result | Evidence | Not covered |
|---|---|---|---|---|
| CPU | task:docs/source/video_dataset.mdx; selection: workflow: docs/source/video_dataset.mdx; input: documented representative configuration; device: cpu; declared_scope: VideoFolder 结构与元数据 / VideoFolder layout and metadata; scope_exclusions: HfApi.upload_folder needs Hub credentials; WebDataset and Lance sections need webdataset/lance; the list-valued *_file_names variant was not exercised; .mp4 fixtures are placeholders because no encoder is installed | Partially verified | [Execution summary](#execution-guide-docs-source-video-dataset-mdx-cpu) | HfApi.upload_folder needs Hub credentials; WebDataset and Lance sections need webdataset/lance; the list-valued *_file_names variant was not exercised; .mp4 fixtures are placeholders because no encoder is installed |
| NVIDIA / CUDA | task:docs/source/video_dataset.mdx; scope: 主机侧数据/IO 工作流，官方 guide 不涉及张量设备放置 / host-side data and I/O workflow; the official guide documents no tensor device placement; declared_scope: VideoFolder 结构与元数据 / VideoFolder layout and metadata; scope_exclusions: HfApi.upload_folder needs Hub credentials; WebDataset and Lance sections need webdataset/lance; the list-valued *_file_names variant was not exercised; .mp4 fixtures are placeholders because no encoder is installed | Not applicable | — | HfApi.upload_folder needs Hub credentials; WebDataset and Lance sections need webdataset/lance; the list-valued *_file_names variant was not exercised; .mp4 fixtures are placeholders because no encoder is installed |
| AMD / ROCm | task:docs/source/video_dataset.mdx; scope: 主机侧数据/IO 工作流，官方 guide 不涉及张量设备放置 / host-side data and I/O workflow; the official guide documents no tensor device placement; declared_scope: VideoFolder 结构与元数据 / VideoFolder layout and metadata; scope_exclusions: HfApi.upload_folder needs Hub credentials; WebDataset and Lance sections need webdataset/lance; the list-valued *_file_names variant was not exercised; .mp4 fixtures are placeholders because no encoder is installed | Not applicable | — | HfApi.upload_folder needs Hub credentials; WebDataset and Lance sections need webdataset/lance; the list-valued *_file_names variant was not exercised; .mp4 fixtures are placeholders because no encoder is installed |
| Ascend | task:docs/source/video_dataset.mdx; scope: 主机侧数据/IO 工作流，官方 guide 不涉及张量设备放置 / host-side data and I/O workflow; the official guide documents no tensor device placement; declared_scope: VideoFolder 结构与元数据 / VideoFolder layout and metadata; scope_exclusions: HfApi.upload_folder needs Hub credentials; WebDataset and Lance sections need webdataset/lance; the list-valued *_file_names variant was not exercised; .mp4 fixtures are placeholders because no encoder is installed | Not applicable | — | HfApi.upload_folder needs Hub credentials; WebDataset and Lance sections need webdataset/lance; the list-valued *_file_names variant was not exercised; .mp4 fixtures are placeholders because no encoder is installed |

<a id="docs-source-document-load-mdx"></a>

## Load document data

[Official task](https://github.com/huggingface/datasets/blob/921c2a7c0c9494e86fd145e03f68d12fa4ef90a2/docs/source/document_load.mdx)

| Device | Selected scope | Result | Evidence | Not covered |
|---|---|---|---|---|
| CPU | task:docs/source/document_load.mdx; selection: workflow: docs/source/document_load.mdx; input: documented representative configuration; device: cpu; declared_scope: PDF 加载与行级解码 / PDF loading and row-wise decoding; scope_exclusions: streaming filters would decode PDF rows and were not iterated; the guide's Docling report example is represented by generated single-page PDFs | Partially verified | [Execution summary](#execution-guide-docs-source-document-load-mdx-cpu) | Dataset.decode(num_threads=...) is not available on this datasets build; streaming filters would decode PDF rows and were not iterated; the guide's Docling report example is represented by generated single-page PDFs |
| NVIDIA / CUDA | task:docs/source/document_load.mdx; scope: 主机侧数据/IO 工作流，官方 guide 不涉及张量设备放置 / host-side data and I/O workflow; the official guide documents no tensor device placement; declared_scope: PDF 加载与行级解码 / PDF loading and row-wise decoding; scope_exclusions: streaming filters would decode PDF rows and were not iterated; the guide's Docling report example is represented by generated single-page PDFs | Not applicable | — | Dataset.decode(num_threads=...) is not available on this datasets build; streaming filters would decode PDF rows and were not iterated; the guide's Docling report example is represented by generated single-page PDFs |
| AMD / ROCm | task:docs/source/document_load.mdx; scope: 主机侧数据/IO 工作流，官方 guide 不涉及张量设备放置 / host-side data and I/O workflow; the official guide documents no tensor device placement; declared_scope: PDF 加载与行级解码 / PDF loading and row-wise decoding; scope_exclusions: streaming filters would decode PDF rows and were not iterated; the guide's Docling report example is represented by generated single-page PDFs | Not applicable | — | Dataset.decode(num_threads=...) is not available on this datasets build; streaming filters would decode PDF rows and were not iterated; the guide's Docling report example is represented by generated single-page PDFs |
| Ascend | task:docs/source/document_load.mdx; scope: 主机侧数据/IO 工作流，官方 guide 不涉及张量设备放置 / host-side data and I/O workflow; the official guide documents no tensor device placement; declared_scope: PDF 加载与行级解码 / PDF loading and row-wise decoding; scope_exclusions: streaming filters would decode PDF rows and were not iterated; the guide's Docling report example is represented by generated single-page PDFs | Not applicable | — | Dataset.decode(num_threads=...) is not available on this datasets build; streaming filters would decode PDF rows and were not iterated; the guide's Docling report example is represented by generated single-page PDFs |

<a id="docs-source-document-dataset-mdx"></a>

## Create a document dataset

[Official task](https://github.com/huggingface/datasets/blob/921c2a7c0c9494e86fd145e03f68d12fa4ef90a2/docs/source/document_dataset.mdx)

| Device | Selected scope | Result | Evidence | Not covered |
|---|---|---|---|---|
| CPU | task:docs/source/document_dataset.mdx; selection: workflow: docs/source/document_dataset.mdx; input: documented representative configuration; device: cpu; declared_scope: PDF 文件夹结构与元数据 / PDF folder layout and metadata; scope_exclusions: HfApi.upload_folder needs Hub credentials; the list-valued *_file_names variant was not exercised; generated PDFs stand in for the guide's resumes/invoices | Partially verified | [Execution summary](#execution-guide-docs-source-document-dataset-mdx-cpu) | HfApi.upload_folder needs Hub credentials; the list-valued *_file_names variant was not exercised; generated PDFs stand in for the guide's resumes/invoices |
| NVIDIA / CUDA | task:docs/source/document_dataset.mdx; scope: 主机侧数据/IO 工作流，官方 guide 不涉及张量设备放置 / host-side data and I/O workflow; the official guide documents no tensor device placement; declared_scope: PDF 文件夹结构与元数据 / PDF folder layout and metadata; scope_exclusions: HfApi.upload_folder needs Hub credentials; the list-valued *_file_names variant was not exercised; generated PDFs stand in for the guide's resumes/invoices | Not applicable | — | HfApi.upload_folder needs Hub credentials; the list-valued *_file_names variant was not exercised; generated PDFs stand in for the guide's resumes/invoices |
| AMD / ROCm | task:docs/source/document_dataset.mdx; scope: 主机侧数据/IO 工作流，官方 guide 不涉及张量设备放置 / host-side data and I/O workflow; the official guide documents no tensor device placement; declared_scope: PDF 文件夹结构与元数据 / PDF folder layout and metadata; scope_exclusions: HfApi.upload_folder needs Hub credentials; the list-valued *_file_names variant was not exercised; generated PDFs stand in for the guide's resumes/invoices | Not applicable | — | HfApi.upload_folder needs Hub credentials; the list-valued *_file_names variant was not exercised; generated PDFs stand in for the guide's resumes/invoices |
| Ascend | task:docs/source/document_dataset.mdx; scope: 主机侧数据/IO 工作流，官方 guide 不涉及张量设备放置 / host-side data and I/O workflow; the official guide documents no tensor device placement; declared_scope: PDF 文件夹结构与元数据 / PDF folder layout and metadata; scope_exclusions: HfApi.upload_folder needs Hub credentials; the list-valued *_file_names variant was not exercised; generated PDFs stand in for the guide's resumes/invoices | Not applicable | — | HfApi.upload_folder needs Hub credentials; the list-valued *_file_names variant was not exercised; generated PDFs stand in for the guide's resumes/invoices |

<a id="docs-source-image-classification-mdx"></a>

## Image classification

[Official task](https://github.com/huggingface/datasets/blob/921c2a7c0c9494e86fd145e03f68d12fa4ef90a2/docs/source/image_classification.mdx)

| Device | Selected scope | Result | Evidence | Not covered |
|---|---|---|---|---|
| CPU | task:docs/source/image_classification.mdx; selection: workflow: docs/source/image_classification.mdx; input: documented representative configuration; device: cpu; declared_scope: albumentations 增强与 set_transform / albumentations augmentation with set_transform | Verified | [Execution summary](#execution-guide-docs-source-image-classification-mdx-cpu) | — |
| NVIDIA / CUDA | task:docs/source/image_classification.mdx; scope: 主机侧数据/IO 工作流，官方 guide 不涉及张量设备放置 / host-side data and I/O workflow; the official guide documents no tensor device placement; declared_scope: albumentations 增强与 set_transform / albumentations augmentation with set_transform | Not applicable | — | — |
| AMD / ROCm | task:docs/source/image_classification.mdx; scope: 主机侧数据/IO 工作流，官方 guide 不涉及张量设备放置 / host-side data and I/O workflow; the official guide documents no tensor device placement; declared_scope: albumentations 增强与 set_transform / albumentations augmentation with set_transform | Not applicable | — | — |
| Ascend | task:docs/source/image_classification.mdx; scope: 主机侧数据/IO 工作流，官方 guide 不涉及张量设备放置 / host-side data and I/O workflow; the official guide documents no tensor device placement; declared_scope: albumentations 增强与 set_transform / albumentations augmentation with set_transform | Not applicable | — | — |

<a id="docs-source-object-detection-mdx"></a>

## Object detection

[Official task](https://github.com/huggingface/datasets/blob/921c2a7c0c9494e86fd145e03f68d12fa4ef90a2/docs/source/object_detection.mdx)

| Device | Selected scope | Result | Evidence | Not covered |
|---|---|---|---|---|
| CPU | task:docs/source/object_detection.mdx; selection: workflow: docs/source/object_detection.mdx; input: documented representative configuration; device: cpu; declared_scope: COCO bbox 的 Resize/翻转增强 / Resize/flip augmentation of COCO boxes; scope_exclusions: rishitdagli/cppe-5 is replaced by one generated image with the same objects.bbox/category fields; the guide's Resize+flip respects COCO boxes | Partially verified | [Execution summary](#execution-guide-docs-source-object-detection-mdx-cpu) | rishitdagli/cppe-5 is replaced by one generated image with the same objects.bbox/category fields; the guide's Resize+flip respects COCO boxes |
| NVIDIA / CUDA | task:docs/source/object_detection.mdx; scope: 主机侧数据/IO 工作流，官方 guide 不涉及张量设备放置 / host-side data and I/O workflow; the official guide documents no tensor device placement; declared_scope: COCO bbox 的 Resize/翻转增强 / Resize/flip augmentation of COCO boxes; scope_exclusions: rishitdagli/cppe-5 is replaced by one generated image with the same objects.bbox/category fields; the guide's Resize+flip respects COCO boxes | Not applicable | — | rishitdagli/cppe-5 is replaced by one generated image with the same objects.bbox/category fields; the guide's Resize+flip respects COCO boxes |
| AMD / ROCm | task:docs/source/object_detection.mdx; scope: 主机侧数据/IO 工作流，官方 guide 不涉及张量设备放置 / host-side data and I/O workflow; the official guide documents no tensor device placement; declared_scope: COCO bbox 的 Resize/翻转增强 / Resize/flip augmentation of COCO boxes; scope_exclusions: rishitdagli/cppe-5 is replaced by one generated image with the same objects.bbox/category fields; the guide's Resize+flip respects COCO boxes | Not applicable | — | rishitdagli/cppe-5 is replaced by one generated image with the same objects.bbox/category fields; the guide's Resize+flip respects COCO boxes |
| Ascend | task:docs/source/object_detection.mdx; scope: 主机侧数据/IO 工作流，官方 guide 不涉及张量设备放置 / host-side data and I/O workflow; the official guide documents no tensor device placement; declared_scope: COCO bbox 的 Resize/翻转增强 / Resize/flip augmentation of COCO boxes; scope_exclusions: rishitdagli/cppe-5 is replaced by one generated image with the same objects.bbox/category fields; the guide's Resize+flip respects COCO boxes | Not applicable | — | rishitdagli/cppe-5 is replaced by one generated image with the same objects.bbox/category fields; the guide's Resize+flip respects COCO boxes |

<a id="docs-source-semantic-segmentation-mdx"></a>

## Semantic segmentation

[Official task](https://github.com/huggingface/datasets/blob/921c2a7c0c9494e86fd145e03f68d12fa4ef90a2/docs/source/semantic_segmentation.mdx)

| Device | Selected scope | Result | Evidence | Not covered |
|---|---|---|---|---|
| CPU | task:docs/source/semantic_segmentation.mdx; selection: workflow: docs/source/semantic_segmentation.mdx; input: documented representative configuration; device: cpu; declared_scope: 图像/掩码的 Resize 与亮度增强 / image/mask Resize and brightness augmentation; scope_exclusions: scene_parse_150 is replaced by a generated RGB image and label mask with the same image/annotation/scene_category fields; the torchvision alternative is not exercised under the Jittor torch shim | Partially verified | [Execution summary](#execution-guide-docs-source-semantic-segmentation-mdx-cpu) | scene_parse_150 is replaced by a generated RGB image and label mask with the same image/annotation/scene_category fields; the torchvision alternative is not exercised under the Jittor torch shim |
| NVIDIA / CUDA | task:docs/source/semantic_segmentation.mdx; scope: 主机侧数据/IO 工作流，官方 guide 不涉及张量设备放置 / host-side data and I/O workflow; the official guide documents no tensor device placement; declared_scope: 图像/掩码的 Resize 与亮度增强 / image/mask Resize and brightness augmentation; scope_exclusions: scene_parse_150 is replaced by a generated RGB image and label mask with the same image/annotation/scene_category fields; the torchvision alternative is not exercised under the Jittor torch shim | Not applicable | — | scene_parse_150 is replaced by a generated RGB image and label mask with the same image/annotation/scene_category fields; the torchvision alternative is not exercised under the Jittor torch shim |
| AMD / ROCm | task:docs/source/semantic_segmentation.mdx; scope: 主机侧数据/IO 工作流，官方 guide 不涉及张量设备放置 / host-side data and I/O workflow; the official guide documents no tensor device placement; declared_scope: 图像/掩码的 Resize 与亮度增强 / image/mask Resize and brightness augmentation; scope_exclusions: scene_parse_150 is replaced by a generated RGB image and label mask with the same image/annotation/scene_category fields; the torchvision alternative is not exercised under the Jittor torch shim | Not applicable | — | scene_parse_150 is replaced by a generated RGB image and label mask with the same image/annotation/scene_category fields; the torchvision alternative is not exercised under the Jittor torch shim |
| Ascend | task:docs/source/semantic_segmentation.mdx; scope: 主机侧数据/IO 工作流，官方 guide 不涉及张量设备放置 / host-side data and I/O workflow; the official guide documents no tensor device placement; declared_scope: 图像/掩码的 Resize 与亮度增强 / image/mask Resize and brightness augmentation; scope_exclusions: scene_parse_150 is replaced by a generated RGB image and label mask with the same image/annotation/scene_category fields; the torchvision alternative is not exercised under the Jittor torch shim | Not applicable | — | scene_parse_150 is replaced by a generated RGB image and label mask with the same image/annotation/scene_category fields; the torchvision alternative is not exercised under the Jittor torch shim |

<a id="docs-source-depth-estimation-mdx"></a>

## Depth estimation

[Official task](https://github.com/huggingface/datasets/blob/921c2a7c0c9494e86fd145e03f68d12fa4ef90a2/docs/source/depth_estimation.mdx)

| Device | Selected scope | Result | Evidence | Not covered |
|---|---|---|---|---|
| CPU | task:docs/source/depth_estimation.mdx; selection: workflow: docs/source/depth_estimation.mdx; input: documented representative configuration; device: cpu; declared_scope: 图像/深度对的 additional_targets 增强 / image/depth additional_targets augmentation; scope_exclusions: sayakpaul/nyu_depth_v2 is replaced by a generated RGB image and float32 TIFF depth map; additional_targets maps the depth target to mask | Partially verified | [Execution summary](#execution-guide-docs-source-depth-estimation-mdx-cpu) | sayakpaul/nyu_depth_v2 is replaced by a generated RGB image and float32 TIFF depth map; additional_targets maps the depth target to mask |
| NVIDIA / CUDA | task:docs/source/depth_estimation.mdx; scope: 主机侧数据/IO 工作流，官方 guide 不涉及张量设备放置 / host-side data and I/O workflow; the official guide documents no tensor device placement; declared_scope: 图像/深度对的 additional_targets 增强 / image/depth additional_targets augmentation; scope_exclusions: sayakpaul/nyu_depth_v2 is replaced by a generated RGB image and float32 TIFF depth map; additional_targets maps the depth target to mask | Not applicable | — | sayakpaul/nyu_depth_v2 is replaced by a generated RGB image and float32 TIFF depth map; additional_targets maps the depth target to mask |
| AMD / ROCm | task:docs/source/depth_estimation.mdx; scope: 主机侧数据/IO 工作流，官方 guide 不涉及张量设备放置 / host-side data and I/O workflow; the official guide documents no tensor device placement; declared_scope: 图像/深度对的 additional_targets 增强 / image/depth additional_targets augmentation; scope_exclusions: sayakpaul/nyu_depth_v2 is replaced by a generated RGB image and float32 TIFF depth map; additional_targets maps the depth target to mask | Not applicable | — | sayakpaul/nyu_depth_v2 is replaced by a generated RGB image and float32 TIFF depth map; additional_targets maps the depth target to mask |
| Ascend | task:docs/source/depth_estimation.mdx; scope: 主机侧数据/IO 工作流，官方 guide 不涉及张量设备放置 / host-side data and I/O workflow; the official guide documents no tensor device placement; declared_scope: 图像/深度对的 additional_targets 增强 / image/depth additional_targets augmentation; scope_exclusions: sayakpaul/nyu_depth_v2 is replaced by a generated RGB image and float32 TIFF depth map; additional_targets maps the depth target to mask | Not applicable | — | sayakpaul/nyu_depth_v2 is replaced by a generated RGB image and float32 TIFF depth map; additional_targets maps the depth target to mask |

<a id="docs-source-faiss-es-mdx"></a>

## Search index

[Official task](https://github.com/huggingface/datasets/blob/921c2a7c0c9494e86fd145e03f68d12fa4ef90a2/docs/source/faiss_es.mdx)

| Device | Selected scope | Result | Evidence | Not covered |
|---|---|---|---|---|
| CPU | task:docs/source/faiss_es.mdx; selection: workflow: docs/source/faiss_es.mdx; input: documented representative configuration; device: cpu; declared_scope: 本地 FAISS 索引、近邻与范围检索、保存及重载，使用固定本地嵌入 / local FAISS index, nearest/range search, save and reload with fixed local embeddings | Partially verified | [Execution summary](#execution-guide-docs-source-faiss-es-mdx-cpu) | Elasticsearch sub-sections not exercised: no local Elasticsearch server, and the client import fails (ModuleNotFoundError: No module named 'elasticsearch'); DPR context/question encoders not exercised (transformers and a real torch runtime are unavailable); deterministic local embeddings stand in for the guide's DPR vectors, and crime_and_punish is replaced by representative rows |
| NVIDIA / CUDA | task:docs/source/faiss_es.mdx; scope: 主机侧数据/IO 工作流，官方 guide 不涉及张量设备放置 / host-side data and I/O workflow; the official guide documents no tensor device placement; declared_scope: 本地 FAISS 索引、近邻与范围检索、保存及重载，使用固定本地嵌入 / local FAISS index, nearest/range search, save and reload with fixed local embeddings | Not applicable | — | Elasticsearch sub-sections not exercised: no local Elasticsearch server, and the client import fails (ModuleNotFoundError: No module named 'elasticsearch'); DPR context/question encoders not exercised (transformers and a real torch runtime are unavailable); deterministic local embeddings stand in for the guide's DPR vectors, and crime_and_punish is replaced by representative rows |
| AMD / ROCm | task:docs/source/faiss_es.mdx; scope: 主机侧数据/IO 工作流，官方 guide 不涉及张量设备放置 / host-side data and I/O workflow; the official guide documents no tensor device placement; declared_scope: 本地 FAISS 索引、近邻与范围检索、保存及重载，使用固定本地嵌入 / local FAISS index, nearest/range search, save and reload with fixed local embeddings | Not applicable | — | Elasticsearch sub-sections not exercised: no local Elasticsearch server, and the client import fails (ModuleNotFoundError: No module named 'elasticsearch'); DPR context/question encoders not exercised (transformers and a real torch runtime are unavailable); deterministic local embeddings stand in for the guide's DPR vectors, and crime_and_punish is replaced by representative rows |
| Ascend | task:docs/source/faiss_es.mdx; scope: 主机侧数据/IO 工作流，官方 guide 不涉及张量设备放置 / host-side data and I/O workflow; the official guide documents no tensor device placement; declared_scope: 本地 FAISS 索引、近邻与范围检索、保存及重载，使用固定本地嵌入 / local FAISS index, nearest/range search, save and reload with fixed local embeddings | Not applicable | — | Elasticsearch sub-sections not exercised: no local Elasticsearch server, and the client import fails (ModuleNotFoundError: No module named 'elasticsearch'); DPR context/question encoders not exercised (transformers and a real torch runtime are unavailable); deterministic local embeddings stand in for the guide's DPR vectors, and crime_and_punish is replaced by representative rows |

<a id="docs-source-tsfile-load-mdx"></a>

## Load TsFile data

[Official task](https://github.com/huggingface/datasets/blob/921c2a7c0c9494e86fd145e03f68d12fa4ef90a2/docs/source/tsfile_load.mdx)

| Device | Selected scope | Result | Evidence | Not covered |
|---|---|---|---|---|
| CPU | task:docs/source/tsfile_load.mdx; selection: workflow: docs/source/tsfile_load.mdx; input: documented representative configuration; device: cpu; declared_scope: 官方 Hub 示例、columns、整数时间窗与 timestamp_unit/tz / official Hub example, columns, integer time window and timestamp_unit/tz; scope_exclusions: the datetime/date/ISO spellings of start_time/end_time raise TypeError in the pinned datasets builder (it forwards the value to tsfile, which expects an int); the documented integer-epoch form is exercised instead; local data_files mapping, table_name selection, multi-file schema evolution, on_bad_files and the memory/output batching parameters are not exercised | Partially verified | [Execution summary](#execution-guide-docs-source-tsfile-load-mdx-cpu) | the datetime/date/ISO spellings of start_time/end_time raise TypeError in the pinned datasets builder (it forwards the value to tsfile, which expects an int); the documented integer-epoch form is exercised instead; local data_files mapping, table_name selection, multi-file schema evolution, on_bad_files and the memory/output batching parameters are not exercised |
| NVIDIA / CUDA | task:docs/source/tsfile_load.mdx; scope: 主机侧数据/IO 工作流，官方 guide 不涉及张量设备放置 / host-side data and I/O workflow; the official guide documents no tensor device placement; declared_scope: 官方 Hub 示例、columns、整数时间窗与 timestamp_unit/tz / official Hub example, columns, integer time window and timestamp_unit/tz; scope_exclusions: the datetime/date/ISO spellings of start_time/end_time raise TypeError in the pinned datasets builder (it forwards the value to tsfile, which expects an int); the documented integer-epoch form is exercised instead; local data_files mapping, table_name selection, multi-file schema evolution, on_bad_files and the memory/output batching parameters are not exercised | Not applicable | — | the datetime/date/ISO spellings of start_time/end_time raise TypeError in the pinned datasets builder (it forwards the value to tsfile, which expects an int); the documented integer-epoch form is exercised instead; local data_files mapping, table_name selection, multi-file schema evolution, on_bad_files and the memory/output batching parameters are not exercised |
| AMD / ROCm | task:docs/source/tsfile_load.mdx; scope: 主机侧数据/IO 工作流，官方 guide 不涉及张量设备放置 / host-side data and I/O workflow; the official guide documents no tensor device placement; declared_scope: 官方 Hub 示例、columns、整数时间窗与 timestamp_unit/tz / official Hub example, columns, integer time window and timestamp_unit/tz; scope_exclusions: the datetime/date/ISO spellings of start_time/end_time raise TypeError in the pinned datasets builder (it forwards the value to tsfile, which expects an int); the documented integer-epoch form is exercised instead; local data_files mapping, table_name selection, multi-file schema evolution, on_bad_files and the memory/output batching parameters are not exercised | Not applicable | — | the datetime/date/ISO spellings of start_time/end_time raise TypeError in the pinned datasets builder (it forwards the value to tsfile, which expects an int); the documented integer-epoch form is exercised instead; local data_files mapping, table_name selection, multi-file schema evolution, on_bad_files and the memory/output batching parameters are not exercised |
| Ascend | task:docs/source/tsfile_load.mdx; scope: 主机侧数据/IO 工作流，官方 guide 不涉及张量设备放置 / host-side data and I/O workflow; the official guide documents no tensor device placement; declared_scope: 官方 Hub 示例、columns、整数时间窗与 timestamp_unit/tz / official Hub example, columns, integer time window and timestamp_unit/tz; scope_exclusions: the datetime/date/ISO spellings of start_time/end_time raise TypeError in the pinned datasets builder (it forwards the value to tsfile, which expects an int); the documented integer-epoch form is exercised instead; local data_files mapping, table_name selection, multi-file schema evolution, on_bad_files and the memory/output batching parameters are not exercised | Not applicable | — | the datetime/date/ISO spellings of start_time/end_time raise TypeError in the pinned datasets builder (it forwards the value to tsfile, which expects an int); the documented integer-epoch form is exercised instead; local data_files mapping, table_name selection, multi-file schema evolution, on_bad_files and the memory/output batching parameters are not exercised |

<a id="docs-source-mesh-load-mdx"></a>

## Load mesh data

[Official task](https://github.com/huggingface/datasets/blob/921c2a7c0c9494e86fd145e03f68d12fa4ef90a2/docs/source/mesh_load.mdx)

| Device | Selected scope | Result | Evidence | Not covered |
|---|---|---|---|---|
| CPU | task:docs/source/mesh_load.mdx; selection: workflow: docs/source/mesh_load.mdx; input: documented representative configuration; device: cpu; declared_scope: Mesh 解码、MeshFolder 标签与流式 decode(False) / Mesh decode, MeshFolder labels and streaming decode(False); scope_exclusions: the Hub example VINAY-UMRETHE/My-Mesh-Dataset is replaced by generated local .glb/.ply/.stl files; the MeshFolder sections run against a local four-file tree | Partially verified | [Execution summary](#execution-guide-docs-source-mesh-load-mdx-cpu) | the Hub example VINAY-UMRETHE/My-Mesh-Dataset is replaced by generated local .glb/.ply/.stl files; the MeshFolder sections run against a local four-file tree |
| NVIDIA / CUDA | task:docs/source/mesh_load.mdx; scope: 主机侧数据/IO 工作流，官方 guide 不涉及张量设备放置 / host-side data and I/O workflow; the official guide documents no tensor device placement; declared_scope: Mesh 解码、MeshFolder 标签与流式 decode(False) / Mesh decode, MeshFolder labels and streaming decode(False); scope_exclusions: the Hub example VINAY-UMRETHE/My-Mesh-Dataset is replaced by generated local .glb/.ply/.stl files; the MeshFolder sections run against a local four-file tree | Not applicable | — | the Hub example VINAY-UMRETHE/My-Mesh-Dataset is replaced by generated local .glb/.ply/.stl files; the MeshFolder sections run against a local four-file tree |
| AMD / ROCm | task:docs/source/mesh_load.mdx; scope: 主机侧数据/IO 工作流，官方 guide 不涉及张量设备放置 / host-side data and I/O workflow; the official guide documents no tensor device placement; declared_scope: Mesh 解码、MeshFolder 标签与流式 decode(False) / Mesh decode, MeshFolder labels and streaming decode(False); scope_exclusions: the Hub example VINAY-UMRETHE/My-Mesh-Dataset is replaced by generated local .glb/.ply/.stl files; the MeshFolder sections run against a local four-file tree | Not applicable | — | the Hub example VINAY-UMRETHE/My-Mesh-Dataset is replaced by generated local .glb/.ply/.stl files; the MeshFolder sections run against a local four-file tree |
| Ascend | task:docs/source/mesh_load.mdx; scope: 主机侧数据/IO 工作流，官方 guide 不涉及张量设备放置 / host-side data and I/O workflow; the official guide documents no tensor device placement; declared_scope: Mesh 解码、MeshFolder 标签与流式 decode(False) / Mesh decode, MeshFolder labels and streaming decode(False); scope_exclusions: the Hub example VINAY-UMRETHE/My-Mesh-Dataset is replaced by generated local .glb/.ply/.stl files; the MeshFolder sections run against a local four-file tree | Not applicable | — | the Hub example VINAY-UMRETHE/My-Mesh-Dataset is replaced by generated local .glb/.ply/.stl files; the MeshFolder sections run against a local four-file tree |

<a id="docs-source-mesh-dataset-mdx"></a>

## Create a mesh dataset

[Official task](https://github.com/huggingface/datasets/blob/921c2a7c0c9494e86fd145e03f68d12fa4ef90a2/docs/source/mesh_dataset.mdx)

| Device | Selected scope | Result | Evidence | Not covered |
|---|---|---|---|---|
| CPU | task:docs/source/mesh_dataset.mdx; selection: workflow: docs/source/mesh_dataset.mdx; input: documented representative configuration; device: cpu; declared_scope: MeshFolder 结构、标签与元数据 / MeshFolder layout, labels and metadata; scope_exclusions: push_to_hub is not exercised: it needs an authenticated Hub write token; zip archives and Parquet metadata streaming are also left uncovered | Partially verified | [Execution summary](#execution-guide-docs-source-mesh-dataset-mdx-cpu) | push_to_hub is not exercised: it needs an authenticated Hub write token; zip archives and Parquet metadata streaming are also left uncovered |
| NVIDIA / CUDA | task:docs/source/mesh_dataset.mdx; scope: 主机侧数据/IO 工作流，官方 guide 不涉及张量设备放置 / host-side data and I/O workflow; the official guide documents no tensor device placement; declared_scope: MeshFolder 结构、标签与元数据 / MeshFolder layout, labels and metadata; scope_exclusions: push_to_hub is not exercised: it needs an authenticated Hub write token; zip archives and Parquet metadata streaming are also left uncovered | Not applicable | — | push_to_hub is not exercised: it needs an authenticated Hub write token; zip archives and Parquet metadata streaming are also left uncovered |
| AMD / ROCm | task:docs/source/mesh_dataset.mdx; scope: 主机侧数据/IO 工作流，官方 guide 不涉及张量设备放置 / host-side data and I/O workflow; the official guide documents no tensor device placement; declared_scope: MeshFolder 结构、标签与元数据 / MeshFolder layout, labels and metadata; scope_exclusions: push_to_hub is not exercised: it needs an authenticated Hub write token; zip archives and Parquet metadata streaming are also left uncovered | Not applicable | — | push_to_hub is not exercised: it needs an authenticated Hub write token; zip archives and Parquet metadata streaming are also left uncovered |
| Ascend | task:docs/source/mesh_dataset.mdx; scope: 主机侧数据/IO 工作流，官方 guide 不涉及张量设备放置 / host-side data and I/O workflow; the official guide documents no tensor device placement; declared_scope: MeshFolder 结构、标签与元数据 / MeshFolder layout, labels and metadata; scope_exclusions: push_to_hub is not exercised: it needs an authenticated Hub write token; zip archives and Parquet metadata streaming are also left uncovered | Not applicable | — | push_to_hub is not exercised: it needs an authenticated Hub write token; zip archives and Parquet metadata streaming are also left uncovered |

<a id="docs-source-nifti-dataset-mdx"></a>

## Create a medical imaging dataset

[Official task](https://github.com/huggingface/datasets/blob/921c2a7c0c9494e86fd145e03f68d12fa4ef90a2/docs/source/nifti_dataset.mdx)

| Device | Selected scope | Result | Evidence | Not covered |
|---|---|---|---|---|
| CPU | task:docs/source/nifti_dataset.mdx; selection: workflow: docs/source/nifti_dataset.mdx; input: documented representative configuration; device: cpu; declared_scope: Nifti 解码、文件夹元数据、torch 转换、设备消费者/梯度与 matplotlib 切片绘制 / Nifti decode, folder metadata, torch conversion, explicit device consumer/gradient and matplotlib slice plotting; scope_exclusions: push_to_hub/loading a personal Hub NIfTI repository is not exercised: it needs an authenticated Hub write token | Verified | [Execution summary](#execution-guide-docs-source-nifti-dataset-mdx-cpu) | — |
| NVIDIA / CUDA | task:docs/source/nifti_dataset.mdx; selection: workflow: docs/source/nifti_dataset.mdx; input: documented representative configuration; device: cuda; declared_scope: Nifti 解码、文件夹元数据、torch 转换、设备消费者/梯度与 matplotlib 切片绘制 / Nifti decode, folder metadata, torch conversion, explicit device consumer/gradient and matplotlib slice plotting; scope_exclusions: push_to_hub/loading a personal Hub NIfTI repository is not exercised: it needs an authenticated Hub write token | Verified | [Execution summary](#execution-guide-docs-source-nifti-dataset-mdx-cuda) | — |
| AMD / ROCm | task:docs/source/nifti_dataset.mdx; scope: 本集群无 AMD ROCm 硬件 / no AMD ROCm hardware on this cluster; declared_scope: Nifti 解码、文件夹元数据、torch 转换、设备消费者/梯度与 matplotlib 切片绘制 / Nifti decode, folder metadata, torch conversion, explicit device consumer/gradient and matplotlib slice plotting; scope_exclusions: push_to_hub/loading a personal Hub NIfTI repository is not exercised: it needs an authenticated Hub write token | Blocked | — | — |
| Ascend | task:docs/source/nifti_dataset.mdx; scope: 本集群无 Ascend 硬件 / no Ascend hardware on this cluster; declared_scope: Nifti 解码、文件夹元数据、torch 转换、设备消费者/梯度与 matplotlib 切片绘制 / Nifti decode, folder metadata, torch conversion, explicit device consumer/gradient and matplotlib slice plotting; scope_exclusions: push_to_hub/loading a personal Hub NIfTI repository is not exercised: it needs an authenticated Hub write token | Blocked | — | — |

<a id="execution-results"></a>

## Execution summaries

<a id="execution-guide-docs-source-loading-mdx-hugging-face-hub-cpu"></a>

### guide-docs-source-loading-mdx-hugging-face-hub-cpu

| Field | Recorded value |
|---|---|
| backend | jittor |
| device | cpu |
| hardware | Intel(R) Xeon(R) Gold 6348 CPU @ 2.60GHz |
| exit_code | 0 |
| collected_nodes | 0 |
| call_results |  |
| versions |  |
| upstream_commit | 921c2a7c0c9494e86fd145e03f68d12fa4ef90a2 |
| framework_source_commit | e9f936937565ecf5608eabaa86b82f91385fcd60 |
| fallback_before | 0 |
| fallback_after | — |
| placement_scope | Jittor Var ownership and declared device asserted for every tensor value; remaining steps are host data operations |
| scope | — |
| selection | input: documented representative configuration |
| assertions | checks: name: splits; observed: ['test', 'train'], name: train rows; observed: 5, name: test rows; observed: 5, name: train columns; observed: ['id', 'package_name', 'review', 'date', 'star', 'version_id'], name: revision rows; observed: {'train': '5', 'test': '5'}, name: data_files rows; observed: 2; notes: —; optional_dependencies: ; reported: workflow: load_dataset(repo_id), revision=main, data_files mapping |
| upstream | version: 5.0.1; wheel_sha256: 9fbf73688f8c18f7529b4fe592abd04015f81d1e58001e4bac73ffb2b39d7cc4; payload_sha256: e39a9a423532ef288081c353ce8d06d996be03aaa1afb98686f8f7e726128dbb |
| setup_results |  |
| command | /home/cgq/jittor-lab/worktrees/hf-ecosystem-migration/datasets/tools/run_guide_tasks.py --task 'docs/source/loading.mdx#hugging-face-hub' --device cpu --evidence /data6/cgq/jittor-lab/_state/hf-ecosystem-migration/20261108-r1/evidence/datasets-guides-release/guide-docs-source-loading-mdx-hugging-face-hub-cpu.json --record --optional-path /data6/cgq/jittor-lab/_state/hf-ecosystem-migration/20261108-r1/datasets-extras-overlay |
| error | — |

Original selected nodes:


<a id="execution-guide-docs-source-loading-mdx-local-and-remote-files-cpu"></a>

### guide-docs-source-loading-mdx-local-and-remote-files-cpu

| Field | Recorded value |
|---|---|
| backend | jittor |
| device | cpu |
| hardware | Intel(R) Xeon(R) Gold 6348 CPU @ 2.60GHz |
| exit_code | 0 |
| collected_nodes | 0 |
| call_results |  |
| versions |  |
| upstream_commit | 921c2a7c0c9494e86fd145e03f68d12fa4ef90a2 |
| framework_source_commit | e9f936937565ecf5608eabaa86b82f91385fcd60 |
| fallback_before | 0 |
| fallback_after | — |
| placement_scope | Jittor Var ownership and declared device asserted for every tensor value; remaining steps are host data operations |
| scope | — |
| selection | input: documented representative configuration |
| assertions | checks: name: csv rows; observed: 2, name: csv features; observed: {'a': "Value('int64')", 'b': "Value('float64')", 'c': "Value('large_string')", 'd': "Value('bool')"}, name: json rows; observed: 2, name: nested json rows; observed: 2, name: parquet rows; observed: 3, name: arrow rows; observed: 3, name: from_file rows; observed: 3, name: remote csv rows; observed: 5, name: hf:// csv rows; observed: 5; notes: —; optional_dependencies: ; reported: workflow: load_dataset for csv/json/nested-json/parquet/arrow, remote HTTP and hf:// files |
| upstream | version: 5.0.1; wheel_sha256: 9fbf73688f8c18f7529b4fe592abd04015f81d1e58001e4bac73ffb2b39d7cc4; payload_sha256: e39a9a423532ef288081c353ce8d06d996be03aaa1afb98686f8f7e726128dbb |
| setup_results |  |
| command | /home/cgq/jittor-lab/worktrees/hf-ecosystem-migration/datasets/tools/run_guide_tasks.py --task 'docs/source/loading.mdx#local-and-remote-files' --device cpu --evidence /data6/cgq/jittor-lab/_state/hf-ecosystem-migration/20261108-r1/evidence/datasets-guides-release/guide-docs-source-loading-mdx-local-and-remote-files-cpu.json --record --optional-path /data6/cgq/jittor-lab/_state/hf-ecosystem-migration/20261108-r1/datasets-extras-overlay |
| error | — |

Original selected nodes:


<a id="execution-guide-docs-source-loading-mdx-in-memory-data-cpu"></a>

### guide-docs-source-loading-mdx-in-memory-data-cpu

| Field | Recorded value |
|---|---|
| backend | jittor |
| device | cpu |
| hardware | Intel(R) Xeon(R) Gold 6348 CPU @ 2.60GHz |
| exit_code | 0 |
| collected_nodes | 0 |
| call_results |  |
| versions |  |
| upstream_commit | 921c2a7c0c9494e86fd145e03f68d12fa4ef90a2 |
| framework_source_commit | e9f936937565ecf5608eabaa86b82f91385fcd60 |
| fallback_before | 0 |
| fallback_after | — |
| placement_scope | Jittor Var ownership and declared device asserted for every tensor value; remaining steps are host data operations |
| scope | — |
| selection | input: documented representative configuration |
| assertions | checks: name: from_dict; observed: Column([1, 2, 3]), name: from_list; observed: Column([1, 2, 3]), name: from_generator; observed: Column([1, 2, 3]), name: from_pandas rows; observed: 3, name: sharded generator rows; observed: 6, name: sharded generator fields; observed: ['line'], name: dataloader batch; observed: {'line': "'line 3-0'"}; notes: —; optional_dependencies: ; reported: workflow: Dataset.from_dict/from_list/from_generator/from_pandas and sharded IterableDataset DataLoader |
| upstream | version: 5.0.1; wheel_sha256: 9fbf73688f8c18f7529b4fe592abd04015f81d1e58001e4bac73ffb2b39d7cc4; payload_sha256: e39a9a423532ef288081c353ce8d06d996be03aaa1afb98686f8f7e726128dbb |
| setup_results |  |
| command | /home/cgq/jittor-lab/worktrees/hf-ecosystem-migration/datasets/tools/run_guide_tasks.py --task 'docs/source/loading.mdx#in-memory-data' --device cpu --evidence /data6/cgq/jittor-lab/_state/hf-ecosystem-migration/20261108-r1/evidence/datasets-guides-release/guide-docs-source-loading-mdx-in-memory-data-cpu.json --record --optional-path /data6/cgq/jittor-lab/_state/hf-ecosystem-migration/20261108-r1/datasets-extras-overlay |
| error | — |

Original selected nodes:


<a id="execution-guide-docs-source-process-mdx-sort-shuffle-select-split-and-shard-cpu"></a>

### guide-docs-source-process-mdx-sort-shuffle-select-split-and-shard-cpu

| Field | Recorded value |
|---|---|
| backend | jittor |
| device | cpu |
| hardware | Intel(R) Xeon(R) Gold 6348 CPU @ 2.60GHz |
| exit_code | 0 |
| collected_nodes | 0 |
| call_results |  |
| versions |  |
| upstream_commit | 921c2a7c0c9494e86fd145e03f68d12fa4ef90a2 |
| framework_source_commit | e9f936937565ecf5608eabaa86b82f91385fcd60 |
| fallback_before | 0 |
| fallback_after | — |
| placement_scope | Jittor Var ownership and declared device asserted for every tensor value; remaining steps are host data operations |
| scope | — |
| selection | input: documented representative configuration |
| assertions | checks: name: mrpc train rows; observed: 3668, name: sorted labels are monotonic; observed: Column([0, 0, 0, 0, 0, ...]), name: sorted first ten; observed: [0, 0, 0, 0, 0, 0, 0, 0, '... (10 items)'], name: sorted last ten; observed: [1, 1, 1, 1, 1, 1, 1, 1, '... (10 items)'], name: shuffle preserves rows; observed: 3668, name: shuffle preserves labels; observed: [0, 0, 0, 0, 0, 0, 0, 0, '... (3668 items)'], name: iterable shuffle rows; observed: 16, name: select rows; observed: 6, name: filter 'Ar' rows; observed: 6, name: filter even rows; observed: 1834, name: split sizes; observed: {'train': '3301', 'test': '367'}, name: shard rows; observed: 6250; notes: —; optional_dependencies: ; reported: workflow: sort, shuffle, select, filter, train_test_split, shard, iterable shuffle |
| upstream | version: 5.0.1; wheel_sha256: 9fbf73688f8c18f7529b4fe592abd04015f81d1e58001e4bac73ffb2b39d7cc4; payload_sha256: e39a9a423532ef288081c353ce8d06d996be03aaa1afb98686f8f7e726128dbb |
| setup_results |  |
| command | /home/cgq/jittor-lab/worktrees/hf-ecosystem-migration/datasets/tools/run_guide_tasks.py --task 'docs/source/process.mdx#sort-shuffle-select-split-and-shard' --device cpu --evidence /data6/cgq/jittor-lab/_state/hf-ecosystem-migration/20261108-r1/evidence/datasets-guides-release/guide-docs-source-process-mdx-sort-shuffle-select-split-and-shard-cpu.json --record --optional-path /data6/cgq/jittor-lab/_state/hf-ecosystem-migration/20261108-r1/datasets-extras-overlay |
| error | — |

Original selected nodes:


<a id="execution-guide-docs-source-process-mdx-map-cpu"></a>

### guide-docs-source-process-mdx-map-cpu

| Field | Recorded value |
|---|---|
| backend | jittor |
| device | cpu |
| hardware | Intel(R) Xeon(R) Gold 6348 CPU @ 2.60GHz |
| exit_code | 0 |
| collected_nodes | 0 |
| call_results |  |
| versions |  |
| upstream_commit | 921c2a7c0c9494e86fd145e03f68d12fa4ef90a2 |
| framework_source_commit | e9f936937565ecf5608eabaa86b82f91385fcd60 |
| fallback_before | 0 |
| fallback_after | — |
| placement_scope | Jittor Var ownership and declared device asserted for every tensor value; remaining steps are host data operations |
| scope | — |
| selection | input: documented representative configuration |
| assertions | checks: name: add_prefix first; observed: 'My sentence: ', name: remove_columns schema; observed: ['sentence2', 'label', 'idx', 'new_sentence'], name: with_indices prefix; observed: '0: ', name: num_proc map matches; observed: ['0: Referring to him as only " the witness " , Amrozi accused his brother of deliberately distorting his evidence .', "1: Yucaipa bought Dominick 's in 1995 for $ 693 million and sold it to Safeway for $ 1.8 billion in 1998 .", "2: On June, name: chunked rows; observed: 10470, name: chunk width; observed: 50, name: DatasetDict.map splits; observed: ['test', 'train', 'validation'], name: DatasetDict.map rows; observed: 3668; notes: transformers pipeline augmentation, async API inference, rank/GPU and distributed barriers are not exercised in this fixed CPU environment; optional_dependencies: ; reported: workflow: map single/batched/with_indices/remove_columns/num_proc, DatasetDict.map |
| upstream | version: 5.0.1; wheel_sha256: 9fbf73688f8c18f7529b4fe592abd04015f81d1e58001e4bac73ffb2b39d7cc4; payload_sha256: e39a9a423532ef288081c353ce8d06d996be03aaa1afb98686f8f7e726128dbb |
| setup_results |  |
| command | /home/cgq/jittor-lab/worktrees/hf-ecosystem-migration/datasets/tools/run_guide_tasks.py --task 'docs/source/process.mdx#map' --device cpu --evidence /data6/cgq/jittor-lab/_state/hf-ecosystem-migration/20261108-r1/evidence/datasets-guides-release/guide-docs-source-process-mdx-map-cpu.json --record --optional-path /data6/cgq/jittor-lab/_state/hf-ecosystem-migration/20261108-r1/datasets-extras-overlay |
| error | — |

Original selected nodes:


<a id="execution-guide-docs-source-process-mdx-rename-remove-cast-and-flatten-cpu"></a>

### guide-docs-source-process-mdx-rename-remove-cast-and-flatten-cpu

| Field | Recorded value |
|---|---|
| backend | jittor |
| device | cpu |
| hardware | Intel(R) Xeon(R) Gold 6348 CPU @ 2.60GHz |
| exit_code | 0 |
| collected_nodes | 0 |
| call_results |  |
| versions |  |
| upstream_commit | 921c2a7c0c9494e86fd145e03f68d12fa4ef90a2 |
| framework_source_commit | e9f936937565ecf5608eabaa86b82f91385fcd60 |
| fallback_before | 0 |
| fallback_after | — |
| placement_scope | Jittor Var ownership and declared device asserted for every tensor value; remaining steps are host data operations |
| scope | — |
| selection | input: documented representative configuration |
| assertions | checks: name: renamed schema; observed: ['sentenceA', 'sentenceB', 'label', 'idx'], name: removed schema; observed: ['sentenceA', 'sentenceB', 'idx'], name: remove many; observed: ['idx'], name: select_columns; observed: ['sentenceA', 'sentenceB', 'idx'], name: select single; observed: ['idx'], name: named column; observed: ['idx'], name: cast label names; observed: ['negative', 'positive'], name: cast idx type; observed: 'int64', name: flatten schema; observed: ['id', 'answers.text', 'answers.answer_start']; notes: Audio cast_column not exercised: To support encoding audio data, please install 'torchcodec'.; optional_dependencies: ; reported: workflow: rename_column, remove_columns, select_columns, cast, cast_column, flatten |
| upstream | version: 5.0.1; wheel_sha256: 9fbf73688f8c18f7529b4fe592abd04015f81d1e58001e4bac73ffb2b39d7cc4; payload_sha256: e39a9a423532ef288081c353ce8d06d996be03aaa1afb98686f8f7e726128dbb |
| setup_results |  |
| command | /home/cgq/jittor-lab/worktrees/hf-ecosystem-migration/datasets/tools/run_guide_tasks.py --task 'docs/source/process.mdx#rename-remove-cast-and-flatten' --device cpu --evidence /data6/cgq/jittor-lab/_state/hf-ecosystem-migration/20261108-r1/evidence/datasets-guides-release/guide-docs-source-process-mdx-rename-remove-cast-and-flatten-cpu.json --record --optional-path /data6/cgq/jittor-lab/_state/hf-ecosystem-migration/20261108-r1/datasets-extras-overlay |
| error | — |

Original selected nodes:


<a id="execution-guide-docs-source-process-mdx-concatenate-cpu"></a>

### guide-docs-source-process-mdx-concatenate-cpu

| Field | Recorded value |
|---|---|
| backend | jittor |
| device | cpu |
| hardware | Intel(R) Xeon(R) Gold 6348 CPU @ 2.60GHz |
| exit_code | 0 |
| collected_nodes | 0 |
| call_results |  |
| versions |  |
| upstream_commit | 921c2a7c0c9494e86fd145e03f68d12fa4ef90a2 |
| framework_source_commit | e9f936937565ecf5608eabaa86b82f91385fcd60 |
| fallback_before | 0 |
| fallback_after | — |
| placement_scope | Jittor Var ownership and declared device asserted for every tensor value; remaining steps are host data operations |
| scope | — |
| selection | input: documented representative configuration |
| assertions | checks: name: concatenate rows; observed: 3, name: concatenate order; observed: Column(['a', 'b', 'c']), name: horizontal schema; observed: ['text', 'label', 'ids'], name: interleave probabilities seed 42; observed: Column([10, 11, 20, 12, 0, ...]), name: interleave all_exhausted; observed: Column([0, 10, 20, 1, 11, ...]); notes: —; optional_dependencies: ; reported: workflow: concatenate axis 0/1 and interleave_datasets deterministic strategies |
| upstream | version: 5.0.1; wheel_sha256: 9fbf73688f8c18f7529b4fe592abd04015f81d1e58001e4bac73ffb2b39d7cc4; payload_sha256: e39a9a423532ef288081c353ce8d06d996be03aaa1afb98686f8f7e726128dbb |
| setup_results |  |
| command | /home/cgq/jittor-lab/worktrees/hf-ecosystem-migration/datasets/tools/run_guide_tasks.py --task 'docs/source/process.mdx#concatenate' --device cpu --evidence /data6/cgq/jittor-lab/_state/hf-ecosystem-migration/20261108-r1/evidence/datasets-guides-release/guide-docs-source-process-mdx-concatenate-cpu.json --record --optional-path /data6/cgq/jittor-lab/_state/hf-ecosystem-migration/20261108-r1/datasets-extras-overlay |
| error | — |

Original selected nodes:


<a id="execution-guide-docs-source-process-mdx-save-cpu"></a>

### guide-docs-source-process-mdx-save-cpu

| Field | Recorded value |
|---|---|
| backend | jittor |
| device | cpu |
| hardware | Intel(R) Xeon(R) Gold 6348 CPU @ 2.60GHz |
| exit_code | 0 |
| collected_nodes | 0 |
| call_results |  |
| versions |  |
| upstream_commit | 921c2a7c0c9494e86fd145e03f68d12fa4ef90a2 |
| framework_source_commit | e9f936937565ecf5608eabaa86b82f91385fcd60 |
| fallback_before | 0 |
| fallback_after | — |
| placement_scope | Jittor Var ownership and declared device asserted for every tensor value; remaining steps are host data operations |
| scope | — |
| selection | input: documented representative configuration |
| assertions | checks: name: save_to_disk round trip; observed: {'text': "['foo', 'bar']", 'label': '[0, 1]'}, name: to_csv round trip; observed: {'text': "['foo', 'bar']", 'label': '[0, 1]'}, name: to_json round trip; observed: {'text': "['foo', 'bar']", 'label': '[0, 1]'}, name: to_parquet round trip; observed: {'text': "['foo', 'bar']", 'label': '[0, 1]'}, name: to_dict; observed: {'text': "['foo', 'bar']", 'label': '[0, 1]'}, name: to_pandas; observed: {'text': "['foo', 'bar']", 'label': '[0, 1]'}, name: to_polars; observed: {'text': "['foo', 'bar']", 'label': '[0, 1]'}; notes: push_to_hub and hf:// export need write credentials; local Arrow/CSV/JSON/Parquet persistence is verified; optional_dependencies: ; reported: workflow: save_to_disk/load_from_disk, to_csv/json/parquet, to_dict/to_pandas/to_polars |
| upstream | version: 5.0.1; wheel_sha256: 9fbf73688f8c18f7529b4fe592abd04015f81d1e58001e4bac73ffb2b39d7cc4; payload_sha256: e39a9a423532ef288081c353ce8d06d996be03aaa1afb98686f8f7e726128dbb |
| setup_results |  |
| command | /home/cgq/jittor-lab/worktrees/hf-ecosystem-migration/datasets/tools/run_guide_tasks.py --task 'docs/source/process.mdx#save' --device cpu --evidence /data6/cgq/jittor-lab/_state/hf-ecosystem-migration/20261108-r1/evidence/datasets-guides-release/guide-docs-source-process-mdx-save-cpu.json --record --optional-path /data6/cgq/jittor-lab/_state/hf-ecosystem-migration/20261108-r1/datasets-extras-overlay |
| error | — |

Original selected nodes:


<a id="execution-guide-docs-source-process-mdx-format-cpu"></a>

### guide-docs-source-process-mdx-format-cpu

| Field | Recorded value |
|---|---|
| backend | jittor |
| device | cpu |
| hardware | AMD EPYC 9554 64-Core Processor |
| exit_code | 0 |
| collected_nodes | 0 |
| call_results |  |
| versions |  |
| upstream_commit | 921c2a7c0c9494e86fd145e03f68d12fa4ef90a2 |
| framework_source_commit | 6af550ad8b49b3eb3cba6747bb12b1f72b2c1270 |
| fallback_before | 0 |
| fallback_after | 0 |
| placement_scope | Tensor ownership and explicit per-boundary placement asserted; host preprocessing stays on CPU and consumer tensors use the declared device |
| scope | — |
| selection | input: documented representative configuration |
| assertions | checks: name: string stays python; observed: 'foo', name: single torch token tensor; observed: owner: jittor.Var; shape: 3; dtype: torch.int64; device: cpu, name: batched torch token tensor; observed: owner: jittor.Var; shape: 2, 3; dtype: torch.int64; device: cpu, name: format reset; observed: None, name: reset token values; observed: [[0, 1, 2], [3, 4, 5]], name: set_format tensor; observed: owner: jittor.Var; shape: 3; dtype: torch.int64; device: cpu, name: set_format recorded; observed: 'torch', name: numpy batch; observed: {'text': '(2,)', 'tokens': '(2, 3)'}, name: numpy text values; observed: ['foo', 'bar'], name: pandas batch rows; observed: 2, name: pandas text values; observed: ['foo', 'bar'], name: pandas map upper; observed: ['FOO', 'BAR'], name: arrow batch type; observed: 'Table', name: arrow text values; observed: ['foo', 'bar'], name: tokenizer library version; observed: '5.9.0', name: tokenizer library source; observed: 'd8919d0cc92c9dd3eec1b6c7674cf4f83e8e6ea71cedb8c138d184c6a8190d46', name: tokenizer asset config.json; observed: '7160e1553ad2ca51d8c1cb066be533db31826e12d173824c1bb0cb1a4f187d20', name: tokenizer asset tokenizer_config.json; observed: 'a025160ef0431f1a392f6f050c1310f4c5d9fb6f275932dbccba73c4d214bf10', name: tokenizer asset tokenizer.json; observed: 'ce64fce797c24f68df90b40a3f74f579b336a493db14bd583fd520ea0d8c9a98', name: tokenizer asset vocab.txt; observed: '07eced375cec144d27c900241f3e339478dec958f92fddbc551f295c992038a3', name: tokenizer class; observed: 'BertTokenizer', name: tokenizer cpu input_ids; observed: owner: jittor.Var; shape: 2, 19; dtype: torch.int64; device: cpu, name: tokenizer cpu token_type_ids; observed: owner: jittor.Var; shape: 2, 19; dtype: torch.int64; device: cpu, name: tokenizer cpu attention_mask; observed: owner: jittor.Var; shape: 2, 19; dtype: torch.int64; device: cpu, name: tokenizer device input_ids; observed: owner: jittor.Var; shape: 2, 19; dtype: torch.int64; device: cpu, name: tokenizer device token_type_ids; observed: owner: jittor.Var; shape: 2, 19; dtype: torch.int64; device: cpu, name: tokenizer device attention_mask; observed: owner: jittor.Var; shape: 2, 19; dtype: torch.int64; device: cpu, name: token consumer output; observed: owner: jittor.Var; shape: 2; dtype: torch.int64; device: cpu, name: pydub version; observed: '0.25.1', name: verified codec toolchain files; observed: 2, name: ffmpeg version; observed: 'ffmpeg version 8.1.1 Copyright (c) 2000-2026 the FFmpeg developers', name: ffprobe version; observed: 'ffprobe version 8.1.1 Copyright (c) 2007-2026 the FFmpeg developers', name: AMR original sampling rate; observed: 8000, name: AMR channel count; observed: 1, name: decoded audio shape; observed: [69759, 1], name: decoded audio dtype; observed: 'float32', name: complete decoded audio; observed: 'e7653648629b29345e5fa82642aaf10f8bc9b53ff186fe51cc2b0ec6dec92101', name: audio consumer input; observed: owner: jittor.Var; shape: 69759, 1; dtype: torch.float32; device: cpu, name: audio consumer output; observed: owner: jittor.Var; shape: 69759, 1; dtype: torch.float32; device: cpu, name: audio consumer loss; observed: owner: jittor.Var; shape: —; dtype: torch.float32; device: cpu, name: audio consumer input gradient; observed: owner: jittor.Var; shape: 69759, 1; dtype: torch.float32; device: cpu, name: format consumer parameter count; observed: 0, name: verified codec toolchain files; observed: 2; notes: —; optional_dependencies: transformers: 5.9.0; pydub: unknown; reported: workflow: with_format torch/numpy/pandas/arrow, set_format, tabular map, actual BERT tokenizer with_transform and complete AMR decode/resample/normalization with set_transform; tokenizer: checkpoint: bert-base-uncased; revision: 86b5e0934494bd15c9632b12f734a8a67f723594; amr: file: sample2.amr; url: https://samples.ffmpeg.org/A-codecs/amr/sample2.amr; sha256: 04988cb21a65d42857747e3d3c770da57d3319e9da34e3e2d57db015014ad4e9; md5: 6f3bfa873b64dc0f3988d00883b4f9d7; sampling_rate: 16000; original_sampling_rate: 8000; channels: 1; output_shape: 69759, 1; decoded_sha256: e7653648629b29345e5fa82642aaf10f8bc9b53ff186fe51cc2b0ec6dec92101; codec_versions: ffmpeg: ffmpeg version 8.1.1 Copyright (c) 2000-2026 the FFmpeg developers; ffprobe: ffprobe version 8.1.1 Copyright (c) 2007-2026 the FFmpeg developers; gradient_scope: all audio consumer input gradients; integer tokens and host codec not differentiated; atol: 1e-06; rtol: 1e-06 |
| upstream | version: 5.0.1; wheel_sha256: 9fbf73688f8c18f7529b4fe592abd04015f81d1e58001e4bac73ffb2b39d7cc4; payload_sha256: e39a9a423532ef288081c353ce8d06d996be03aaa1afb98686f8f7e726128dbb |
| setup_results |  |
| command | tools/run_guide_tasks.py --backend jittor --task 'docs/source/process.mdx#format' --device cpu --asset-root assets --optional-path format-overlay --optional-path candidate-overlay --evidence process-format-cpu-candidate.json |
| error | — |
| validation_source | schema_version: 2; commit: e91565d367b523f74c0d10b89907d5a7916095ae; files: support/format-profile.json: 3ad083d62e5a42f0f8269471749ba5095ff34ee594fc01e9961e2262417ea926; tools/_runtime.py: c107887084d2167edffd2d7256d880e0968402dcbdddcec4890e7917fdb9a7ef; tools/compare_guide_arrays.py: 735a1f556ee68cbabc4baf25b6d90d79241d58896b84111a237a458a6067d6c6; tools/guide_protocols.py: 77d19408ed8a3613cd8a21275d4a71817f3bd517aaf38f93791c4fa0e9e37ce8; tools/provenance.py: b4117b103394c7effdfbb46dcf1cf616da24f516ba907aae25436b8299c89aec; tools/run_guide_tasks.py: 6f7e733dff12db600e3a683af51fa33d7d10dd276ffa7df5c372b9c302140f48; tools/scenarios/__init__.py: 8a1e73162778c4e34812a22e634155482bf8da9f66da8b6d0d79023d0429a707; tools/scenarios/process.py: f8965b42b810f37f16721fcb2a3510082089a425b50c18e432e4e41d9c900fd0 |
| execution_environment | CUDA_VISIBLE_DEVICES: —; CUDA_LAUNCH_BLOCKING: —; JT_BACKEND: cpu; nvcc_path: — |
| arrays | path: process-format-cpu-candidate.npz; sha256: 061aa94ac690a7dfa6e566f221fcd23e12f29e9437ffd7f3a87f536e4647349d; entries: torch_single: shape: 3; dtype: int64; torch_batch: shape: 2, 3; dtype: int64; torch_set: shape: 3; dtype: int64; numpy_tokens: shape: 2, 3; dtype: int64; pandas_tokens: shape: 2, 3; dtype: int64; arrow_tokens: shape: 2, 3; dtype: int64; tokenizer_cpu_input_ids: shape: 2, 19; dtype: int64; tokenizer_cpu_token_type_ids: shape: 2, 19; dtype: int64; tokenizer_cpu_attention_mask: shape: 2, 19; dtype: int64; tokenizer_device_input_ids: shape: 2, 19; dtype: int64; tokenizer_device_token_type_ids: shape: 2, 19; dtype: int64; tokenizer_device_attention_mask: shape: 2, 19; dtype: int64; token_consumer: shape: 2; dtype: int64; audio_cpu_samples: shape: 69759, 1; dtype: float32; audio_device_samples: shape: 69759, 1; dtype: float32; audio_consumer_output: shape: 69759, 1; dtype: float32; audio_consumer_loss: shape: —; dtype: float32; audio_consumer_input_gradient: shape: 69759, 1; dtype: float32 |
| comparison | path: process-format-cpu-compare.json; sha256: 33016012200309681ae65e9de6d2a265b8adf6715a4e2c12566f1b98ea37f24b; scope: Complete selected torch/numpy/pandas/arrow formatting, actual pinned BERT tokenizer with_transform, complete AMR decode/resample/normalization via set_transform, explicit device inputs and consumers, and all floating audio consumer input gradients. Integer token IDs and the host codec have no differentiation claim; no trainable parameters.; atol: 1e-06; rtol: 1e-06 |

Original selected nodes:


<a id="execution-guide-docs-source-use-with-pytorch-mdx-cpu"></a>

### guide-docs-source-use-with-pytorch-mdx-cpu

| Field | Recorded value |
|---|---|
| backend | jittor |
| device | cpu |
| hardware | AMD EPYC 9554 64-Core Processor |
| exit_code | 0 |
| collected_nodes | 0 |
| call_results |  |
| versions |  |
| upstream_commit | 921c2a7c0c9494e86fd145e03f68d12fa4ef90a2 |
| framework_source_commit | 6af550ad8b49b3eb3cba6747bb12b1f72b2c1270 |
| fallback_before | 0 |
| fallback_after | 0 |
| placement_scope | Tensor ownership and explicit per-boundary placement asserted; host preprocessing stays on CPU and consumer tensors use the declared device |
| scope | — |
| selection | input: documented representative configuration |
| assertions | checks: name: explicit row; observed: owner: jittor.Var; shape: 2; dtype: torch.int64; device: cpu, name: explicit batch; observed: owner: jittor.Var; shape: 2, 2; dtype: torch.int64; device: cpu, name: fixed nd array; observed: owner: jittor.Var; shape: 2, 2; dtype: torch.int64; device: cpu, name: ragged 0 0; observed: owner: jittor.Var; shape: 2; dtype: torch.int64; device: cpu, name: ragged 0 1; observed: owner: jittor.Var; shape: 1; dtype: torch.int64; device: cpu, name: ragged 1 0; observed: owner: jittor.Var; shape: 3; dtype: torch.int64; device: cpu, name: ragged 1 1; observed: owner: jittor.Var; shape: 2; dtype: torch.int64; device: cpu, name: Array2D batch; observed: owner: jittor.Var; shape: 2, 2, 2; dtype: torch.int64; device: cpu, name: class label tensor; observed: owner: jittor.Var; shape: 3; dtype: torch.int64; device: cpu, name: decoded image tensor; observed: owner: jittor.Var; shape: 3, 12, 16; dtype: torch.uint8; device: cpu, name: dataloader batches; observed: 4, name: loader host input; observed: owner: jittor.Var; shape: 16; dtype: torch.float32; device: cpu, name: loader device input; observed: owner: jittor.Var; shape: 16; dtype: torch.float32; device: cpu, name: loader host labels; observed: owner: jittor.Var; shape: 16; dtype: torch.int64; device: cpu, name: loader device labels; observed: owner: jittor.Var; shape: 16; dtype: torch.float32; device: cpu, name: loader output; observed: owner: jittor.Var; shape: 16; dtype: torch.float32; device: cpu, name: loader loss; observed: owner: jittor.Var; shape: —; dtype: torch.float32; device: cpu, name: loader input gradient; observed: owner: jittor.Var; shape: 16; dtype: torch.float32; device: cpu, name: compat worker process count; observed: 1, name: compat formatted pipeline runs on the main thread; observed: True, name: workers host input; observed: owner: jittor.Var; shape: 10000; dtype: torch.int64; device: cpu, name: workers device input; observed: owner: jittor.Var; shape: 10000; dtype: torch.float32; device: cpu, name: workers output; observed: owner: jittor.Var; shape: 10000; dtype: torch.float32; device: cpu, name: workers loss; observed: owner: jittor.Var; shape: —; dtype: torch.float32; device: cpu, name: workers input gradient; observed: owner: jittor.Var; shape: 10000; dtype: torch.float32; device: cpu, name: stream host input; observed: owner: jittor.Var; shape: 128; dtype: torch.int64; device: cpu, name: stream device input; observed: owner: jittor.Var; shape: 128; dtype: torch.float32; device: cpu, name: stream output; observed: owner: jittor.Var; shape: 128; dtype: torch.float32; device: cpu, name: stream loss; observed: owner: jittor.Var; shape: —; dtype: torch.float32; device: cpu, name: stream input gradient; observed: owner: jittor.Var; shape: 128; dtype: torch.float32; device: cpu, name: split size 0; observed: 5, name: split size 1; observed: 5, name: stateful loader probe batch size; observed: 2, name: interop consumer parameter count; observed: 0; notes: Official PyTorch workers are processes. The current formatted compat pipeline creates Jittor Vars and disables background workers, fetching serially on the main thread. Full data parity does not establish process-worker equivalence., Rank 0/1 partition APIs are evaluated in one host process; this is not distributed CUDA training.; optional_dependencies: ; reported: workflow: Torch formats, all selected loader data, explicit consumers and fresh-process continuation; workers: parent_pid: 688339; parent_thread: 140471756441408; workers: id: —; pid: 688339; thread: 140471756441408; rows: 10000; batches: 313; requested_workers: 2; implementation: serial-main-thread; stateful_loader: kind: jittor.compat.torch; source: jittor/compat/torch/installers/data.py; source_sha256: f9af6806451db42b0925f6e060f928802cebb64d23f6941ecaa3d71f82679b47; functional: True; resume: parent_pid: 688339; children: backend: jittor; device: cpu; hardware: AMD EPYC 9554 64-Core Processor; python: 3.11.18; device_acceptance: True; framework_payload_sha256: 81756a8002dcd79b409053fba5024ece949e575d53d31cd41f2a05f8282cd0ab; fallback_before: 0; tensor_owner: jittor.Var; framework_commit: 6af550ad8b49b3eb3cba6747bb12b1f72b2c1270; probe: device: cpu; tensor_owner: jittor.Var; sum: 3; fallback_after: 0; kind: fresh-process-dataloader-resume; outcome: passed; phase: checkpoint; pid: 688902; snapshot_sha256: c6b3f08683936d7f2eb067e088c4b23e5835015a438984678f4c59da34b438a4; stateful_loader: kind: jittor.compat.torch; source: jittor/compat/torch/installers/data.py; source_sha256: f9af6806451db42b0925f6e060f928802cebb64d23f6941ecaa3d71f82679b47; validation_source: commit: e91565d367b523f74c0d10b89907d5a7916095ae; files: support/pytorch-profile.json: b84bf1b397b14840313a591547328fd792d0d4905a2a4a061df3513c2f7aea22; tools/_runtime.py: c107887084d2167edffd2d7256d880e0968402dcbdddcec4890e7917fdb9a7ef; tools/compare_guide_arrays.py: 735a1f556ee68cbabc4baf25b6d90d79241d58896b84111a237a458a6067d6c6; tools/guide_protocols.py: 77d19408ed8a3613cd8a21275d4a71817f3bd517aaf38f93791c4fa0e9e37ce8; tools/provenance.py: b4117b103394c7effdfbb46dcf1cf616da24f516ba907aae25436b8299c89aec; tools/run_dataloader_resume.py: 70422d702905f4375615559a089801dc290222677eba34562c992bcff3c20ef1; tools/run_guide_tasks.py: 6f7e733dff12db600e3a683af51fa33d7d10dd276ffa7df5c372b9c302140f48; tools/scenarios/__init__.py: 8a1e73162778c4e34812a22e634155482bf8da9f66da8b6d0d79023d0429a707; tools/scenarios/pytorch.py: a2b2eb7711beb6d72fd68c6b2a4fe8083ebf74bac9a4ccee282434b590dd4788; arrays: path: checkpoint.npz; sha256: 3c5ea997e858accfb2f2b2d5ff73c4ffd83669724b53a5653c4bf614450e6f5b; checks: name: future host input; observed: owner: jittor.Var; shape: 40; dtype: torch.int64; device: cpu, name: future device input; observed: owner: jittor.Var; shape: 40; dtype: torch.float32; device: cpu, name: future output; observed: owner: jittor.Var; shape: 40; dtype: torch.float32; device: cpu, name: future loss; observed: owner: jittor.Var; shape: —; dtype: torch.float32; device: cpu, name: future input gradient; observed: owner: jittor.Var; shape: 40; dtype: torch.float32; device: cpu; consumed_rows: 24; remaining_rows: 40; execution_environment: CUDA_VISIBLE_DEVICES: —; CUDA_LAUNCH_BLOCKING: —; record_path: checkpoint.json; record_sha256: 6b8e54625a99efbd2fa44c11f61d97eb99b27ce8e77833d4d7efa238a4c20d7e, backend: jittor; device: cpu; hardware: AMD EPYC 9554 64-Core Processor; python: 3.11.18; device_acceptance: True; framework_payload_sha256: 81756a8002dcd79b409053fba5024ece949e575d53d31cd41f2a05f8282cd0ab; fallback_before: 0; tensor_owner: jittor.Var; framework_commit: 6af550ad8b49b3eb3cba6747bb12b1f72b2c1270; probe: device: cpu; tensor_owner: jittor.Var; sum: 3; fallback_after: 0; kind: fresh-process-dataloader-resume; outcome: passed; phase: resume; pid: 689123; snapshot_sha256: c6b3f08683936d7f2eb067e088c4b23e5835015a438984678f4c59da34b438a4; stateful_loader: kind: jittor.compat.torch; source: jittor/compat/torch/installers/data.py; source_sha256: f9af6806451db42b0925f6e060f928802cebb64d23f6941ecaa3d71f82679b47; validation_source: commit: e91565d367b523f74c0d10b89907d5a7916095ae; files: support/pytorch-profile.json: b84bf1b397b14840313a591547328fd792d0d4905a2a4a061df3513c2f7aea22; tools/_runtime.py: c107887084d2167edffd2d7256d880e0968402dcbdddcec4890e7917fdb9a7ef; tools/compare_guide_arrays.py: 735a1f556ee68cbabc4baf25b6d90d79241d58896b84111a237a458a6067d6c6; tools/guide_protocols.py: 77d19408ed8a3613cd8a21275d4a71817f3bd517aaf38f93791c4fa0e9e37ce8; tools/provenance.py: b4117b103394c7effdfbb46dcf1cf616da24f516ba907aae25436b8299c89aec; tools/run_dataloader_resume.py: 70422d702905f4375615559a089801dc290222677eba34562c992bcff3c20ef1; tools/run_guide_tasks.py: 6f7e733dff12db600e3a683af51fa33d7d10dd276ffa7df5c372b9c302140f48; tools/scenarios/__init__.py: 8a1e73162778c4e34812a22e634155482bf8da9f66da8b6d0d79023d0429a707; tools/scenarios/pytorch.py: a2b2eb7711beb6d72fd68c6b2a4fe8083ebf74bac9a4ccee282434b590dd4788; arrays: path: resume.npz; sha256: 3c5ea997e858accfb2f2b2d5ff73c4ffd83669724b53a5653c4bf614450e6f5b; checks: name: future host input; observed: owner: jittor.Var; shape: 40; dtype: torch.int64; device: cpu, name: future device input; observed: owner: jittor.Var; shape: 40; dtype: torch.float32; device: cpu, name: future output; observed: owner: jittor.Var; shape: 40; dtype: torch.float32; device: cpu, name: future loss; observed: owner: jittor.Var; shape: —; dtype: torch.float32; device: cpu, name: future input gradient; observed: owner: jittor.Var; shape: 40; dtype: torch.float32; device: cpu; consumed_rows: 24; remaining_rows: 40; execution_environment: CUDA_VISIBLE_DEVICES: —; CUDA_LAUNCH_BLOCKING: —; record_path: resume.json; record_sha256: 203d39998599c90b25a42be860bdba0cc9a5fa29a496cb537aab15ebd9849cb0; checkpoint_after_batches: 3; consumed_rows: 24; remaining_rows: 40; within_runtime_complete_future_exact: True |
| upstream | version: 5.0.1; wheel_sha256: 9fbf73688f8c18f7529b4fe592abd04015f81d1e58001e4bac73ffb2b39d7cc4; payload_sha256: e39a9a423532ef288081c353ce8d06d996be03aaa1afb98686f8f7e726128dbb |
| setup_results |  |
| command | tools/run_guide_tasks.py --backend jittor --task docs/source/use_with_pytorch.mdx --device cpu --evidence use-with-pytorch-cpu-candidate.json |
| error | — |
| validation_source | schema_version: 2; commit: e91565d367b523f74c0d10b89907d5a7916095ae; files: support/pytorch-profile.json: b84bf1b397b14840313a591547328fd792d0d4905a2a4a061df3513c2f7aea22; tools/_runtime.py: c107887084d2167edffd2d7256d880e0968402dcbdddcec4890e7917fdb9a7ef; tools/compare_guide_arrays.py: 735a1f556ee68cbabc4baf25b6d90d79241d58896b84111a237a458a6067d6c6; tools/guide_protocols.py: 77d19408ed8a3613cd8a21275d4a71817f3bd517aaf38f93791c4fa0e9e37ce8; tools/provenance.py: b4117b103394c7effdfbb46dcf1cf616da24f516ba907aae25436b8299c89aec; tools/run_dataloader_resume.py: 70422d702905f4375615559a089801dc290222677eba34562c992bcff3c20ef1; tools/run_guide_tasks.py: 6f7e733dff12db600e3a683af51fa33d7d10dd276ffa7df5c372b9c302140f48; tools/scenarios/__init__.py: 8a1e73162778c4e34812a22e634155482bf8da9f66da8b6d0d79023d0429a707; tools/scenarios/pytorch.py: a2b2eb7711beb6d72fd68c6b2a4fe8083ebf74bac9a4ccee282434b590dd4788 |
| execution_environment | CUDA_VISIBLE_DEVICES: —; CUDA_LAUNCH_BLOCKING: —; JT_BACKEND: cpu; nvcc_path: — |
| arrays | path: use-with-pytorch-cpu-candidate.npz; sha256: 2f0c83fba676763180a7c62c17ce7a346cac0bcca91bce6457d85db4537c6204; entries: format_row: shape: 2; dtype: int64; format_batch: shape: 2, 2; dtype: int64; fixed: shape: 2, 2, 2; dtype: int64; ragged_0_0: shape: 2; dtype: int64; ragged_0_1: shape: 1; dtype: int64; ragged_1_0: shape: 3; dtype: int64; ragged_1_1: shape: 2; dtype: int64; array2d: shape: 2, 2, 2; dtype: int64; class_labels: shape: 3; dtype: int64; images: shape: 2, 3, 12, 16; dtype: uint8; loader_host: shape: 16; dtype: float32; loader_input: shape: 16; dtype: float32; loader_labels: shape: 16; dtype: int64; loader_output: shape: 16; dtype: float32; loader_loss: shape: —; dtype: float32; loader_gradient: shape: 16; dtype: float32; workers_host: shape: 10000; dtype: int64; workers_input: shape: 10000; dtype: float32; workers_output: shape: 10000; dtype: float32; workers_loss: shape: —; dtype: float32; workers_gradient: shape: 10000; dtype: float32; stream_host: shape: 128; dtype: int64; stream_input: shape: 128; dtype: float32; stream_output: shape: 128; dtype: float32; stream_loss: shape: —; dtype: float32; stream_gradient: shape: 128; dtype: float32; split_rank_0: shape: 5; dtype: int64; split_rank_1: shape: 5; dtype: int64; resume_reference_future_host: shape: 40; dtype: int64; resume_restarted_future_host: shape: 40; dtype: int64; resume_reference_future_input: shape: 40; dtype: float32; resume_restarted_future_input: shape: 40; dtype: float32; resume_reference_future_output: shape: 40; dtype: float32; resume_restarted_future_output: shape: 40; dtype: float32; resume_reference_future_loss: shape: —; dtype: float32; resume_restarted_future_loss: shape: —; dtype: float32; resume_reference_future_gradient: shape: 40; dtype: float32; resume_restarted_future_gradient: shape: 40; dtype: float32 |
| comparison | path: use-with-pytorch-cpu-compare.json; sha256: 439e20dd44d66f15e63fef78765efe0214605df0f312f54e570816e98c2a8783; scope: Complete selected torch formats, all 16 paired loader rows, 10000 disk-worker rows, 128 iterable rows, host rank partition values, explicit device consumers and all input gradients. Fresh-process StatefulDataLoader continuation after 24/64 rows with num_workers=0. Compat formatted worker fetching runs serially on the main thread and does not establish official process-worker equivalence; no distributed training, performance, Hub upload or remote-stream claim.; atol: 1e-06; rtol: 1e-06 |

Original selected nodes:


<a id="execution-guide-docs-source-nlp-process-mdx-cpu"></a>

### guide-docs-source-nlp-process-mdx-cpu

| Field | Recorded value |
|---|---|
| backend | jittor |
| device | cpu |
| hardware | Intel(R) Xeon(R) Gold 6348 CPU @ 2.60GHz |
| exit_code | 0 |
| collected_nodes | 0 |
| call_results |  |
| versions |  |
| upstream_commit | 921c2a7c0c9494e86fd145e03f68d12fa4ef90a2 |
| framework_source_commit | e9f936937565ecf5608eabaa86b82f91385fcd60 |
| fallback_before | 0 |
| fallback_after | — |
| placement_scope | Jittor Var ownership and declared device asserted for every tensor value; remaining steps are host data operations |
| scope | — |
| selection | input: documented representative configuration |
| assertions | checks: name: tokenizer; observed: 'BertTokenizer', name: imdb rows; observed: 2, name: tokenized columns; observed: ['text', 'label', 'input_ids', 'token_type_ids', 'attention_mask'], name: input_ids cls token; observed: 101, name: input_ids sep token; observed: 102, name: attention mask all ones; observed: {1}, name: token type ids zeros; observed: {0}, name: token lengths per row; observed: [391, 322], name: numpy input_ids shape; observed: (391,), name: numpy input_ids type; observed: 'numpy.ndarray', name: mnli rows; observed: 3, name: mnli original label names; observed: ['entailment', 'neutral', 'contradiction'], name: aligned label names; observed: ['contradiction', 'neutral', 'entailment'], name: aligned ids; observed: Column([1, 2, 2]); notes: transformers 未将 Jittor 前端识别为 PyTorch，使用其 tokenizer-only 路径；guide 仅需 AutoTokenizer / transformers does not detect the Jittor frontend as PyTorch and uses its tokenizer-only path; the guide only requires AutoTokenizer; optional_dependencies: transformers: 5.9.0; reported: workflow: AutoTokenizer + batched Dataset.map, return_tensors='np', align_labels_with_mapping |
| upstream | version: 5.0.1; wheel_sha256: 9fbf73688f8c18f7529b4fe592abd04015f81d1e58001e4bac73ffb2b39d7cc4; payload_sha256: e39a9a423532ef288081c353ce8d06d996be03aaa1afb98686f8f7e726128dbb |
| setup_results |  |
| command | /home/cgq/jittor-lab/worktrees/hf-ecosystem-migration/datasets/tools/run_guide_tasks.py --task docs/source/nlp_process.mdx --device cpu --evidence /data6/cgq/jittor-lab/_state/hf-ecosystem-migration/20261108-r1/evidence/datasets-guides-release/guide-docs-source-nlp-process-mdx-cpu.json --record --optional-path /data6/cgq/jittor-lab/_state/hf-ecosystem-migration/20261108-r1/datasets-extras-overlay |
| error | — |

Original selected nodes:


<a id="execution-guide-docs-source-tabular-load-mdx-cpu"></a>

### guide-docs-source-tabular-load-mdx-cpu

| Field | Recorded value |
|---|---|
| backend | jittor |
| device | cpu |
| hardware | Intel(R) Xeon(R) Gold 6348 CPU @ 2.60GHz |
| exit_code | 0 |
| collected_nodes | 0 |
| call_results |  |
| versions |  |
| upstream_commit | 921c2a7c0c9494e86fd145e03f68d12fa4ef90a2 |
| framework_source_commit | e9f936937565ecf5608eabaa86b82f91385fcd60 |
| fallback_before | 0 |
| fallback_after | — |
| placement_scope | Jittor Var ownership and declared device asserted for every tensor value; remaining steps are host data operations |
| scope | — |
| selection | input: documented representative configuration |
| assertions | checks: name: single csv rows; observed: 2, name: multiple csv rows; observed: 3, name: csv columns; observed: ['id', 'name', 'score'], name: csv split sizes; observed: {'train': '2', 'test': '1'}, name: remote csv sizes; observed: {'train': '5', 'test': '5'}, name: zipped csv rows; observed: 2, name: from_pandas rows; observed: 3, name: from_pandas columns; observed: ['id', 'label'], name: from_pandas split sizes; observed: [2, 1], name: hdf5 rows; observed: 4, name: hdf5 columns; observed: ['col_0', 'col_1'], name: sql states rows; observed: 3, name: sql columns; observed: ['index', 'date', 'state', 'fips', 'cases', 'deaths'], name: sql filter rows; observed: 2, name: sql query rows; observed: 2, name: sql query filter rows; observed: 0; notes: huggingface.co remote CSV base URL routed through hf-mirror.com, HDF5 file written with h5py from the optional overlay, NYT covid CSV replaced with a three-row in-memory states table; PostgreSQL section is documentation-only and not exercised; optional_dependencies: h5py: 3.16.0; sqlalchemy: 2.1.6; reported: workflow: csv single/multiple/splits/remote/zip, from_pandas splits, hdf5 load, sqlite from_sql table+query+filter |
| upstream | version: 5.0.1; wheel_sha256: 9fbf73688f8c18f7529b4fe592abd04015f81d1e58001e4bac73ffb2b39d7cc4; payload_sha256: e39a9a423532ef288081c353ce8d06d996be03aaa1afb98686f8f7e726128dbb |
| setup_results |  |
| command | /home/cgq/jittor-lab/worktrees/hf-ecosystem-migration/datasets/tools/run_guide_tasks.py --task docs/source/tabular_load.mdx --device cpu --evidence /data6/cgq/jittor-lab/_state/hf-ecosystem-migration/20261108-r1/evidence/datasets-guides-release/guide-docs-source-tabular-load-mdx-cpu.json --record --optional-path /data6/cgq/jittor-lab/_state/hf-ecosystem-migration/20261108-r1/datasets-extras-overlay |
| error | — |

Original selected nodes:


<a id="execution-guide-docs-source-cache-mdx-cpu"></a>

### guide-docs-source-cache-mdx-cpu

| Field | Recorded value |
|---|---|
| backend | jittor |
| device | cpu |
| hardware | Intel(R) Xeon(R) Gold 6348 CPU @ 2.60GHz |
| exit_code | 0 |
| collected_nodes | 0 |
| call_results |  |
| versions |  |
| upstream_commit | 921c2a7c0c9494e86fd145e03f68d12fa4ef90a2 |
| framework_source_commit | e9f936937565ecf5608eabaa86b82f91385fcd60 |
| fallback_before | 0 |
| fallback_after | — |
| placement_scope | Jittor Var ownership and declared device asserted for every tensor value; remaining steps are host data operations |
| scope | — |
| selection | input: documented representative configuration |
| assertions | checks: name: cached rows; observed: 3, name: cache_dir arrow files; observed: ['csv-train.arrow'], name: HF_DATASETS_CACHE env; observed: '/home/cgq/jittor-lab/_state/hf-ecosystem-migration/20261108-r1/tmp/guide-task-ly0tn9va/cache/from_hf_datasets_cache', name: HF_HOME datasets cache; observed: '/home/cgq/jittor-lab/_state/hf-ecosystem-migration/20261108-r1/tmp/guide-task-ly0tn9va/cache/hf_home/datasets', name: force_redownload rows; observed: 3, name: download mode builder; observed: 'csv', name: mapped rows; observed: 3, name: cleanup returns int; observed: True, name: removed cache files; observed: 0, name: cached map identical; observed: Column([2, 3, 4]), name: load_from_cache_file=False rows; observed: Column([2, 3, 4]), name: map invocations; observed: 9, name: caching enabled initially; observed: True, name: disable_caching; observed: False, name: uncached map rows; observed: Column([2, 4, 6]), name: enable_caching; observed: True, name: in-memory threshold; observed: 104857600, name: in-memory rows; observed: 3; notes: HF_HUB_CACHE relocation belongs to huggingface_hub and is not re-tested here, HF_DATASETS_IN_MEMORY_MAX_SIZE mirrors config.IN_MEMORY_MAX_SIZE, which takes precedence; only the config value is asserted; optional_dependencies: ; reported: workflow: cache_dir, HF_DATASETS_CACHE/HF_HOME, force_redownload, cleanup_cache_files, load_from_cache_file=False, disable_caching, IN_MEMORY_MAX_SIZE |
| upstream | version: 5.0.1; wheel_sha256: 9fbf73688f8c18f7529b4fe592abd04015f81d1e58001e4bac73ffb2b39d7cc4; payload_sha256: e39a9a423532ef288081c353ce8d06d996be03aaa1afb98686f8f7e726128dbb |
| setup_results |  |
| command | /home/cgq/jittor-lab/worktrees/hf-ecosystem-migration/datasets/tools/run_guide_tasks.py --task docs/source/cache.mdx --device cpu --evidence /data6/cgq/jittor-lab/_state/hf-ecosystem-migration/20261108-r1/evidence/datasets-guides-release/guide-docs-source-cache-mdx-cpu.json --record --optional-path /data6/cgq/jittor-lab/_state/hf-ecosystem-migration/20261108-r1/datasets-extras-overlay |
| error | — |

Original selected nodes:


<a id="execution-guide-docs-source-loading-mdx-offline-cpu"></a>

### guide-docs-source-loading-mdx-offline-cpu

| Field | Recorded value |
|---|---|
| backend | jittor |
| device | cpu |
| hardware | Intel(R) Xeon(R) Gold 6348 CPU @ 2.60GHz |
| exit_code | 0 |
| collected_nodes | 0 |
| call_results |  |
| versions |  |
| upstream_commit | 921c2a7c0c9494e86fd145e03f68d12fa4ef90a2 |
| framework_source_commit | e9f936937565ecf5608eabaa86b82f91385fcd60 |
| fallback_before | 0 |
| fallback_after | — |
| placement_scope | Jittor Var ownership and declared device asserted for every tensor value; remaining steps are host data operations |
| scope | — |
| selection | input: documented representative configuration |
| assertions | checks: name: warm cache rows; observed: 5, name: offline reload; observed: 'offline rows 5'; notes: —; optional_dependencies: ; reported: workflow: load from cache with HF_HUB_OFFLINE=1 |
| upstream | version: 5.0.1; wheel_sha256: 9fbf73688f8c18f7529b4fe592abd04015f81d1e58001e4bac73ffb2b39d7cc4; payload_sha256: e39a9a423532ef288081c353ce8d06d996be03aaa1afb98686f8f7e726128dbb |
| setup_results |  |
| command | /home/cgq/jittor-lab/worktrees/hf-ecosystem-migration/datasets/tools/run_guide_tasks.py --task 'docs/source/loading.mdx#offline' --device cpu --evidence /data6/cgq/jittor-lab/_state/hf-ecosystem-migration/20261108-r1/evidence/datasets-guides-release/guide-docs-source-loading-mdx-offline-cpu.json --record --optional-path /data6/cgq/jittor-lab/_state/hf-ecosystem-migration/20261108-r1/datasets-extras-overlay |
| error | — |

Original selected nodes:


<a id="execution-guide-docs-source-loading-mdx-slice-splits-cpu"></a>

### guide-docs-source-loading-mdx-slice-splits-cpu

| Field | Recorded value |
|---|---|
| backend | jittor |
| device | cpu |
| hardware | Intel(R) Xeon(R) Gold 6348 CPU @ 2.60GHz |
| exit_code | 0 |
| collected_nodes | 0 |
| call_results |  |
| versions |  |
| upstream_commit | 921c2a7c0c9494e86fd145e03f68d12fa4ef90a2 |
| framework_source_commit | e9f936937565ecf5608eabaa86b82f91385fcd60 |
| fallback_before | 0 |
| fallback_after | — |
| placement_scope | Jittor Var ownership and declared device asserted for every tensor value; remaining steps are host data operations |
| scope | — |
| selection | input: documented representative configuration |
| assertions | checks: name: train rows; observed: 3668, name: train+validation rows; observed: 4076, name: train[10:20] rows; observed: 10, name: ReadInstruction rows; observed: 10, name: train[:10%] rows; observed: 367, name: ReadInstruction percent rows; observed: 367, name: train[:10%]+train[-80%] rows; observed: 3301, name: pct1_dropremainder rows; observed: 72, name: cross-validation folds; observed: 2, name: fold sizes; observed: [367, 367]; notes: —; optional_dependencies: ; reported: workflow: string and ReadInstruction slices, percentages, pct1_dropremainder, cross-validation |
| upstream | version: 5.0.1; wheel_sha256: 9fbf73688f8c18f7529b4fe592abd04015f81d1e58001e4bac73ffb2b39d7cc4; payload_sha256: e39a9a423532ef288081c353ce8d06d996be03aaa1afb98686f8f7e726128dbb |
| setup_results |  |
| command | /home/cgq/jittor-lab/worktrees/hf-ecosystem-migration/datasets/tools/run_guide_tasks.py --task 'docs/source/loading.mdx#slice-splits' --device cpu --evidence /data6/cgq/jittor-lab/_state/hf-ecosystem-migration/20261108-r1/evidence/datasets-guides-release/guide-docs-source-loading-mdx-slice-splits-cpu.json --record --optional-path /data6/cgq/jittor-lab/_state/hf-ecosystem-migration/20261108-r1/datasets-extras-overlay |
| error | — |

Original selected nodes:


<a id="execution-guide-docs-source-loading-mdx-multiprocessing-cpu"></a>

### guide-docs-source-loading-mdx-multiprocessing-cpu

| Field | Recorded value |
|---|---|
| backend | jittor |
| device | cpu |
| hardware | Intel(R) Xeon(R) Gold 6348 CPU @ 2.60GHz |
| exit_code | 0 |
| collected_nodes | 0 |
| call_results |  |
| versions |  |
| upstream_commit | 921c2a7c0c9494e86fd145e03f68d12fa4ef90a2 |
| framework_source_commit | e9f936937565ecf5608eabaa86b82f91385fcd60 |
| fallback_before | 0 |
| fallback_after | — |
| placement_scope | Jittor Var ownership and declared device asserted for every tensor value; remaining steps are host data operations |
| scope | — |
| selection | input: documented representative configuration |
| assertions | checks: name: num_proc rows; observed: 20, name: num_proc values; observed: [0, 1, 2, 3, 4, 10, 11, 12, '... (20 items)'], name: hub num_proc splits; observed: {'train': '3668', 'validation': '408', 'test': '1725'}; notes: —; optional_dependencies: ; reported: workflow: load_dataset(num_proc=2) for local shards and a Hub dataset |
| upstream | version: 5.0.1; wheel_sha256: 9fbf73688f8c18f7529b4fe592abd04015f81d1e58001e4bac73ffb2b39d7cc4; payload_sha256: e39a9a423532ef288081c353ce8d06d996be03aaa1afb98686f8f7e726128dbb |
| setup_results |  |
| command | /home/cgq/jittor-lab/worktrees/hf-ecosystem-migration/datasets/tools/run_guide_tasks.py --task 'docs/source/loading.mdx#multiprocessing' --device cpu --evidence /data6/cgq/jittor-lab/_state/hf-ecosystem-migration/20261108-r1/evidence/datasets-guides-release/guide-docs-source-loading-mdx-multiprocessing-cpu.json --record --optional-path /data6/cgq/jittor-lab/_state/hf-ecosystem-migration/20261108-r1/datasets-extras-overlay |
| error | — |

Original selected nodes:


<a id="execution-guide-docs-source-stream-mdx-convert-from-a-dataset-cpu"></a>

### guide-docs-source-stream-mdx-convert-from-a-dataset-cpu

| Field | Recorded value |
|---|---|
| backend | jittor |
| device | cpu |
| hardware | AMD EPYC 9554 64-Core Processor |
| exit_code | 0 |
| collected_nodes | 0 |
| call_results |  |
| versions |  |
| upstream_commit | 921c2a7c0c9494e86fd145e03f68d12fa4ef90a2 |
| framework_source_commit | 6af550ad8b49b3eb3cba6747bb12b1f72b2c1270 |
| fallback_before | 0 |
| fallback_after | 0 |
| placement_scope | Tensor ownership and explicit per-boundary placement asserted; host preprocessing stays on CPU and consumer tensors use the declared device |
| scope | — |
| selection | input: documented representative configuration |
| assertions | checks: name: converted rows; observed: [0, 1, 2], name: num_shards; observed: 4, name: shuffled take rows; observed: 4, name: shuffled rows are distinct; observed: 4, name: shuffled values stay in range; observed: True, name: dataloader batch count; observed: 4, name: dataloader first batch; observed: owner: jittor.Var; shape: 2; dtype: torch.int64; device: cpu, name: dataloader complete sorted rows; observed: [0, 1, 2, 3, 4, 5, 6, 7], name: stream convert host input; observed: owner: jittor.Var; shape: 8; dtype: torch.int64; device: cpu, name: stream convert consumer input; observed: owner: jittor.Var; shape: 8; dtype: torch.float32; device: cpu, name: stream convert consumer output; observed: owner: jittor.Var; shape: 8; dtype: torch.float32; device: cpu, name: stream convert consumer loss; observed: owner: jittor.Var; shape: —; dtype: torch.float32; device: cpu, name: stream convert consumer input gradient; observed: owner: jittor.Var; shape: 8; dtype: torch.float32; device: cpu, name: stream convert consumer parameter count; observed: 0, name: streaming hub row fields; observed: ['date', 'id', 'package_name', 'review', 'star', 'version_id']; notes: guide streams ethz/food101; a small public Hub repository is used instead, real 64-shard ethz/food101 process-worker streaming is validated separately under docs/stream-validation.md; optional_dependencies: ; reported: workflow: Dataset.to_iterable_dataset, shard+shuffle, DataLoader, explicit device consumer/gradient, load_dataset(streaming=True); atol: 1e-06; rtol: 1e-06 |
| upstream | version: 5.0.1; wheel_sha256: 9fbf73688f8c18f7529b4fe592abd04015f81d1e58001e4bac73ffb2b39d7cc4; payload_sha256: e39a9a423532ef288081c353ce8d06d996be03aaa1afb98686f8f7e726128dbb |
| setup_results |  |
| command | tools/run_guide_tasks.py --backend jittor --task 'docs/source/stream.mdx#convert-from-a-dataset' --device cpu --evidence stream-convert-cpu-candidate.json |
| error | — |
| validation_source | schema_version: 2; commit: e91565d367b523f74c0d10b89907d5a7916095ae; files: tools/_runtime.py: c107887084d2167edffd2d7256d880e0968402dcbdddcec4890e7917fdb9a7ef; tools/compare_guide_arrays.py: 735a1f556ee68cbabc4baf25b6d90d79241d58896b84111a237a458a6067d6c6; tools/guide_protocols.py: 77d19408ed8a3613cd8a21275d4a71817f3bd517aaf38f93791c4fa0e9e37ce8; tools/provenance.py: b4117b103394c7effdfbb46dcf1cf616da24f516ba907aae25436b8299c89aec; tools/run_guide_tasks.py: 6f7e733dff12db600e3a683af51fa33d7d10dd276ffa7df5c372b9c302140f48; tools/scenarios/__init__.py: 8a1e73162778c4e34812a22e634155482bf8da9f66da8b6d0d79023d0429a707; tools/scenarios/stream.py: ebb2cec762b14d789201731cf4130ba479e33fa87299ace22d3175f76409e247 |
| execution_environment | CUDA_VISIBLE_DEVICES: —; CUDA_LAUNCH_BLOCKING: —; JT_BACKEND: cpu; nvcc_path: — |
| arrays | path: stream-convert-cpu-candidate.npz; sha256: f8e59b1d465d5c2ff479c3270e608f5efdd8b26b9d18506b058a22863411b7d4; entries: converted_rows: shape: 3; dtype: int64; loader_host: shape: 8; dtype: int64; consumer_input: shape: 8; dtype: float32; consumer_output: shape: 8; dtype: float32; consumer_loss: shape: —; dtype: float32; consumer_input_gradient: shape: 8; dtype: float32 |
| comparison | path: stream-convert-cpu-compare.json; sha256: faef0b858312078155040422cf7d177aacfd20c419361edbe9b2a7bb3d4c0abe; scope: to_iterable_dataset conversion, 4-shard shuffle, DataLoader host batching, explicit device consumer output/loss and input gradient, and small public Hub streaming; 64-shard Food101 process-worker streaming is validated separately under docs/stream-validation.md.; atol: 1e-06; rtol: 1e-06 |

Original selected nodes:


<a id="execution-guide-docs-source-stream-mdx-shuffle-cpu"></a>

### guide-docs-source-stream-mdx-shuffle-cpu

| Field | Recorded value |
|---|---|
| backend | jittor |
| device | cpu |
| hardware | Intel(R) Xeon(R) Gold 6348 CPU @ 2.60GHz |
| exit_code | 0 |
| collected_nodes | 0 |
| call_results |  |
| versions |  |
| upstream_commit | 921c2a7c0c9494e86fd145e03f68d12fa4ef90a2 |
| framework_source_commit | e9f936937565ecf5608eabaa86b82f91385fcd60 |
| fallback_before | 0 |
| fallback_after | — |
| placement_scope | Jittor Var ownership and declared device asserted for every tensor value; remaining steps are host data operations |
| scope | — |
| selection | input: documented representative configuration |
| assertions | checks: name: shuffle take rows; observed: 6, name: shuffle keeps values in range; observed: True, name: shuffle has distinct rows; observed: 6, name: set_epoch take rows; observed: 6, name: take rows; observed: 2, name: skip then take rows; observed: 3, name: sharded num_shards; observed: 2; notes: guide shuffles fineweb/c4 streams; a local iterable dataset exercises the same methods; optional_dependencies: ; reported: workflow: IterableDataset.shuffle/set_epoch/take/skip/shard |
| upstream | version: 5.0.1; wheel_sha256: 9fbf73688f8c18f7529b4fe592abd04015f81d1e58001e4bac73ffb2b39d7cc4; payload_sha256: e39a9a423532ef288081c353ce8d06d996be03aaa1afb98686f8f7e726128dbb |
| setup_results |  |
| command | /home/cgq/jittor-lab/worktrees/hf-ecosystem-migration/datasets/tools/run_guide_tasks.py --task 'docs/source/stream.mdx#shuffle' --device cpu --evidence /data6/cgq/jittor-lab/_state/hf-ecosystem-migration/20261108-r1/evidence/datasets-guides-release/guide-docs-source-stream-mdx-shuffle-cpu.json --record --optional-path /data6/cgq/jittor-lab/_state/hf-ecosystem-migration/20261108-r1/datasets-extras-overlay |
| error | — |

Original selected nodes:


<a id="execution-guide-docs-source-stream-mdx-concatenate-cpu"></a>

### guide-docs-source-stream-mdx-concatenate-cpu

| Field | Recorded value |
|---|---|
| backend | jittor |
| device | cpu |
| hardware | Intel(R) Xeon(R) Gold 6348 CPU @ 2.60GHz |
| exit_code | 0 |
| collected_nodes | 0 |
| call_results |  |
| versions |  |
| upstream_commit | 921c2a7c0c9494e86fd145e03f68d12fa4ef90a2 |
| framework_source_commit | e9f936937565ecf5608eabaa86b82f91385fcd60 |
| fallback_before | 0 |
| fallback_after | — |
| placement_scope | Jittor Var ownership and declared device asserted for every tensor value; remaining steps are host data operations |
| scope | — |
| selection | input: documented representative configuration |
| assertions | checks: name: concatenate order; observed: [0, 1, 2, 3, 4, 5], name: interleave rows; observed: 4, name: interleave values; observed: True, name: all_exhausted values; observed: [0, 1, 2, 3, 4, 5], name: horizontal shards; observed: 1, name: horizontal fields; observed: ['a', 'ids']; notes: guide concatenates stories + wikipedia streams; small iterable datasets are used; optional_dependencies: ; reported: workflow: concatenate_datasets axis 0/1 and interleave_datasets on IterableDataset |
| upstream | version: 5.0.1; wheel_sha256: 9fbf73688f8c18f7529b4fe592abd04015f81d1e58001e4bac73ffb2b39d7cc4; payload_sha256: e39a9a423532ef288081c353ce8d06d996be03aaa1afb98686f8f7e726128dbb |
| setup_results |  |
| command | /home/cgq/jittor-lab/worktrees/hf-ecosystem-migration/datasets/tools/run_guide_tasks.py --task 'docs/source/stream.mdx#concatenate' --device cpu --evidence /data6/cgq/jittor-lab/_state/hf-ecosystem-migration/20261108-r1/evidence/datasets-guides-release/guide-docs-source-stream-mdx-concatenate-cpu.json --record --optional-path /data6/cgq/jittor-lab/_state/hf-ecosystem-migration/20261108-r1/datasets-extras-overlay |
| error | — |

Original selected nodes:


<a id="execution-guide-docs-source-stream-mdx-map-cpu"></a>

### guide-docs-source-stream-mdx-map-cpu

| Field | Recorded value |
|---|---|
| backend | jittor |
| device | cpu |
| hardware | Intel(R) Xeon(R) Gold 6348 CPU @ 2.60GHz |
| exit_code | 0 |
| collected_nodes | 0 |
| call_results |  |
| versions |  |
| upstream_commit | 921c2a7c0c9494e86fd145e03f68d12fa4ef90a2 |
| framework_source_commit | e9f936937565ecf5608eabaa86b82f91385fcd60 |
| fallback_before | 0 |
| fallback_after | — |
| placement_scope | Jittor Var ownership and declared device asserted for every tensor value; remaining steps are host data operations |
| scope | — |
| selection | input: documented representative configuration |
| assertions | checks: name: mapped text; observed: ['My text: a', 'My text: b', 'My text: c'], name: removed fields; observed: ['text'], name: batched chunks; observed: ['a', 'b', 'c'], name: filtered rows; observed: [1, 3], name: batch count; observed: 2, name: batch size; observed: 2, name: drop_last_batch count; observed: 1; notes: guide maps fineweb/c4 streams; a local iterable dataset is used; optional_dependencies: ; reported: workflow: IterableDataset.map/filter/batch with batched and indexing options |
| upstream | version: 5.0.1; wheel_sha256: 9fbf73688f8c18f7529b4fe592abd04015f81d1e58001e4bac73ffb2b39d7cc4; payload_sha256: e39a9a423532ef288081c353ce8d06d996be03aaa1afb98686f8f7e726128dbb |
| setup_results |  |
| command | /home/cgq/jittor-lab/worktrees/hf-ecosystem-migration/datasets/tools/run_guide_tasks.py --task 'docs/source/stream.mdx#map' --device cpu --evidence /data6/cgq/jittor-lab/_state/hf-ecosystem-migration/20261108-r1/evidence/datasets-guides-release/guide-docs-source-stream-mdx-map-cpu.json --record --optional-path /data6/cgq/jittor-lab/_state/hf-ecosystem-migration/20261108-r1/datasets-extras-overlay |
| error | — |

Original selected nodes:


<a id="execution-guide-docs-source-stream-mdx-stream-in-a-training-loop-cpu"></a>

### guide-docs-source-stream-mdx-stream-in-a-training-loop-cpu

| Field | Recorded value |
|---|---|
| backend | jittor |
| device | cpu |
| hardware | AMD EPYC 9554 64-Core Processor |
| exit_code | 0 |
| collected_nodes | 0 |
| call_results |  |
| versions |  |
| upstream_commit | 921c2a7c0c9494e86fd145e03f68d12fa4ef90a2 |
| framework_source_commit | 6af550ad8b49b3eb3cba6747bb12b1f72b2c1270 |
| fallback_before | 0 |
| fallback_after | 0 |
| placement_scope | Tensor ownership and explicit per-boundary placement asserted; host preprocessing stays on CPU and consumer tensors use the declared device |
| scope | — |
| selection | input: documented representative configuration |
| assertions | checks: name: checkpoint prefix; observed: [0, 1, 2], name: resume suffix; observed: [3, 4, 5], name: training batch count; observed: 4, name: training first batch; observed: owner: jittor.Var; shape: 2; dtype: torch.int64; device: cpu, name: training host input; observed: owner: jittor.Var; shape: 8; dtype: torch.int64; device: cpu, name: training consumer input; observed: owner: jittor.Var; shape: 8; dtype: torch.float32; device: cpu, name: training consumer output; observed: owner: jittor.Var; shape: 8; dtype: torch.float32; device: cpu, name: training consumer loss; observed: owner: jittor.Var; shape: —; dtype: torch.float32; device: cpu, name: training consumer input gradient; observed: owner: jittor.Var; shape: 8; dtype: torch.float32; device: cpu, name: epoch 0 rows; observed: 3, name: epoch 1 rows; observed: 3, name: stateful dataloader prefix; observed: [0, 1, 2, 3], name: stateful dataloader resume suffix; observed: [4, 5, 6, 7], name: stream training consumer parameter count; observed: 0; notes: the guide's distilbert masked-LM training step is not exercised: transformers/model weights are outside this data-workflow fixture, StatefulDataLoader continuation is exercised with num_workers=0 rather than num_workers=4; optional_dependencies: ; reported: workflow: IterableDataset state_dict checkpoint/resume, shuffle+set_epoch, torch DataLoader device consumer/gradient, StatefulDataLoader resume; stateful_dataloader: functional: True; state_keys: batches_yielded, dataset_state, has_dataset_state, in_epoch, items_yielded, kind, version; atol: 1e-06; rtol: 1e-06 |
| upstream | version: 5.0.1; wheel_sha256: 9fbf73688f8c18f7529b4fe592abd04015f81d1e58001e4bac73ffb2b39d7cc4; payload_sha256: e39a9a423532ef288081c353ce8d06d996be03aaa1afb98686f8f7e726128dbb |
| setup_results |  |
| command | tools/run_guide_tasks.py --backend jittor --task 'docs/source/stream.mdx#stream-in-a-training-loop' --device cpu --evidence stream-train-cpu-candidate.json |
| error | — |
| validation_source | schema_version: 2; commit: e91565d367b523f74c0d10b89907d5a7916095ae; files: tools/_runtime.py: c107887084d2167edffd2d7256d880e0968402dcbdddcec4890e7917fdb9a7ef; tools/compare_guide_arrays.py: 735a1f556ee68cbabc4baf25b6d90d79241d58896b84111a237a458a6067d6c6; tools/guide_protocols.py: 77d19408ed8a3613cd8a21275d4a71817f3bd517aaf38f93791c4fa0e9e37ce8; tools/provenance.py: b4117b103394c7effdfbb46dcf1cf616da24f516ba907aae25436b8299c89aec; tools/run_guide_tasks.py: 6f7e733dff12db600e3a683af51fa33d7d10dd276ffa7df5c372b9c302140f48; tools/scenarios/__init__.py: 8a1e73162778c4e34812a22e634155482bf8da9f66da8b6d0d79023d0429a707; tools/scenarios/stream.py: ebb2cec762b14d789201731cf4130ba479e33fa87299ace22d3175f76409e247 |
| execution_environment | CUDA_VISIBLE_DEVICES: —; CUDA_LAUNCH_BLOCKING: —; JT_BACKEND: cpu; nvcc_path: — |
| arrays | path: stream-train-cpu-candidate.npz; sha256: 4a572a61e2050866a172ff0bf65bd1391b7714a0269be715924571807a42e49b; entries: checkpoint_prefix: shape: 3; dtype: int64; resume_suffix: shape: 3; dtype: int64; loop_host: shape: 8; dtype: int64; consumer_input: shape: 8; dtype: float32; consumer_output: shape: 8; dtype: float32; consumer_loss: shape: —; dtype: float32; consumer_input_gradient: shape: 8; dtype: float32; stateful_prefix: shape: 4; dtype: int64; stateful_suffix: shape: 4; dtype: int64 |
| comparison | path: stream-train-cpu-compare.json; sha256: 98d805d49a92659fab6c23c2c2f97de9bcb64c8f4b5453db2adebe6cbfd7d09d; scope: IterableDataset state_dict checkpoint/resume, shuffle+set_epoch, torch DataLoader host batching, explicit device consumer output/loss and input gradient, and StatefulDataLoader num_workers=0 resume; distilbert masked-LM training and num_workers=4 streaming are not exercised.; atol: 1e-06; rtol: 1e-06 |

Original selected nodes:


<a id="execution-guide-docs-source-stream-mdx-save-cpu"></a>

### guide-docs-source-stream-mdx-save-cpu

| Field | Recorded value |
|---|---|
| backend | jittor |
| device | cpu |
| hardware | Intel(R) Xeon(R) Gold 6348 CPU @ 2.60GHz |
| exit_code | 0 |
| collected_nodes | 0 |
| call_results |  |
| versions |  |
| upstream_commit | 921c2a7c0c9494e86fd145e03f68d12fa4ef90a2 |
| framework_source_commit | e9f936937565ecf5608eabaa86b82f91385fcd60 |
| fallback_before | 0 |
| fallback_after | — |
| placement_scope | Jittor Var ownership and declared device asserted for every tensor value; remaining steps are host data operations |
| scope | — |
| selection | input: documented representative configuration |
| assertions | checks: name: csv round trip; observed: Column([0, 1, 2, 3, 4, ...]), name: json round trip; observed: Column([0, 1, 2, 3, 4, ...]), name: parquet round trip; observed: Column([0, 1, 2, 3, 4, ...]), name: to_dict batched; observed: [[0, 1, 2], [3, 4, 5]], name: to_pandas; observed: [0, 1, 2, 3, 4, 5], name: shard files; observed: 1; notes: to_dict() without batched=True returns a generator in the pinned datasets build because of its generator-function implementation; the documented batched=True iterator is verified instead, push_to_hub needs write credentials; local CSV/JSON/Parquet export and shard files are verified; optional_dependencies: ; reported: workflow: IterableDataset.to_csv/to_json/to_parquet/to_dict/to_pandas and per-shard export |
| upstream | version: 5.0.1; wheel_sha256: 9fbf73688f8c18f7529b4fe592abd04015f81d1e58001e4bac73ffb2b39d7cc4; payload_sha256: e39a9a423532ef288081c353ce8d06d996be03aaa1afb98686f8f7e726128dbb |
| setup_results |  |
| command | /home/cgq/jittor-lab/worktrees/hf-ecosystem-migration/datasets/tools/run_guide_tasks.py --task 'docs/source/stream.mdx#save' --device cpu --evidence /data6/cgq/jittor-lab/_state/hf-ecosystem-migration/20261108-r1/evidence/datasets-guides-release/guide-docs-source-stream-mdx-save-cpu.json --record --optional-path /data6/cgq/jittor-lab/_state/hf-ecosystem-migration/20261108-r1/datasets-extras-overlay |
| error | — |

Original selected nodes:


<a id="execution-guide-docs-source-filesystems-mdx-cpu"></a>

### guide-docs-source-filesystems-mdx-cpu

| Field | Recorded value |
|---|---|
| backend | jittor |
| device | cpu |
| hardware | Intel(R) Xeon(R) Gold 6348 CPU @ 2.60GHz |
| exit_code | 0 |
| collected_nodes | 0 |
| call_results |  |
| versions |  |
| upstream_commit | 921c2a7c0c9494e86fd145e03f68d12fa4ef90a2 |
| framework_source_commit | e9f936937565ecf5608eabaa86b82f91385fcd60 |
| fallback_before | 0 |
| fallback_after | — |
| placement_scope | Jittor Var ownership and declared device asserted for every tensor value; remaining steps are host data operations |
| scope | — |
| selection | input: documented representative configuration |
| assertions | checks: name: fsspec glob count; observed: 2, name: fsspec download count; observed: 2, name: loaded rows; observed: [0, 1, 2, 10, 11, 12], name: hf filesystem entries; observed: True, name: parsed shard count; observed: 2, name: parsed names; observed: False; notes: create_repo/upload_folder/create_bucket/sync_bucket need write credentials and an account namespace; only the read/import side of the guide is exercised, the guide's map(input_column=...) keyword is not accepted by the pinned datasets release (the parameter is input_columns); the documented batch parse is exercised with the accepted spelling; optional_dependencies: ; reported: workflow: fsspec filesystem glob/download, HfFileSystem read, IterableDataset batch parse |
| upstream | version: 5.0.1; wheel_sha256: 9fbf73688f8c18f7529b4fe592abd04015f81d1e58001e4bac73ffb2b39d7cc4; payload_sha256: e39a9a423532ef288081c353ce8d06d996be03aaa1afb98686f8f7e726128dbb |
| setup_results |  |
| command | /home/cgq/jittor-lab/worktrees/hf-ecosystem-migration/datasets/tools/run_guide_tasks.py --task docs/source/filesystems.mdx --device cpu --evidence /data6/cgq/jittor-lab/_state/hf-ecosystem-migration/20261108-r1/evidence/datasets-guides-release/guide-docs-source-filesystems-mdx-cpu.json --record --optional-path /data6/cgq/jittor-lab/_state/hf-ecosystem-migration/20261108-r1/datasets-extras-overlay |
| error | — |

Original selected nodes:


<a id="execution-guide-docs-source-use-with-numpy-mdx-cpu"></a>

### guide-docs-source-use-with-numpy-mdx-cpu

| Field | Recorded value |
|---|---|
| backend | jittor |
| device | cpu |
| hardware | Intel(R) Xeon(R) Gold 6348 CPU @ 2.60GHz |
| exit_code | 0 |
| collected_nodes | 0 |
| call_results |  |
| versions |  |
| upstream_commit | 921c2a7c0c9494e86fd145e03f68d12fa4ef90a2 |
| framework_source_commit | e9f936937565ecf5608eabaa86b82f91385fcd60 |
| fallback_before | 0 |
| fallback_after | — |
| placement_scope | Jittor Var ownership and declared device asserted for every tensor value; remaining steps are host data operations |
| scope | — |
| selection | input: documented representative configuration |
| assertions | checks: name: numpy row shape; observed: (2,), name: numpy row type; observed: 'numpy.ndarray', name: numpy batch shape; observed: (2, 2), name: numpy batch type; observed: 'numpy.ndarray', name: DatasetDict splits; observed: ['test', 'train'], name: DatasetDict numpy batch shape; observed: (2, 2), name: DatasetDict numpy batch type; observed: 'numpy.ndarray', name: fixed nd row shape; observed: (2, 2), name: fixed nd row type; observed: 'numpy.ndarray', name: varying dtype; observed: 'object', name: varying items; observed: [[1, 2], [3]], name: Array2D row shape; observed: (2, 2), name: Array2D row type; observed: 'numpy.ndarray', name: Array2D batch shape; observed: (2, 2, 2), name: Array2D batch type; observed: 'numpy.ndarray', name: ClassLabel values; observed: [0, 0, 1], name: string stays python; observed: np.str_('a'), name: decoded image shape; observed: (12, 16, 3), name: decoded image type; observed: 'numpy.ndarray', name: image dtype; observed: 'uint8', name: decoded image batch shape; observed: (2, 12, 16, 3), name: decoded image batch type; observed: 'numpy.ndarray', name: mnist rows; observed: 64, name: mnist image batch shape; observed: (32, 28, 28), name: mnist image batch type; observed: 'numpy.ndarray', name: mnist image dtype; observed: 'uint8', name: mnist label batch shape; observed: (32,), name: mnist label batch type; observed: 'numpy.ndarray'; notes: ylecun/mnist loaded as test[:64] instead of the full train split; optional_dependencies: ; reported: workflow: numpy format rows/batches, DatasetDict, n-d arrays, Array2D, ClassLabel, string passthrough, Image, iter(batch_size) |
| upstream | version: 5.0.1; wheel_sha256: 9fbf73688f8c18f7529b4fe592abd04015f81d1e58001e4bac73ffb2b39d7cc4; payload_sha256: e39a9a423532ef288081c353ce8d06d996be03aaa1afb98686f8f7e726128dbb |
| setup_results |  |
| command | /home/cgq/jittor-lab/worktrees/hf-ecosystem-migration/datasets/tools/run_guide_tasks.py --task docs/source/use_with_numpy.mdx --device cpu --evidence /data6/cgq/jittor-lab/_state/hf-ecosystem-migration/20261108-r1/evidence/datasets-guides-release/guide-docs-source-use-with-numpy-mdx-cpu.json --record --optional-path /data6/cgq/jittor-lab/_state/hf-ecosystem-migration/20261108-r1/datasets-extras-overlay |
| error | — |

Original selected nodes:


<a id="execution-guide-docs-source-use-with-pandas-mdx-cpu"></a>

### guide-docs-source-use-with-pandas-mdx-cpu

| Field | Recorded value |
|---|---|
| backend | jittor |
| device | cpu |
| hardware | Intel(R) Xeon(R) Gold 6348 CPU @ 2.60GHz |
| exit_code | 0 |
| collected_nodes | 0 |
| call_results |  |
| versions |  |
| upstream_commit | 921c2a7c0c9494e86fd145e03f68d12fa4ef90a2 |
| framework_source_commit | e9f936937565ecf5608eabaa86b82f91385fcd60 |
| fallback_before | 0 |
| fallback_after | — |
| placement_scope | Jittor Var ownership and declared device asserted for every tensor value; remaining steps are host data operations |
| scope | — |
| selection | input: documented representative configuration |
| assertions | checks: name: row is DataFrame; observed: True, name: row shape; observed: (1, 2), name: row value; observed: ['a', np.float64(0.0)], name: batch is DataFrame; observed: True, name: batch shape; observed: (2, 2), name: column is Series; observed: True, name: column values; observed: ['a', 'b', 'c', 'd'], name: map adds column; observed: ['col_0', 'col_1', 'col_2'], name: map col_2; observed: [1.0, 1.0], name: filter rows; observed: 1, name: filter value; observed: ['b', np.float64(0.0), np.float64(1.0)], name: iterable batch is DataFrame; observed: True, name: iterable batch shape; observed: (2, 2), name: from_pandas rows; observed: 2, name: to_pandas rows; observed: 2, name: to_pandas values; observed: {'text': "['foo', 'bar']", 'label': '[0, 1]'}; notes: —; optional_dependencies: ; reported: workflow: pandas format DataFrame/Series, batched map/filter, IterableDataset, from_pandas/to_pandas |
| upstream | version: 5.0.1; wheel_sha256: 9fbf73688f8c18f7529b4fe592abd04015f81d1e58001e4bac73ffb2b39d7cc4; payload_sha256: e39a9a423532ef288081c353ce8d06d996be03aaa1afb98686f8f7e726128dbb |
| setup_results |  |
| command | /home/cgq/jittor-lab/worktrees/hf-ecosystem-migration/datasets/tools/run_guide_tasks.py --task docs/source/use_with_pandas.mdx --device cpu --evidence /data6/cgq/jittor-lab/_state/hf-ecosystem-migration/20261108-r1/evidence/datasets-guides-release/guide-docs-source-use-with-pandas-mdx-cpu.json --record --optional-path /data6/cgq/jittor-lab/_state/hf-ecosystem-migration/20261108-r1/datasets-extras-overlay |
| error | — |

Original selected nodes:


<a id="execution-guide-docs-source-use-with-pyarrow-mdx-cpu"></a>

### guide-docs-source-use-with-pyarrow-mdx-cpu

| Field | Recorded value |
|---|---|
| backend | jittor |
| device | cpu |
| hardware | Intel(R) Xeon(R) Gold 6348 CPU @ 2.60GHz |
| exit_code | 0 |
| collected_nodes | 0 |
| call_results |  |
| versions |  |
| upstream_commit | 921c2a7c0c9494e86fd145e03f68d12fa4ef90a2 |
| framework_source_commit | e9f936937565ecf5608eabaa86b82f91385fcd60 |
| fallback_before | 0 |
| fallback_after | — |
| placement_scope | Jittor Var ownership and declared device asserted for every tensor value; remaining steps are host data operations |
| scope | — |
| selection | input: documented representative configuration |
| assertions | checks: name: row is Table; observed: True, name: row shape; observed: (1, 2), name: row values; observed: ['a'], name: batch is Table; observed: True, name: batch values; observed: ['a', 'b'], name: column is ChunkedArray; observed: True, name: column values; observed: ['a', 'b', 'c', 'd'], name: map columns; observed: ['col_0', 'col_1', 'col_2'], name: map col_2; observed: [1.0, 1.0], name: filter rows; observed: 1, name: filter values; observed: ['b'], name: streamed is Table; observed: True, name: streamed values; observed: ['a', 'b'], name: Dataset(table) rows; observed: 4, name: Dataset.data.table is Table; observed: True, name: Dataset.data.table columns; observed: ['col_0', 'col_1'], name: select indices mapping; observed: True, name: exported values; observed: ['b', 'd'], name: export excludes dropped rows; observed: 2; notes: —; optional_dependencies: ; reported: workflow: arrow format Table/ChunkedArray, Arrow compute map/filter, IterableDataset, Dataset(table), Dataset.data.table, indices mapping |
| upstream | version: 5.0.1; wheel_sha256: 9fbf73688f8c18f7529b4fe592abd04015f81d1e58001e4bac73ffb2b39d7cc4; payload_sha256: e39a9a423532ef288081c353ce8d06d996be03aaa1afb98686f8f7e726128dbb |
| setup_results |  |
| command | /home/cgq/jittor-lab/worktrees/hf-ecosystem-migration/datasets/tools/run_guide_tasks.py --task docs/source/use_with_pyarrow.mdx --device cpu --evidence /data6/cgq/jittor-lab/_state/hf-ecosystem-migration/20261108-r1/evidence/datasets-guides-release/guide-docs-source-use-with-pyarrow-mdx-cpu.json --record --optional-path /data6/cgq/jittor-lab/_state/hf-ecosystem-migration/20261108-r1/datasets-extras-overlay |
| error | — |

Original selected nodes:


<a id="execution-guide-docs-source-use-with-polars-mdx-cpu"></a>

### guide-docs-source-use-with-polars-mdx-cpu

| Field | Recorded value |
|---|---|
| backend | jittor |
| device | cpu |
| hardware | Intel(R) Xeon(R) Gold 6348 CPU @ 2.60GHz |
| exit_code | 0 |
| collected_nodes | 0 |
| call_results |  |
| versions |  |
| upstream_commit | 921c2a7c0c9494e86fd145e03f68d12fa4ef90a2 |
| framework_source_commit | e9f936937565ecf5608eabaa86b82f91385fcd60 |
| fallback_before | 0 |
| fallback_after | — |
| placement_scope | Jittor Var ownership and declared device asserted for every tensor value; remaining steps are host data operations |
| scope | — |
| selection | input: documented representative configuration |
| assertions | checks: name: row is DataFrame; observed: True, name: row shape; observed: (1, 2), name: row values; observed: {'col_0': "['a']", 'col_1': '[0.0]'}, name: batch is DataFrame; observed: True, name: batch shape; observed: (2, 2), name: batch values; observed: {'col_0': "['a', 'b']", 'col_1': '[0.0, 0.0]'}, name: column is Series; observed: True, name: column values; observed: ['a', 'b', 'c', 'd'], name: map columns; observed: ['col_0', 'col_1', 'col_2'], name: map col_2; observed: [1.0, 1.0], name: filter rows; observed: 1, name: filter values; observed: {'col_0': "['b']", 'col_1': '[0.0]', 'col_2': '[1.0]'}, name: streamed is DataFrame; observed: True, name: streamed values; observed: {'col_0': "['a', 'b']", 'col_1': '[0.0, 0.0]'}, name: from_polars rows; observed: 2, name: to_polars is DataFrame; observed: True, name: to_polars values; observed: {'text': "['foo', 'bar']", 'label': '[0, 1]'}, name: extracted solution; observed: ['42', None]; notes: ServiceNow-AI/R1-Distill-SFT 'v0' substituted with two in-memory solutions; the Polars str.extract expression is unchanged; optional_dependencies: polars: 2.1.0; reported: workflow: polars format DataFrame/Series, expression map/filter, IterableDataset, from_polars/to_polars, str.extract data extraction |
| upstream | version: 5.0.1; wheel_sha256: 9fbf73688f8c18f7529b4fe592abd04015f81d1e58001e4bac73ffb2b39d7cc4; payload_sha256: e39a9a423532ef288081c353ce8d06d996be03aaa1afb98686f8f7e726128dbb |
| setup_results |  |
| command | /home/cgq/jittor-lab/worktrees/hf-ecosystem-migration/datasets/tools/run_guide_tasks.py --task docs/source/use_with_polars.mdx --device cpu --evidence /data6/cgq/jittor-lab/_state/hf-ecosystem-migration/20261108-r1/evidence/datasets-guides-release/guide-docs-source-use-with-polars-mdx-cpu.json --record --optional-path /data6/cgq/jittor-lab/_state/hf-ecosystem-migration/20261108-r1/datasets-extras-overlay |
| error | — |

Original selected nodes:


<a id="execution-guide-docs-source-image-load-mdx-cpu"></a>

### guide-docs-source-image-load-mdx-cpu

| Field | Recorded value |
|---|---|
| backend | jittor |
| device | cpu |
| hardware | Intel(R) Xeon(R) Gold 6348 CPU @ 2.60GHz |
| exit_code | 0 |
| collected_nodes | 0 |
| call_results |  |
| versions |  |
| upstream_commit | 921c2a7c0c9494e86fd145e03f68d12fa4ef90a2 |
| framework_source_commit | e9f936937565ecf5608eabaa86b82f91385fcd60 |
| fallback_before | 0 |
| fallback_after | — |
| placement_scope | Jittor Var ownership and declared device asserted for every tensor value; remaining steps are host data operations |
| scope | — |
| selection | input: documented representative configuration |
| assertions | checks: name: image feature; observed: 'Image(mode=None, decode=True)', name: decoded image class; observed: 'PIL.PngImagePlugin.PngImageFile', name: decoded image size; observed: (16, 12), name: decoded image mode; observed: 'RGB', name: row-wise decode count; observed: 2, name: undecoded path; observed: '/home/cgq/jittor-lab/_state/hf-ecosystem-migration/20261108-r1/tmp/guide-task-y3ikgt7f/images/image_1.png', name: undecoded bytes; observed: None, name: imagefolder splits; observed: ['train'], name: imagefolder rows; observed: 6, name: imagefolder label names; observed: ['cat', 'dog'], name: imagefolder first label; observed: 0, name: imagefolder last label; observed: 1, name: imagefolder first image; observed: 'PngImageFile', name: manual builder rows; observed: 6, name: drop_labels schema; observed: ['image'], name: filtered rows; observed: 3, name: filtered label names; observed: ['cat', 'dog']; notes: streaming filters not exercised: ArrowNotImplementedError: Function 'equal' has no kernel matching input types (string, int8), the guide's integer label filter is evaluated before ClassLabel encoding and raises DatasetGenerationError: An error occurred while generating the dataset, Dataset.decode(num_threads=...) is not available on this datasets build; only row-wise Image decoding was verified, the guide's Hub example (AI-Lab-Makerere/beans) is represented by a local ImageFolder with the same structure; WebDataset/Lance sections need the webdataset/lance packages and remote archives and were not run; optional_dependencies: ; reported: workflow: cast_column Image/decode=False, ImageFolder labels/splits/drop_labels/streaming filters, Image decoding toggles |
| upstream | version: 5.0.1; wheel_sha256: 9fbf73688f8c18f7529b4fe592abd04015f81d1e58001e4bac73ffb2b39d7cc4; payload_sha256: e39a9a423532ef288081c353ce8d06d996be03aaa1afb98686f8f7e726128dbb |
| setup_results |  |
| command | /home/cgq/jittor-lab/worktrees/hf-ecosystem-migration/datasets/tools/run_guide_tasks.py --task docs/source/image_load.mdx --device cpu --evidence /data6/cgq/jittor-lab/_state/hf-ecosystem-migration/20261108-r1/evidence/datasets-guides-release/guide-docs-source-image-load-mdx-cpu.json --record --optional-path /data6/cgq/jittor-lab/_state/hf-ecosystem-migration/20261108-r1/datasets-extras-overlay |
| error | — |

Original selected nodes:


<a id="execution-guide-docs-source-image-process-mdx-cpu"></a>

### guide-docs-source-image-process-mdx-cpu

| Field | Recorded value |
|---|---|
| backend | jittor |
| device | cpu |
| hardware | AMD EPYC 9554 64-Core Processor |
| exit_code | 0 |
| collected_nodes | 0 |
| call_results |  |
| versions |  |
| upstream_commit | 921c2a7c0c9494e86fd145e03f68d12fa4ef90a2 |
| framework_source_commit | 6af550ad8b49b3eb3cba6747bb12b1f72b2c1270 |
| fallback_before | 0 |
| fallback_after | 0 |
| placement_scope | Tensor ownership and explicit per-boundary placement asserted; host preprocessing stays on CPU and consumer tensors use the declared device |
| scope | — |
| selection | input: documented representative configuration |
| assertions | checks: name: mapped schema; observed: ['pixel_values'], name: pixel_values class; observed: 'PIL.PngImagePlugin.PngImageFile', name: pixel_values size; observed: (100, 100), name: pixel_values mode; observed: 'RGB', name: mapped rows; observed: 3, name: cache reload size; observed: (100, 100), name: batch_size/writer_batch_size rows; observed: 3, name: augmented batch size; observed: 1, name: torchvision ToTensor pixel_values; observed: owner: jittor.Var; shape: 3, 12, 16; dtype: torch.float32; device: cpu, name: augmented consumer input; observed: owner: jittor.Var; shape: 3, 12, 16; dtype: torch.float32; device: cpu, name: augmented consumer output; observed: owner: jittor.Var; shape: 3, 12, 16; dtype: torch.float32; device: cpu, name: augmented consumer values; observed: True, name: canonical ToTensor CPU output; observed: owner: jittor.Var; shape: 3, 12, 16; dtype: torch.float32; device: cpu, name: canonical consumer input; observed: owner: jittor.Var; shape: 3, 12, 16; dtype: torch.float32; device: cpu, name: canonical consumer output; observed: owner: jittor.Var; shape: 3, 12, 16; dtype: torch.float32; device: cpu, name: canonical consumer loss; observed: owner: jittor.Var; shape: —; dtype: torch.float32; device: cpu, name: canonical consumer input gradient; observed: owner: jittor.Var; shape: 3, 12, 16; dtype: torch.float32; device: cpu, name: consumer parameter count; observed: 0; notes: —; optional_dependencies: torchvision: 2.11.0; reported: workflow: Dataset.map(batched, remove_columns, cache, batch_size/writer_batch_size), torchvision ColorJitter + ToTensor with set_transform; explicit CPU-to-device handoff, full consumer output and input gradient; comparison_scope: deterministic ToTensor input and arithmetic consumer; stochastic ColorJitter checked within each runtime; atol: 1e-06; rtol: 1e-06 |
| upstream | version: 5.0.1; wheel_sha256: 9fbf73688f8c18f7529b4fe592abd04015f81d1e58001e4bac73ffb2b39d7cc4; payload_sha256: e39a9a423532ef288081c353ce8d06d996be03aaa1afb98686f8f7e726128dbb |
| setup_results |  |
| command | tools/run_guide_tasks.py --backend jittor --task docs/source/image_process.mdx --device cpu --evidence image-process-cpu-candidate.json |
| error | — |
| validation_source | schema_version: 2; commit: e91565d367b523f74c0d10b89907d5a7916095ae; files: tools/_runtime.py: c107887084d2167edffd2d7256d880e0968402dcbdddcec4890e7917fdb9a7ef; tools/compare_guide_arrays.py: 735a1f556ee68cbabc4baf25b6d90d79241d58896b84111a237a458a6067d6c6; tools/guide_protocols.py: 77d19408ed8a3613cd8a21275d4a71817f3bd517aaf38f93791c4fa0e9e37ce8; tools/provenance.py: b4117b103394c7effdfbb46dcf1cf616da24f516ba907aae25436b8299c89aec; tools/run_guide_tasks.py: 6f7e733dff12db600e3a683af51fa33d7d10dd276ffa7df5c372b9c302140f48; tools/scenarios/__init__.py: 8a1e73162778c4e34812a22e634155482bf8da9f66da8b6d0d79023d0429a707; tools/scenarios/media.py: c74aa2197ed3c2b04a6439cb89e7a1a21f24d65c2b4f533dd515dc4467f9086a |
| execution_environment | CUDA_VISIBLE_DEVICES: —; CUDA_LAUNCH_BLOCKING: —; JT_BACKEND: cpu; nvcc_path: — |
| arrays | path: image-process-cpu-candidate.npz; sha256: b7f51603ddb0d844727db2cac693b0a549cbaa69f2e6c7b4b9844650bc083e79; entries: cpu_pixels: shape: 3, 12, 16; dtype: float32; device_pixels: shape: 3, 12, 16; dtype: float32; consumer_output: shape: 3, 12, 16; dtype: float32; consumer_loss: shape: —; dtype: float32; consumer_input_gradient: shape: 3, 12, 16; dtype: float32 |
| comparison | path: image-process-cpu-compare.json; sha256: 2fc342ce8d15009e1ce6f6a789226cfa26c5ee2c84ce3f85a2623bef90dce2e1; scope: Full deterministic ToTensor input, consumer output/loss and input gradient; stochastic ColorJitter checked within each runtime, no cross-runtime RNG equality claim; atol: 1e-06; rtol: 1e-06 |

Original selected nodes:


<a id="execution-guide-docs-source-image-dataset-mdx-cpu"></a>

### guide-docs-source-image-dataset-mdx-cpu

| Field | Recorded value |
|---|---|
| backend | jittor |
| device | cpu |
| hardware | Intel(R) Xeon(R) Gold 6348 CPU @ 2.60GHz |
| exit_code | 0 |
| collected_nodes | 0 |
| call_results |  |
| versions |  |
| upstream_commit | 921c2a7c0c9494e86fd145e03f68d12fa4ef90a2 |
| framework_source_commit | e9f936937565ecf5608eabaa86b82f91385fcd60 |
| fallback_before | 0 |
| fallback_after | — |
| placement_scope | Jittor Var ownership and declared device asserted for every tensor value; remaining steps are host data operations |
| scope | — |
| selection | input: documented representative configuration |
| assertions | checks: name: imagefolder splits; observed: ['test', 'train'], name: train label names; observed: ['cat', 'dog'], name: split rows; observed: {'train': '6', 'test': '2'}, name: explicit builder splits; observed: ['test', 'train'], name: drop_labels schema; observed: ['image'], name: caption rows; observed: 3, name: caption text; observed: 'a golden retriever playing with a ball', name: caption schema; observed: ['image', 'text'], name: drop_metadata schema; observed: ['image'], name: detection rows; observed: 2, name: detection objects; observed: {'bbox': '[[302.0, 109.0, 73.0, 52.0]]', 'categories': '[0]'}; notes: Dataset.push_to_hub and HfApi.upload_folder need Hub credentials; the multi-file (*_file_name/*_file_names) metadata variants, WebDataset and Lance sections were not exercised; optional_dependencies: ; reported: workflow: ImageFolder class labels/multi-split/metadata.csv captioning/metadata.jsonl objects/drop_labels/drop_metadata |
| upstream | version: 5.0.1; wheel_sha256: 9fbf73688f8c18f7529b4fe592abd04015f81d1e58001e4bac73ffb2b39d7cc4; payload_sha256: e39a9a423532ef288081c353ce8d06d996be03aaa1afb98686f8f7e726128dbb |
| setup_results |  |
| command | /home/cgq/jittor-lab/worktrees/hf-ecosystem-migration/datasets/tools/run_guide_tasks.py --task docs/source/image_dataset.mdx --device cpu --evidence /data6/cgq/jittor-lab/_state/hf-ecosystem-migration/20261108-r1/evidence/datasets-guides-release/guide-docs-source-image-dataset-mdx-cpu.json --record --optional-path /data6/cgq/jittor-lab/_state/hf-ecosystem-migration/20261108-r1/datasets-extras-overlay |
| error | — |

Original selected nodes:


<a id="execution-guide-docs-source-video-dataset-mdx-cpu"></a>

### guide-docs-source-video-dataset-mdx-cpu

| Field | Recorded value |
|---|---|
| backend | jittor |
| device | cpu |
| hardware | Intel(R) Xeon(R) Gold 6348 CPU @ 2.60GHz |
| exit_code | 0 |
| collected_nodes | 0 |
| call_results |  |
| versions |  |
| upstream_commit | 921c2a7c0c9494e86fd145e03f68d12fa4ef90a2 |
| framework_source_commit | e9f936937565ecf5608eabaa86b82f91385fcd60 |
| fallback_before | 0 |
| fallback_after | — |
| placement_scope | Jittor Var ownership and declared device asserted for every tensor value; remaining steps are host data operations |
| scope | — |
| selection | input: documented representative configuration |
| assertions | checks: name: local video feature; observed: "Video(decode=True, stream_index=None, dimension_order='NCHW', num_ffmpeg_threads=1, device='cpu', seek_mode='exact')", name: videofolder splits; observed: ['test', 'train'], name: videofolder label names; observed: ['cat', 'dog'], name: split rows; observed: {'train': '2', 'test': '2'}, name: explicit builder splits; observed: ['test', 'train'], name: drop_labels schema; observed: ['video'], name: caption rows; observed: 3, name: caption text; observed: 'This is a golden retriever playing with a ball', name: caption schema; observed: ['video', 'text'], name: multiple-file rows; observed: 2, name: multiple-file schema; observed: ['left', 'right']; notes: HfApi.upload_folder needs Hub credentials; WebDataset and Lance sections need webdataset/lance; the list-valued *_file_names variant was not exercised; .mp4 fixtures are placeholders because no encoder is installed; optional_dependencies: ; reported: workflow: VideoFolder multi-split labels/metadata.csv captions/metadata.jsonl multiple files/drop_labels |
| upstream | version: 5.0.1; wheel_sha256: 9fbf73688f8c18f7529b4fe592abd04015f81d1e58001e4bac73ffb2b39d7cc4; payload_sha256: e39a9a423532ef288081c353ce8d06d996be03aaa1afb98686f8f7e726128dbb |
| setup_results |  |
| command | /home/cgq/jittor-lab/worktrees/hf-ecosystem-migration/datasets/tools/run_guide_tasks.py --task docs/source/video_dataset.mdx --device cpu --evidence /data6/cgq/jittor-lab/_state/hf-ecosystem-migration/20261108-r1/evidence/datasets-guides-release/guide-docs-source-video-dataset-mdx-cpu.json --record --optional-path /data6/cgq/jittor-lab/_state/hf-ecosystem-migration/20261108-r1/datasets-extras-overlay |
| error | — |

Original selected nodes:


<a id="execution-guide-docs-source-document-load-mdx-cpu"></a>

### guide-docs-source-document-load-mdx-cpu

| Field | Recorded value |
|---|---|
| backend | jittor |
| device | cpu |
| hardware | Intel(R) Xeon(R) Gold 6348 CPU @ 2.60GHz |
| exit_code | 0 |
| collected_nodes | 0 |
| call_results |  |
| versions |  |
| upstream_commit | 921c2a7c0c9494e86fd145e03f68d12fa4ef90a2 |
| framework_source_commit | e9f936937565ecf5608eabaa86b82f91385fcd60 |
| fallback_before | 0 |
| fallback_after | — |
| placement_scope | Jittor Var ownership and declared device asserted for every tensor value; remaining steps are host data operations |
| scope | — |
| selection | input: documented representative configuration |
| assertions | checks: name: pdf feature; observed: 'Pdf(decode=True)', name: undecoded pdf path; observed: '/home/cgq/jittor-lab/_state/hf-ecosystem-migration/20261108-r1/tmp/guide-task-r1nyzxuk/pdfs/pdf_1.pdf', name: undecoded pdf bytes; observed: None, name: pdffolder splits; observed: ['train'], name: pdffolder rows; observed: 4, name: pdffolder label names; observed: ['invoice', 'resume'], name: pdffolder feature; observed: 'Pdf(decode=True)', name: drop_labels schema; observed: ['pdf'], name: pdfplumber version; observed: '0.11.10', name: decoded pdf class; observed: 'pdfplumber.pdf.PDF', name: decoded page count; observed: 1, name: first page repr; observed: '&lt;Page:1>', name: extracted text; observed: 'Hello document one', name: extract_tables; observed: [], name: rendered page image; observed: {'size': '(200, 200)', 'mode': "'P'"}, name: pdffolder decoded class; observed: 'PDF'; notes: Dataset.decode(num_threads=...) is not available on this datasets build, streaming filters would decode PDF rows and were not iterated; the guide's Docling report example is represented by generated single-page PDFs; optional_dependencies: pdfplumber: 0.11.10; reported: workflow: Pdf cast_column/decode=False, PdfFolder labels/drop_labels, pdfplumber page text/tables/to_image, decode toggles |
| upstream | version: 5.0.1; wheel_sha256: 9fbf73688f8c18f7529b4fe592abd04015f81d1e58001e4bac73ffb2b39d7cc4; payload_sha256: e39a9a423532ef288081c353ce8d06d996be03aaa1afb98686f8f7e726128dbb |
| setup_results |  |
| command | /home/cgq/jittor-lab/worktrees/hf-ecosystem-migration/datasets/tools/run_guide_tasks.py --task docs/source/document_load.mdx --device cpu --evidence /data6/cgq/jittor-lab/_state/hf-ecosystem-migration/20261108-r1/evidence/datasets-guides-release/guide-docs-source-document-load-mdx-cpu.json --record --optional-path /data6/cgq/jittor-lab/_state/hf-ecosystem-migration/20261108-r1/datasets-extras-overlay |
| error | — |

Original selected nodes:


<a id="execution-guide-docs-source-document-dataset-mdx-cpu"></a>

### guide-docs-source-document-dataset-mdx-cpu

| Field | Recorded value |
|---|---|
| backend | jittor |
| device | cpu |
| hardware | Intel(R) Xeon(R) Gold 6348 CPU @ 2.60GHz |
| exit_code | 0 |
| collected_nodes | 0 |
| call_results |  |
| versions |  |
| upstream_commit | 921c2a7c0c9494e86fd145e03f68d12fa4ef90a2 |
| framework_source_commit | e9f936937565ecf5608eabaa86b82f91385fcd60 |
| fallback_before | 0 |
| fallback_after | — |
| placement_scope | Jittor Var ownership and declared device asserted for every tensor value; remaining steps are host data operations |
| scope | — |
| selection | input: documented representative configuration |
| assertions | checks: name: local pdf feature; observed: 'Pdf(decode=True)', name: pdffolder splits; observed: ['test', 'train'], name: pdffolder label names; observed: ['invoice', 'resume'], name: split rows; observed: {'train': '4', 'test': '1'}, name: explicit builder splits; observed: ['test', 'train'], name: drop_labels schema; observed: ['pdf'], name: ocr rows; observed: 3, name: ocr text; observed: 'Invoice 1234 from 01/01/1970', name: ocr schema; observed: ['pdf', 'text'], name: multiple-document rows; observed: 2, name: multiple-document schema; observed: ['input', 'output'], name: pdffolder decoded class; observed: 'pdfplumber.pdf.PDF', name: pdffolder page text; observed: 'invoice document 1'; notes: HfApi.upload_folder needs Hub credentials; the list-valued *_file_names variant was not exercised; generated PDFs stand in for the guide's resumes/invoices; optional_dependencies: pdfplumber: 0.11.10; reported: workflow: PdfFolder multi-split labels/metadata.csv OCR text/metadata.jsonl multiple documents/drop_labels/decode |
| upstream | version: 5.0.1; wheel_sha256: 9fbf73688f8c18f7529b4fe592abd04015f81d1e58001e4bac73ffb2b39d7cc4; payload_sha256: e39a9a423532ef288081c353ce8d06d996be03aaa1afb98686f8f7e726128dbb |
| setup_results |  |
| command | /home/cgq/jittor-lab/worktrees/hf-ecosystem-migration/datasets/tools/run_guide_tasks.py --task docs/source/document_dataset.mdx --device cpu --evidence /data6/cgq/jittor-lab/_state/hf-ecosystem-migration/20261108-r1/evidence/datasets-guides-release/guide-docs-source-document-dataset-mdx-cpu.json --record --optional-path /data6/cgq/jittor-lab/_state/hf-ecosystem-migration/20261108-r1/datasets-extras-overlay |
| error | — |

Original selected nodes:


<a id="execution-guide-docs-source-image-classification-mdx-cpu"></a>

### guide-docs-source-image-classification-mdx-cpu

| Field | Recorded value |
|---|---|
| backend | jittor |
| device | cpu |
| hardware | Intel(R) Xeon(R) Gold 6348 CPU @ 2.60GHz |
| exit_code | 0 |
| collected_nodes | 0 |
| call_results |  |
| versions |  |
| upstream_commit | 921c2a7c0c9494e86fd145e03f68d12fa4ef90a2 |
| framework_source_commit | e9f936937565ecf5608eabaa86b82f91385fcd60 |
| fallback_before | 0 |
| fallback_after | — |
| placement_scope | Jittor Var ownership and declared device asserted for every tensor value; remaining steps are host data operations |
| scope | — |
| selection | input: documented representative configuration |
| assertions | checks: name: beans rows; observed: True, name: augmented image shape; observed: (256, 256, 3), name: augmented image dtype; observed: 'uint8', name: augmented fields include pixel_values; observed: True, name: augmented batch rows; observed: 2; notes: —; optional_dependencies: albumentations: 2.0.8; reported: workflow: albumentations Compose RandomCrop/HorizontalFlip/RandomBrightnessContrast applied with Dataset.set_transform; source: AI-Lab-Makerere/beans train |
| upstream | version: 5.0.1; wheel_sha256: 9fbf73688f8c18f7529b4fe592abd04015f81d1e58001e4bac73ffb2b39d7cc4; payload_sha256: e39a9a423532ef288081c353ce8d06d996be03aaa1afb98686f8f7e726128dbb |
| setup_results |  |
| command | /home/cgq/jittor-lab/worktrees/hf-ecosystem-migration/datasets/tools/run_guide_tasks.py --task docs/source/image_classification.mdx --device cpu --evidence /data6/cgq/jittor-lab/_state/hf-ecosystem-migration/20261108-r1/evidence/datasets-guides-release/guide-docs-source-image-classification-mdx-cpu.json --record --optional-path /data6/cgq/jittor-lab/_state/hf-ecosystem-migration/20261108-r1/datasets-extras-overlay |
| error | — |

Original selected nodes:


<a id="execution-guide-docs-source-object-detection-mdx-cpu"></a>

### guide-docs-source-object-detection-mdx-cpu

| Field | Recorded value |
|---|---|
| backend | jittor |
| device | cpu |
| hardware | Intel(R) Xeon(R) Gold 6348 CPU @ 2.60GHz |
| exit_code | 0 |
| collected_nodes | 0 |
| call_results |  |
| versions |  |
| upstream_commit | 921c2a7c0c9494e86fd145e03f68d12fa4ef90a2 |
| framework_source_commit | e9f936937565ecf5608eabaa86b82f91385fcd60 |
| fallback_before | 0 |
| fallback_after | — |
| placement_scope | Jittor Var ownership and declared device asserted for every tensor value; remaining steps are host data operations |
| scope | — |
| selection | input: documented representative configuration |
| assertions | checks: name: detection image shape; observed: (480, 480, 3), name: detection bbox count; observed: 2, name: detection categories; observed: [4.0, 0.0], name: bbox width scale; observed: True, name: bbox height scale; observed: True, name: bbox width scale; observed: True, name: bbox height scale; observed: True, name: horizontal flip mirrors bbox centers; observed: True, name: transformed batch rows; observed: 1, name: converted first bbox; observed: [10.0, 10.0, 60.0, 50.0], name: bbox visualization shape; observed: (3, 240, 320), name: bbox visualization dtype; observed: True; notes: rishitdagli/cppe-5 is replaced by one generated image with the same objects.bbox/category fields; the guide's Resize+flip respects COCO boxes; optional_dependencies: albumentations: 2.0.8; reported: workflow: albumentations BboxParams COCO Resize/HorizontalFlip/RandomBrightnessContrast and Dataset.set_transform batching |
| upstream | version: 5.0.1; wheel_sha256: 9fbf73688f8c18f7529b4fe592abd04015f81d1e58001e4bac73ffb2b39d7cc4; payload_sha256: e39a9a423532ef288081c353ce8d06d996be03aaa1afb98686f8f7e726128dbb |
| setup_results |  |
| command | /home/cgq/jittor-lab/worktrees/hf-ecosystem-migration/datasets/tools/run_guide_tasks.py --task docs/source/object_detection.mdx --device cpu --evidence /data6/cgq/jittor-lab/_state/hf-ecosystem-migration/20261108-r1/evidence/datasets-guides-release/guide-docs-source-object-detection-mdx-cpu.json --record --optional-path /data6/cgq/jittor-lab/_state/hf-ecosystem-migration/20261108-r1/datasets-extras-overlay |
| error | — |

Original selected nodes:


<a id="execution-guide-docs-source-semantic-segmentation-mdx-cpu"></a>

### guide-docs-source-semantic-segmentation-mdx-cpu

| Field | Recorded value |
|---|---|
| backend | jittor |
| device | cpu |
| hardware | Intel(R) Xeon(R) Gold 6348 CPU @ 2.60GHz |
| exit_code | 0 |
| collected_nodes | 0 |
| call_results |  |
| versions |  |
| upstream_commit | 921c2a7c0c9494e86fd145e03f68d12fa4ef90a2 |
| framework_source_commit | e9f936937565ecf5608eabaa86b82f91385fcd60 |
| fallback_before | 0 |
| fallback_after | — |
| placement_scope | Jittor Var ownership and declared device asserted for every tensor value; remaining steps are host data operations |
| scope | — |
| selection | input: documented representative configuration |
| assertions | checks: name: segmentation image shape; observed: (256, 256, 3), name: segmentation mask shape; observed: (256, 256), name: segmentation mask dtype; observed: 'uint8', name: segmentation mask classes; observed: [0, 1, 2]; notes: scene_parse_150 is replaced by a generated RGB image and label mask with the same image/annotation/scene_category fields; the torchvision alternative is not exercised under the Jittor torch shim; optional_dependencies: albumentations: 2.0.8; reported: workflow: albumentations Resize/RandomBrightnessContrast applied to image and mask through Dataset.set_transform |
| upstream | version: 5.0.1; wheel_sha256: 9fbf73688f8c18f7529b4fe592abd04015f81d1e58001e4bac73ffb2b39d7cc4; payload_sha256: e39a9a423532ef288081c353ce8d06d996be03aaa1afb98686f8f7e726128dbb |
| setup_results |  |
| command | /home/cgq/jittor-lab/worktrees/hf-ecosystem-migration/datasets/tools/run_guide_tasks.py --task docs/source/semantic_segmentation.mdx --device cpu --evidence /data6/cgq/jittor-lab/_state/hf-ecosystem-migration/20261108-r1/evidence/datasets-guides-release/guide-docs-source-semantic-segmentation-mdx-cpu.json --record --optional-path /data6/cgq/jittor-lab/_state/hf-ecosystem-migration/20261108-r1/datasets-extras-overlay |
| error | — |

Original selected nodes:


<a id="execution-guide-docs-source-depth-estimation-mdx-cpu"></a>

### guide-docs-source-depth-estimation-mdx-cpu

| Field | Recorded value |
|---|---|
| backend | jittor |
| device | cpu |
| hardware | Intel(R) Xeon(R) Gold 6348 CPU @ 2.60GHz |
| exit_code | 0 |
| collected_nodes | 0 |
| call_results |  |
| versions |  |
| upstream_commit | 921c2a7c0c9494e86fd145e03f68d12fa4ef90a2 |
| framework_source_commit | e9f936937565ecf5608eabaa86b82f91385fcd60 |
| fallback_before | 0 |
| fallback_after | — |
| placement_scope | Jittor Var ownership and declared device asserted for every tensor value; remaining steps are host data operations |
| scope | — |
| selection | input: documented representative configuration |
| assertions | checks: name: depth image shape; observed: (448, 576, 3), name: depth map shape; observed: (448, 576), name: depth map dtype; observed: 'float32', name: depth map stays positive; observed: True; notes: sayakpaul/nyu_depth_v2 is replaced by a generated RGB image and float32 TIFF depth map; additional_targets maps the depth target to mask; optional_dependencies: albumentations: 2.0.8; reported: workflow: albumentations additional_targets depth pipeline with HorizontalFlip/RandomCrop/brightness/gamma/HSV |
| upstream | version: 5.0.1; wheel_sha256: 9fbf73688f8c18f7529b4fe592abd04015f81d1e58001e4bac73ffb2b39d7cc4; payload_sha256: e39a9a423532ef288081c353ce8d06d996be03aaa1afb98686f8f7e726128dbb |
| setup_results |  |
| command | /home/cgq/jittor-lab/worktrees/hf-ecosystem-migration/datasets/tools/run_guide_tasks.py --task docs/source/depth_estimation.mdx --device cpu --evidence /data6/cgq/jittor-lab/_state/hf-ecosystem-migration/20261108-r1/evidence/datasets-guides-release/guide-docs-source-depth-estimation-mdx-cpu.json --record --optional-path /data6/cgq/jittor-lab/_state/hf-ecosystem-migration/20261108-r1/datasets-extras-overlay |
| error | — |

Original selected nodes:


<a id="execution-guide-docs-source-faiss-es-mdx-cpu"></a>

### guide-docs-source-faiss-es-mdx-cpu

| Field | Recorded value |
|---|---|
| backend | jittor |
| device | cpu |
| hardware | Intel(R) Xeon(R) Gold 6348 CPU @ 2.60GHz |
| exit_code | 0 |
| collected_nodes | 0 |
| call_results |  |
| versions |  |
| upstream_commit | 921c2a7c0c9494e86fd145e03f68d12fa4ef90a2 |
| framework_source_commit | e9f936937565ecf5608eabaa86b82f91385fcd60 |
| fallback_before | 0 |
| fallback_after | — |
| placement_scope | Jittor Var ownership and declared device asserted for every tensor value; remaining steps are host data operations |
| scope | — |
| selection | input: documented representative configuration |
| assertions | checks: name: faiss version; observed: '1.15.1', name: search corpus rows; observed: 8, name: index wrapper; observed: 'FaissIndex', name: faiss index type; observed: 'IndexFlat', name: faiss dimension; observed: 16, name: nearest line; observed: 'document 3 about topic 3', name: nearest score; observed: 0.0, name: nearest count; observed: 3, name: k larger than corpus; observed: 8, name: k larger first line; observed: 'document 3 about topic 3', name: range_search limits; observed: [0, 1], name: range_search indices; observed: [3], name: range_search distance; observed: 0.0, name: faiss index written; observed: True, name: reloaded nearest line; observed: 'document 3 about topic 3', name: reloaded nearest score; observed: 0.0; notes: Elasticsearch sub-sections not exercised: no local Elasticsearch server, and the client import fails (ModuleNotFoundError: No module named 'elasticsearch'), DPR context/question encoders not exercised (transformers and a real torch runtime are unavailable); deterministic local embeddings stand in for the guide's DPR vectors, and crime_and_punish is replaced by representative rows; optional_dependencies: faiss: 1.15.1; reported: workflow: Dataset.add_faiss_index, get_nearest_examples, range_search, save_faiss_index/load_faiss_index with local embeddings |
| upstream | version: 5.0.1; wheel_sha256: 9fbf73688f8c18f7529b4fe592abd04015f81d1e58001e4bac73ffb2b39d7cc4; payload_sha256: e39a9a423532ef288081c353ce8d06d996be03aaa1afb98686f8f7e726128dbb |
| setup_results |  |
| command | /home/cgq/jittor-lab/worktrees/hf-ecosystem-migration/datasets/tools/run_guide_tasks.py --task docs/source/faiss_es.mdx --device cpu --evidence /data6/cgq/jittor-lab/_state/hf-ecosystem-migration/20261108-r1/evidence/datasets-guides-release/guide-docs-source-faiss-es-mdx-cpu.json --record --optional-path /data6/cgq/jittor-lab/_state/hf-ecosystem-migration/20261108-r1/datasets-extras-overlay |
| error | — |

Original selected nodes:


<a id="execution-guide-docs-source-tsfile-load-mdx-cpu"></a>

### guide-docs-source-tsfile-load-mdx-cpu

| Field | Recorded value |
|---|---|
| backend | jittor |
| device | cpu |
| hardware | Intel(R) Xeon(R) Gold 6348 CPU @ 2.60GHz |
| exit_code | 0 |
| collected_nodes | 0 |
| call_results |  |
| versions |  |
| upstream_commit | 921c2a7c0c9494e86fd145e03f68d12fa4ef90a2 |
| framework_source_commit | e9f936937565ecf5608eabaa86b82f91385fcd60 |
| fallback_before | 0 |
| fallback_after | — |
| placement_scope | Jittor Var ownership and declared device asserted for every tensor value; remaining steps are host data operations |
| scope | — |
| selection | input: documented representative configuration |
| assertions | checks: name: splits; observed: ['train'], name: features; observed: ['timeseries_id', 'time', 'value'], name: device rows; observed: 91, name: device id; observed: 'Bear_assembly_Angel', name: series lengths; observed: [8760, 8760], name: first timestamps; observed: ['2017-01-01 00:00:00', '2017-01-01 01:00:00'], name: last timestamp; observed: '2017-12-31 23:00:00', name: time is ascending; observed: True, name: column projection schema; observed: ['timeseries_id', 'time', 'value'], name: column projection rows; observed: 91, name: column projection series; observed: [8760, 8760], name: window length; observed: 6, name: window bounds; observed: ['2017-01-01 00:00:00', '2017-01-01 05:00:00'], name: timestamp feature; observed: "List(Value('timestamp[us, tz=UTC]'))", name: timestamp tz-aware; observed: True, name: timestamp unit interpretation; observed: 1483228800000; notes: the datetime/date/ISO spellings of start_time/end_time raise TypeError in the pinned datasets builder (it forwards the value to tsfile, which expects an int); the documented integer-epoch form is exercised instead, local data_files mapping, table_name selection, multi-file schema evolution, on_bad_files and the memory/output batching parameters are not exercised; optional_dependencies: tsfile: unknown; reported: workflow: load_dataset(tsfile/lotsa_data), columns projection, integer-epoch time pushdown, timestamp_unit/tz |
| upstream | version: 5.0.1; wheel_sha256: 9fbf73688f8c18f7529b4fe592abd04015f81d1e58001e4bac73ffb2b39d7cc4; payload_sha256: e39a9a423532ef288081c353ce8d06d996be03aaa1afb98686f8f7e726128dbb |
| setup_results |  |
| command | /home/cgq/jittor-lab/worktrees/hf-ecosystem-migration/datasets/tools/run_guide_tasks.py --task docs/source/tsfile_load.mdx --device cpu --evidence /data6/cgq/jittor-lab/_state/hf-ecosystem-migration/20261108-r1/evidence/datasets-guides-release/guide-docs-source-tsfile-load-mdx-cpu.json --record --optional-path /data6/cgq/jittor-lab/_state/hf-ecosystem-migration/20261108-r1/datasets-extras-overlay |
| error | — |

Original selected nodes:


<a id="execution-guide-docs-source-mesh-load-mdx-cpu"></a>

### guide-docs-source-mesh-load-mdx-cpu

| Field | Recorded value |
|---|---|
| backend | jittor |
| device | cpu |
| hardware | Intel(R) Xeon(R) Gold 6348 CPU @ 2.60GHz |
| exit_code | 0 |
| collected_nodes | 0 |
| call_results |  |
| versions |  |
| upstream_commit | 921c2a7c0c9494e86fd145e03f68d12fa4ef90a2 |
| framework_source_commit | e9f936937565ecf5608eabaa86b82f91385fcd60 |
| fallback_before | 0 |
| fallback_after | — |
| placement_scope | Jittor Var ownership and declared device asserted for every tensor value; remaining steps are host data operations |
| scope | — |
| selection | input: documented representative configuration |
| assertions | checks: name: mesh file kinds; observed: ['Scene', 'Trimesh', 'Trimesh'], name: glb scene geometries; observed: 1, name: glb scene extents; observed: [1.0, 2.0, 3.0], name: stl vertices; observed: 8, name: ply faces; observed: 12, name: decode=False path; observed: '/home/cgq/jittor-lab/_state/hf-ecosystem-migration/20261108-r1/tmp/guide-task-kva0hgrh/local/model.stl', name: decode=False bytes; observed: None, name: meshfolder splits; observed: ['train'], name: meshfolder columns; observed: ['mesh', 'label'], name: meshfolder label names; observed: ['diya', 'kalash'], name: meshfolder labels; observed: Column([0, 0, 1, 1]), name: meshfolder decoded; observed: True, name: auto-detected folder columns; observed: ['mesh', 'label'], name: auto-detected folder rows; observed: 4, name: drop_labels columns; observed: ['mesh'], name: streaming decode path; observed: True; notes: the Hub example VINAY-UMRETHE/My-Mesh-Dataset is replaced by generated local .glb/.ply/.stl files; the MeshFolder sections run against a local four-file tree; optional_dependencies: trimesh: 5.2.0; reported: workflow: Mesh cast_column decode/decode=False, MeshFolder labels and auto-detection, drop_labels, streaming decode(False) |
| upstream | version: 5.0.1; wheel_sha256: 9fbf73688f8c18f7529b4fe592abd04015f81d1e58001e4bac73ffb2b39d7cc4; payload_sha256: e39a9a423532ef288081c353ce8d06d996be03aaa1afb98686f8f7e726128dbb |
| setup_results |  |
| command | /home/cgq/jittor-lab/worktrees/hf-ecosystem-migration/datasets/tools/run_guide_tasks.py --task docs/source/mesh_load.mdx --device cpu --evidence /data6/cgq/jittor-lab/_state/hf-ecosystem-migration/20261108-r1/evidence/datasets-guides-release/guide-docs-source-mesh-load-mdx-cpu.json --record --optional-path /data6/cgq/jittor-lab/_state/hf-ecosystem-migration/20261108-r1/datasets-extras-overlay |
| error | — |

Original selected nodes:


<a id="execution-guide-docs-source-mesh-dataset-mdx-cpu"></a>

### guide-docs-source-mesh-dataset-mdx-cpu

| Field | Recorded value |
|---|---|
| backend | jittor |
| device | cpu |
| hardware | Intel(R) Xeon(R) Gold 6348 CPU @ 2.60GHz |
| exit_code | 0 |
| collected_nodes | 0 |
| call_results |  |
| versions |  |
| upstream_commit | 921c2a7c0c9494e86fd145e03f68d12fa4ef90a2 |
| framework_source_commit | e9f936937565ecf5608eabaa86b82f91385fcd60 |
| fallback_before | 0 |
| fallback_after | — |
| placement_scope | Jittor Var ownership and declared device asserted for every tensor value; remaining steps are host data operations |
| scope | — |
| selection | input: documented representative configuration |
| assertions | checks: name: local mesh kinds; observed: ['Scene', 'Trimesh', 'Trimesh'], name: label splits; observed: ['test', 'train'], name: inferred label names; observed: ['diya', 'kalash'], name: inferred train labels; observed: Column([0, 1]), name: inferred test labels; observed: Column([0, 1]), name: labeled mesh decoded; observed: True, name: caption columns; observed: ['mesh', 'text'], name: caption value; observed: 'A brass diya with a small bowl and raised wick holder', name: caption mesh decoded; observed: True, name: multi mesh columns; observed: ['input', 'output'], name: multi mesh decoded; observed: {'input': 'True', 'output': 'True'}, name: list mesh columns; observed: ['parts', 'label'], name: list mesh count; observed: 2, name: list mesh decoded; observed: True, name: metadata filter rows; observed: 1, name: metadata filter value; observed: 'first', name: drop_metadata columns; observed: ['mesh']; notes: push_to_hub is not exercised: it needs an authenticated Hub write token; zip archives and Parquet metadata streaming are also left uncovered; optional_dependencies: trimesh: 5.2.0; reported: workflow: cast_column(Mesh), MeshFolder label inference across splits, caption metadata, multiple mesh fields, mesh lists, filters, drop_metadata |
| upstream | version: 5.0.1; wheel_sha256: 9fbf73688f8c18f7529b4fe592abd04015f81d1e58001e4bac73ffb2b39d7cc4; payload_sha256: e39a9a423532ef288081c353ce8d06d996be03aaa1afb98686f8f7e726128dbb |
| setup_results |  |
| command | /home/cgq/jittor-lab/worktrees/hf-ecosystem-migration/datasets/tools/run_guide_tasks.py --task docs/source/mesh_dataset.mdx --device cpu --evidence /data6/cgq/jittor-lab/_state/hf-ecosystem-migration/20261108-r1/evidence/datasets-guides-release/guide-docs-source-mesh-dataset-mdx-cpu.json --record --optional-path /data6/cgq/jittor-lab/_state/hf-ecosystem-migration/20261108-r1/datasets-extras-overlay |
| error | — |

Original selected nodes:


<a id="execution-guide-docs-source-nifti-dataset-mdx-cpu"></a>

### guide-docs-source-nifti-dataset-mdx-cpu

| Field | Recorded value |
|---|---|
| backend | jittor |
| device | cpu |
| hardware | AMD EPYC 9554 64-Core Processor |
| exit_code | 0 |
| collected_nodes | 0 |
| call_results |  |
| versions |  |
| upstream_commit | 921c2a7c0c9494e86fd145e03f68d12fa4ef90a2 |
| framework_source_commit | 6af550ad8b49b3eb3cba6747bb12b1f72b2c1270 |
| fallback_before | 0 |
| fallback_after | 0 |
| placement_scope | Tensor ownership and explicit per-boundary placement asserted; host preprocessing stays on CPU and consumer tensors use the declared device |
| scope | — |
| selection | input: documented representative configuration |
| assertions | checks: name: nifti image owner; observed: True, name: nifti image shape; observed: (32, 32, 32), name: nifti first voxel; observed: 1.0, name: nifti second voxel; observed: 2.0, name: nifti decode=False path matches; observed: True, name: nifti decode=False filename; observed: 'scan_001.nii.gz', name: nifti decode=False bytes; observed: None, name: nifti folder splits; observed: ['test', 'train', 'validation'], name: nifti folder rows; observed: {'train': '2', 'validation': '1', 'test': '1'}, name: nifti folder columns; observed: ['nifti', 'patient_id', 'age', 'diagnosis'], name: nifti folder patient; observed: 'P001', name: nifti folder image owner; observed: True, name: nifti folder image shape; observed: (8, 8, 8), name: nifti torch tensor; observed: owner: jittor.Var; shape: 32, 32, 32; dtype: torch.float64; device: cpu, name: nifti consumer input; observed: owner: jittor.Var; shape: 32, 32, 32; dtype: torch.float32; device: cpu, name: nifti consumer output; observed: owner: jittor.Var; shape: 32, 32, 32; dtype: torch.float32; device: cpu, name: nifti consumer loss; observed: owner: jittor.Var; shape: —; dtype: torch.float32; device: cpu, name: nifti consumer input gradient; observed: owner: jittor.Var; shape: 32, 32, 32; dtype: torch.float32; device: cpu, name: nifti consumer parameter count; observed: 0, name: nifti slices plotted; observed: 3, name: nifti slice figure written; observed: True; notes: push_to_hub/loading a personal Hub NIfTI repository is not exercised: it needs an authenticated Hub write token; optional_dependencies: nibabel: 5.4.2; reported: workflow: Dataset.cast_column(Nifti) decode/decode=False, NiftiFolder train/validation/test metadata, set_transform to torch tensors, slice plotting |
| upstream | version: 5.0.1; wheel_sha256: 9fbf73688f8c18f7529b4fe592abd04015f81d1e58001e4bac73ffb2b39d7cc4; payload_sha256: e39a9a423532ef288081c353ce8d06d996be03aaa1afb98686f8f7e726128dbb |
| setup_results |  |
| command | tools/run_guide_tasks.py --backend jittor --task docs/source/nifti_dataset.mdx --device cpu --optional-path candidate-overlay --evidence nifti-dataset-cpu-candidate.json |
| error | — |
| validation_source | schema_version: 2; commit: e91565d367b523f74c0d10b89907d5a7916095ae; files: tools/_runtime.py: c107887084d2167edffd2d7256d880e0968402dcbdddcec4890e7917fdb9a7ef; tools/compare_guide_arrays.py: 735a1f556ee68cbabc4baf25b6d90d79241d58896b84111a237a458a6067d6c6; tools/guide_protocols.py: 77d19408ed8a3613cd8a21275d4a71817f3bd517aaf38f93791c4fa0e9e37ce8; tools/provenance.py: b4117b103394c7effdfbb46dcf1cf616da24f516ba907aae25436b8299c89aec; tools/run_guide_tasks.py: 6f7e733dff12db600e3a683af51fa33d7d10dd276ffa7df5c372b9c302140f48; tools/scenarios/__init__.py: 8a1e73162778c4e34812a22e634155482bf8da9f66da8b6d0d79023d0429a707; tools/scenarios/applications.py: 25555cca216b164ba39f5c8509c9840cb7f6015823027fb5bef43a99c82ec27a |
| execution_environment | CUDA_VISIBLE_DEVICES: —; CUDA_LAUNCH_BLOCKING: —; JT_BACKEND: cpu; nvcc_path: — |
| arrays | path: nifti-dataset-cpu-candidate.npz; sha256: 7440be5f3569094b97f2f4bd0be4384b35b5879560e4ac8222ed251c2069f228; entries: nifti_host: shape: 32, 32, 32; dtype: float64; nifti_torch: shape: 32, 32, 32; dtype: float64; consumer_input: shape: 32, 32, 32; dtype: float32; consumer_output: shape: 32, 32, 32; dtype: float32; consumer_loss: shape: —; dtype: float32; consumer_input_gradient: shape: 32, 32, 32; dtype: float32 |
| comparison | path: nifti-dataset-cpu-compare.json; sha256: 45675b8f2cddc76e8e7a96d5e3916cb18be68fb9b9aa37d1346a4e66533164b9; scope: Complete 32x32x32 NIfTI decode, NiftiFolder metadata, set_transform torch tensor, explicit device consumer output/loss and input gradient, and matplotlib slice plotting; no Hub upload claim.; atol: 1e-06; rtol: 1e-06 |

Original selected nodes:


<a id="execution-official-configured-cpu"></a>

### official-configured-cpu

| Field | Recorded value |
|---|---|
| backend | jittor |
| device | cpu |
| hardware | AMD EPYC 9554 64-Core Processor |
| exit_code | 0 |
| collected_nodes | 25 |
| call_results | passed: 25 |
| versions |  |
| upstream_commit | 921c2a7c0c9494e86fd145e03f68d12fa4ef90a2 |
| framework_source_commit | 6af550ad8b49b3eb3cba6747bb12b1f72b2c1270 |
| fallback_before | 0 |
| fallback_after | 0 |
| placement_scope | — |
| scope | Selected official assertions with CPU runtime ownership |
| selection | tests/test_splits.py, tests/test_formatting.py::ArrowExtractorTest, tests/test_formatting.py::LazyDictTest, tests/test_formatting.py::test_torch_formatter_sets_default_dtypes |
| assertions | — |
| upstream | version: 5.0.1; wheel_sha256: 9fbf73688f8c18f7529b4fe592abd04015f81d1e58001e4bac73ffb2b39d7cc4; payload_sha256: e39a9a423532ef288081c353ce8d06d996be03aaa1afb98686f8f7e726128dbb |
| setup_results | passed: 25 |
| command | — |
| error | — |

Original selected nodes:

- `tests/test_splits.py::test_split_dict_to_yaml_list[split_dict0]`
- `tests/test_splits.py::test_split_dict_to_yaml_list[split_dict1]`
- `tests/test_splits.py::test_split_dict_to_yaml_list[split_dict2]`
- `tests/test_splits.py::test_split_dict_to_yaml_list[split_dict3]`
- `tests/test_splits.py::test_split_dict_asdict_has_dataset_name[split_info0]`
- `tests/test_splits.py::test_split_dict_asdict_has_dataset_name[split_info1]`
- `tests/test_splits.py::test_split_dict_asdict_has_dataset_name[split_info2]`
- `tests/test_splits.py::test_named_split_inequality`
- `tests/test_formatting.py::ArrowExtractorTest::test_numpy_extractor`
- `tests/test_formatting.py::ArrowExtractorTest::test_numpy_extractor_flat_numeric_with_nulls`
- `tests/test_formatting.py::ArrowExtractorTest::test_numpy_extractor_nested`
- `tests/test_formatting.py::ArrowExtractorTest::test_numpy_extractor_nested_with_nulls`
- `tests/test_formatting.py::ArrowExtractorTest::test_numpy_extractor_temporal`
- `tests/test_formatting.py::ArrowExtractorTest::test_pandas_extractor`
- `tests/test_formatting.py::ArrowExtractorTest::test_pandas_extractor_nested`
- `tests/test_formatting.py::ArrowExtractorTest::test_pandas_extractor_temporal`
- `tests/test_formatting.py::ArrowExtractorTest::test_polars_extractor`
- `tests/test_formatting.py::ArrowExtractorTest::test_polars_nested`
- `tests/test_formatting.py::ArrowExtractorTest::test_polars_temporal`
- `tests/test_formatting.py::ArrowExtractorTest::test_python_extractor`
- `tests/test_formatting.py::LazyDictTest::test_lazy_dict_copy`
- `tests/test_formatting.py::test_torch_formatter_sets_default_dtypes[None]`
- `tests/test_formatting.py::test_torch_formatter_sets_default_dtypes[cast_schema1]`
- `tests/test_formatting.py::test_torch_formatter_sets_default_dtypes[cast_schema2]`
- `tests/test_formatting.py::test_torch_formatter_sets_default_dtypes[cast_schema3]`

<a id="execution-guide-docs-source-process-mdx-format-cuda"></a>

### guide-docs-source-process-mdx-format-cuda

| Field | Recorded value |
|---|---|
| backend | jittor |
| device | cuda |
| hardware | NVIDIA GeForce RTX 4090 |
| exit_code | 0 |
| collected_nodes | 0 |
| call_results |  |
| versions |  |
| upstream_commit | 921c2a7c0c9494e86fd145e03f68d12fa4ef90a2 |
| framework_source_commit | 6af550ad8b49b3eb3cba6747bb12b1f72b2c1270 |
| fallback_before | 0 |
| fallback_after | 0 |
| placement_scope | Tensor ownership and explicit per-boundary placement asserted; host preprocessing stays on CPU and consumer tensors use the declared device |
| scope | — |
| selection | input: documented representative configuration |
| assertions | checks: name: string stays python; observed: 'foo', name: single torch token tensor; observed: owner: jittor.Var; shape: 3; dtype: torch.int64; device: cuda, name: batched torch token tensor; observed: owner: jittor.Var; shape: 2, 3; dtype: torch.int64; device: cuda, name: format reset; observed: None, name: reset token values; observed: [[0, 1, 2], [3, 4, 5]], name: set_format tensor; observed: owner: jittor.Var; shape: 3; dtype: torch.int64; device: cuda, name: set_format recorded; observed: 'torch', name: numpy batch; observed: {'text': '(2,)', 'tokens': '(2, 3)'}, name: numpy text values; observed: ['foo', 'bar'], name: pandas batch rows; observed: 2, name: pandas text values; observed: ['foo', 'bar'], name: pandas map upper; observed: ['FOO', 'BAR'], name: arrow batch type; observed: 'Table', name: arrow text values; observed: ['foo', 'bar'], name: tokenizer library version; observed: '5.9.0', name: tokenizer library source; observed: 'd8919d0cc92c9dd3eec1b6c7674cf4f83e8e6ea71cedb8c138d184c6a8190d46', name: tokenizer asset config.json; observed: '7160e1553ad2ca51d8c1cb066be533db31826e12d173824c1bb0cb1a4f187d20', name: tokenizer asset tokenizer_config.json; observed: 'a025160ef0431f1a392f6f050c1310f4c5d9fb6f275932dbccba73c4d214bf10', name: tokenizer asset tokenizer.json; observed: 'ce64fce797c24f68df90b40a3f74f579b336a493db14bd583fd520ea0d8c9a98', name: tokenizer asset vocab.txt; observed: '07eced375cec144d27c900241f3e339478dec958f92fddbc551f295c992038a3', name: tokenizer class; observed: 'BertTokenizer', name: tokenizer cpu input_ids; observed: owner: jittor.Var; shape: 2, 19; dtype: torch.int64; device: cpu, name: tokenizer cpu token_type_ids; observed: owner: jittor.Var; shape: 2, 19; dtype: torch.int64; device: cpu, name: tokenizer cpu attention_mask; observed: owner: jittor.Var; shape: 2, 19; dtype: torch.int64; device: cpu, name: tokenizer device input_ids; observed: owner: jittor.Var; shape: 2, 19; dtype: torch.int64; device: cuda, name: tokenizer device token_type_ids; observed: owner: jittor.Var; shape: 2, 19; dtype: torch.int64; device: cuda, name: tokenizer device attention_mask; observed: owner: jittor.Var; shape: 2, 19; dtype: torch.int64; device: cuda, name: token consumer output; observed: owner: jittor.Var; shape: 2; dtype: torch.int64; device: cuda, name: pydub version; observed: '0.25.1', name: verified codec toolchain files; observed: 2, name: ffmpeg version; observed: 'ffmpeg version 8.1.1 Copyright (c) 2000-2026 the FFmpeg developers', name: ffprobe version; observed: 'ffprobe version 8.1.1 Copyright (c) 2007-2026 the FFmpeg developers', name: AMR original sampling rate; observed: 8000, name: AMR channel count; observed: 1, name: decoded audio shape; observed: [69759, 1], name: decoded audio dtype; observed: 'float32', name: complete decoded audio; observed: 'e7653648629b29345e5fa82642aaf10f8bc9b53ff186fe51cc2b0ec6dec92101', name: audio consumer input; observed: owner: jittor.Var; shape: 69759, 1; dtype: torch.float32; device: cuda, name: audio consumer output; observed: owner: jittor.Var; shape: 69759, 1; dtype: torch.float32; device: cuda, name: audio consumer loss; observed: owner: jittor.Var; shape: —; dtype: torch.float32; device: cuda, name: audio consumer input gradient; observed: owner: jittor.Var; shape: 69759, 1; dtype: torch.float32; device: cuda, name: format consumer parameter count; observed: 0, name: verified codec toolchain files; observed: 2; notes: —; optional_dependencies: transformers: 5.9.0; pydub: unknown; reported: workflow: with_format torch/numpy/pandas/arrow, set_format, tabular map, actual BERT tokenizer with_transform and complete AMR decode/resample/normalization with set_transform; tokenizer: checkpoint: bert-base-uncased; revision: 86b5e0934494bd15c9632b12f734a8a67f723594; amr: file: sample2.amr; url: https://samples.ffmpeg.org/A-codecs/amr/sample2.amr; sha256: 04988cb21a65d42857747e3d3c770da57d3319e9da34e3e2d57db015014ad4e9; md5: 6f3bfa873b64dc0f3988d00883b4f9d7; sampling_rate: 16000; original_sampling_rate: 8000; channels: 1; output_shape: 69759, 1; decoded_sha256: e7653648629b29345e5fa82642aaf10f8bc9b53ff186fe51cc2b0ec6dec92101; codec_versions: ffmpeg: ffmpeg version 8.1.1 Copyright (c) 2000-2026 the FFmpeg developers; ffprobe: ffprobe version 8.1.1 Copyright (c) 2007-2026 the FFmpeg developers; gradient_scope: all audio consumer input gradients; integer tokens and host codec not differentiated; atol: 1e-06; rtol: 1e-06 |
| upstream | version: 5.0.1; wheel_sha256: 9fbf73688f8c18f7529b4fe592abd04015f81d1e58001e4bac73ffb2b39d7cc4; payload_sha256: e39a9a423532ef288081c353ce8d06d996be03aaa1afb98686f8f7e726128dbb |
| setup_results |  |
| command | tools/run_guide_tasks.py --backend jittor --task 'docs/source/process.mdx#format' --device cuda --asset-root assets --optional-path format-overlay --optional-path candidate-overlay --evidence process-format-cuda-candidate.json |
| error | — |
| validation_source | schema_version: 2; commit: e91565d367b523f74c0d10b89907d5a7916095ae; files: support/format-profile.json: 3ad083d62e5a42f0f8269471749ba5095ff34ee594fc01e9961e2262417ea926; tools/_runtime.py: c107887084d2167edffd2d7256d880e0968402dcbdddcec4890e7917fdb9a7ef; tools/compare_guide_arrays.py: 735a1f556ee68cbabc4baf25b6d90d79241d58896b84111a237a458a6067d6c6; tools/guide_protocols.py: 77d19408ed8a3613cd8a21275d4a71817f3bd517aaf38f93791c4fa0e9e37ce8; tools/provenance.py: b4117b103394c7effdfbb46dcf1cf616da24f516ba907aae25436b8299c89aec; tools/run_guide_tasks.py: 6f7e733dff12db600e3a683af51fa33d7d10dd276ffa7df5c372b9c302140f48; tools/scenarios/__init__.py: 8a1e73162778c4e34812a22e634155482bf8da9f66da8b6d0d79023d0429a707; tools/scenarios/process.py: f8965b42b810f37f16721fcb2a3510082089a425b50c18e432e4e41d9c900fd0 |
| execution_environment | CUDA_VISIBLE_DEVICES: GPU-318f7ff5-3b0a-a59b-7fbf-ef3694ad7361; CUDA_LAUNCH_BLOCKING: —; JT_BACKEND: —; nvcc_path: — |
| arrays | path: process-format-cuda-candidate.npz; sha256: 061aa94ac690a7dfa6e566f221fcd23e12f29e9437ffd7f3a87f536e4647349d; entries: torch_single: shape: 3; dtype: int64; torch_batch: shape: 2, 3; dtype: int64; torch_set: shape: 3; dtype: int64; numpy_tokens: shape: 2, 3; dtype: int64; pandas_tokens: shape: 2, 3; dtype: int64; arrow_tokens: shape: 2, 3; dtype: int64; tokenizer_cpu_input_ids: shape: 2, 19; dtype: int64; tokenizer_cpu_token_type_ids: shape: 2, 19; dtype: int64; tokenizer_cpu_attention_mask: shape: 2, 19; dtype: int64; tokenizer_device_input_ids: shape: 2, 19; dtype: int64; tokenizer_device_token_type_ids: shape: 2, 19; dtype: int64; tokenizer_device_attention_mask: shape: 2, 19; dtype: int64; token_consumer: shape: 2; dtype: int64; audio_cpu_samples: shape: 69759, 1; dtype: float32; audio_device_samples: shape: 69759, 1; dtype: float32; audio_consumer_output: shape: 69759, 1; dtype: float32; audio_consumer_loss: shape: —; dtype: float32; audio_consumer_input_gradient: shape: 69759, 1; dtype: float32 |
| comparison | path: process-format-cuda-compare.json; sha256: be173b27e24e0440874caf994e2676c49376601129d550113b1f3267a4819870; scope: Complete selected torch/numpy/pandas/arrow formatting, actual pinned BERT tokenizer with_transform, complete AMR decode/resample/normalization via set_transform, explicit device inputs and consumers, and all floating audio consumer input gradients. Integer token IDs and the host codec have no differentiation claim; no trainable parameters.; atol: 1e-06; rtol: 1e-06 |

Original selected nodes:


<a id="execution-guide-docs-source-use-with-pytorch-mdx-cuda"></a>

### guide-docs-source-use-with-pytorch-mdx-cuda

| Field | Recorded value |
|---|---|
| backend | jittor |
| device | cuda |
| hardware | NVIDIA GeForce RTX 4090 |
| exit_code | 0 |
| collected_nodes | 0 |
| call_results |  |
| versions |  |
| upstream_commit | 921c2a7c0c9494e86fd145e03f68d12fa4ef90a2 |
| framework_source_commit | 6af550ad8b49b3eb3cba6747bb12b1f72b2c1270 |
| fallback_before | 0 |
| fallback_after | 0 |
| placement_scope | Tensor ownership and explicit per-boundary placement asserted; host preprocessing stays on CPU and consumer tensors use the declared device |
| scope | — |
| selection | input: documented representative configuration |
| assertions | checks: name: explicit row; observed: owner: jittor.Var; shape: 2; dtype: torch.int64; device: cuda, name: explicit batch; observed: owner: jittor.Var; shape: 2, 2; dtype: torch.int64; device: cuda, name: fixed nd array; observed: owner: jittor.Var; shape: 2, 2; dtype: torch.int64; device: cpu, name: ragged 0 0; observed: owner: jittor.Var; shape: 2; dtype: torch.int64; device: cpu, name: ragged 0 1; observed: owner: jittor.Var; shape: 1; dtype: torch.int64; device: cpu, name: ragged 1 0; observed: owner: jittor.Var; shape: 3; dtype: torch.int64; device: cpu, name: ragged 1 1; observed: owner: jittor.Var; shape: 2; dtype: torch.int64; device: cpu, name: Array2D batch; observed: owner: jittor.Var; shape: 2, 2, 2; dtype: torch.int64; device: cpu, name: class label tensor; observed: owner: jittor.Var; shape: 3; dtype: torch.int64; device: cpu, name: decoded image tensor; observed: owner: jittor.Var; shape: 3, 12, 16; dtype: torch.uint8; device: cpu, name: dataloader batches; observed: 4, name: loader host input; observed: owner: jittor.Var; shape: 16; dtype: torch.float32; device: cpu, name: loader device input; observed: owner: jittor.Var; shape: 16; dtype: torch.float32; device: cuda, name: loader host labels; observed: owner: jittor.Var; shape: 16; dtype: torch.int64; device: cpu, name: loader device labels; observed: owner: jittor.Var; shape: 16; dtype: torch.float32; device: cuda, name: loader output; observed: owner: jittor.Var; shape: 16; dtype: torch.float32; device: cuda, name: loader loss; observed: owner: jittor.Var; shape: —; dtype: torch.float32; device: cuda, name: loader input gradient; observed: owner: jittor.Var; shape: 16; dtype: torch.float32; device: cuda, name: compat worker process count; observed: 1, name: compat formatted pipeline runs on the main thread; observed: True, name: workers host input; observed: owner: jittor.Var; shape: 10000; dtype: torch.int64; device: cpu, name: workers device input; observed: owner: jittor.Var; shape: 10000; dtype: torch.float32; device: cuda, name: workers output; observed: owner: jittor.Var; shape: 10000; dtype: torch.float32; device: cuda, name: workers loss; observed: owner: jittor.Var; shape: —; dtype: torch.float32; device: cuda, name: workers input gradient; observed: owner: jittor.Var; shape: 10000; dtype: torch.float32; device: cuda, name: stream host input; observed: owner: jittor.Var; shape: 128; dtype: torch.int64; device: cpu, name: stream device input; observed: owner: jittor.Var; shape: 128; dtype: torch.float32; device: cuda, name: stream output; observed: owner: jittor.Var; shape: 128; dtype: torch.float32; device: cuda, name: stream loss; observed: owner: jittor.Var; shape: —; dtype: torch.float32; device: cuda, name: stream input gradient; observed: owner: jittor.Var; shape: 128; dtype: torch.float32; device: cuda, name: split size 0; observed: 5, name: split size 1; observed: 5, name: stateful loader probe batch size; observed: 2, name: interop consumer parameter count; observed: 0; notes: Official PyTorch workers are processes. The current formatted compat pipeline creates Jittor Vars and disables background workers, fetching serially on the main thread. Full data parity does not establish process-worker equivalence., Rank 0/1 partition APIs are evaluated in one host process; this is not distributed CUDA training.; optional_dependencies: ; reported: workflow: Torch formats, all selected loader data, explicit consumers and fresh-process continuation; workers: parent_pid: 3978945; parent_thread: 23404653270848; workers: id: —; pid: 3978945; thread: 23404653270848; rows: 10000; batches: 313; requested_workers: 2; implementation: serial-main-thread; stateful_loader: kind: jittor.compat.torch; source: jittor/compat/torch/installers/data.py; source_sha256: f9af6806451db42b0925f6e060f928802cebb64d23f6941ecaa3d71f82679b47; functional: True; resume: parent_pid: 3978945; children: backend: jittor; device: cuda; hardware: NVIDIA GeForce RTX 4090; python: 3.11.18; device_acceptance: True; framework_payload_sha256: 81756a8002dcd79b409053fba5024ece949e575d53d31cd41f2a05f8282cd0ab; fallback_before: 0; tensor_owner: jittor.Var; framework_commit: 6af550ad8b49b3eb3cba6747bb12b1f72b2c1270; probe: device: cuda; tensor_owner: jittor.Var; sum: 3; fallback_after: 0; kind: fresh-process-dataloader-resume; outcome: passed; phase: checkpoint; pid: 3979357; snapshot_sha256: c6b3f08683936d7f2eb067e088c4b23e5835015a438984678f4c59da34b438a4; stateful_loader: kind: jittor.compat.torch; source: jittor/compat/torch/installers/data.py; source_sha256: f9af6806451db42b0925f6e060f928802cebb64d23f6941ecaa3d71f82679b47; validation_source: commit: e91565d367b523f74c0d10b89907d5a7916095ae; files: support/pytorch-profile.json: b84bf1b397b14840313a591547328fd792d0d4905a2a4a061df3513c2f7aea22; tools/_runtime.py: c107887084d2167edffd2d7256d880e0968402dcbdddcec4890e7917fdb9a7ef; tools/compare_guide_arrays.py: 735a1f556ee68cbabc4baf25b6d90d79241d58896b84111a237a458a6067d6c6; tools/guide_protocols.py: 77d19408ed8a3613cd8a21275d4a71817f3bd517aaf38f93791c4fa0e9e37ce8; tools/provenance.py: b4117b103394c7effdfbb46dcf1cf616da24f516ba907aae25436b8299c89aec; tools/run_dataloader_resume.py: 70422d702905f4375615559a089801dc290222677eba34562c992bcff3c20ef1; tools/run_guide_tasks.py: 6f7e733dff12db600e3a683af51fa33d7d10dd276ffa7df5c372b9c302140f48; tools/scenarios/__init__.py: 8a1e73162778c4e34812a22e634155482bf8da9f66da8b6d0d79023d0429a707; tools/scenarios/pytorch.py: a2b2eb7711beb6d72fd68c6b2a4fe8083ebf74bac9a4ccee282434b590dd4788; arrays: path: checkpoint.npz; sha256: 3c5ea997e858accfb2f2b2d5ff73c4ffd83669724b53a5653c4bf614450e6f5b; checks: name: future host input; observed: owner: jittor.Var; shape: 40; dtype: torch.int64; device: cpu, name: future device input; observed: owner: jittor.Var; shape: 40; dtype: torch.float32; device: cuda, name: future output; observed: owner: jittor.Var; shape: 40; dtype: torch.float32; device: cuda, name: future loss; observed: owner: jittor.Var; shape: —; dtype: torch.float32; device: cuda, name: future input gradient; observed: owner: jittor.Var; shape: 40; dtype: torch.float32; device: cuda; consumed_rows: 24; remaining_rows: 40; execution_environment: CUDA_VISIBLE_DEVICES: GPU-318f7ff5-3b0a-a59b-7fbf-ef3694ad7361; CUDA_LAUNCH_BLOCKING: —; record_path: checkpoint.json; record_sha256: 4db77bb89858556fc468db92bf8e9cb2f39fc4b4b8728a3732be5b47d0a66190, backend: jittor; device: cuda; hardware: NVIDIA GeForce RTX 4090; python: 3.11.18; device_acceptance: True; framework_payload_sha256: 81756a8002dcd79b409053fba5024ece949e575d53d31cd41f2a05f8282cd0ab; fallback_before: 0; tensor_owner: jittor.Var; framework_commit: 6af550ad8b49b3eb3cba6747bb12b1f72b2c1270; probe: device: cuda; tensor_owner: jittor.Var; sum: 3; fallback_after: 0; kind: fresh-process-dataloader-resume; outcome: passed; phase: resume; pid: 3979397; snapshot_sha256: c6b3f08683936d7f2eb067e088c4b23e5835015a438984678f4c59da34b438a4; stateful_loader: kind: jittor.compat.torch; source: jittor/compat/torch/installers/data.py; source_sha256: f9af6806451db42b0925f6e060f928802cebb64d23f6941ecaa3d71f82679b47; validation_source: commit: e91565d367b523f74c0d10b89907d5a7916095ae; files: support/pytorch-profile.json: b84bf1b397b14840313a591547328fd792d0d4905a2a4a061df3513c2f7aea22; tools/_runtime.py: c107887084d2167edffd2d7256d880e0968402dcbdddcec4890e7917fdb9a7ef; tools/compare_guide_arrays.py: 735a1f556ee68cbabc4baf25b6d90d79241d58896b84111a237a458a6067d6c6; tools/guide_protocols.py: 77d19408ed8a3613cd8a21275d4a71817f3bd517aaf38f93791c4fa0e9e37ce8; tools/provenance.py: b4117b103394c7effdfbb46dcf1cf616da24f516ba907aae25436b8299c89aec; tools/run_dataloader_resume.py: 70422d702905f4375615559a089801dc290222677eba34562c992bcff3c20ef1; tools/run_guide_tasks.py: 6f7e733dff12db600e3a683af51fa33d7d10dd276ffa7df5c372b9c302140f48; tools/scenarios/__init__.py: 8a1e73162778c4e34812a22e634155482bf8da9f66da8b6d0d79023d0429a707; tools/scenarios/pytorch.py: a2b2eb7711beb6d72fd68c6b2a4fe8083ebf74bac9a4ccee282434b590dd4788; arrays: path: resume.npz; sha256: 3c5ea997e858accfb2f2b2d5ff73c4ffd83669724b53a5653c4bf614450e6f5b; checks: name: future host input; observed: owner: jittor.Var; shape: 40; dtype: torch.int64; device: cpu, name: future device input; observed: owner: jittor.Var; shape: 40; dtype: torch.float32; device: cuda, name: future output; observed: owner: jittor.Var; shape: 40; dtype: torch.float32; device: cuda, name: future loss; observed: owner: jittor.Var; shape: —; dtype: torch.float32; device: cuda, name: future input gradient; observed: owner: jittor.Var; shape: 40; dtype: torch.float32; device: cuda; consumed_rows: 24; remaining_rows: 40; execution_environment: CUDA_VISIBLE_DEVICES: GPU-318f7ff5-3b0a-a59b-7fbf-ef3694ad7361; CUDA_LAUNCH_BLOCKING: —; record_path: resume.json; record_sha256: 5d368a8ddfd7db62edf5dd7b9b02879f9e8bc74906e693c8b99b6af908b7436c; checkpoint_after_batches: 3; consumed_rows: 24; remaining_rows: 40; within_runtime_complete_future_exact: True |
| upstream | version: 5.0.1; wheel_sha256: 9fbf73688f8c18f7529b4fe592abd04015f81d1e58001e4bac73ffb2b39d7cc4; payload_sha256: e39a9a423532ef288081c353ce8d06d996be03aaa1afb98686f8f7e726128dbb |
| setup_results |  |
| command | tools/run_guide_tasks.py --backend jittor --task docs/source/use_with_pytorch.mdx --device cuda --evidence use-with-pytorch-cuda-candidate.json |
| error | — |
| validation_source | schema_version: 2; commit: e91565d367b523f74c0d10b89907d5a7916095ae; files: support/pytorch-profile.json: b84bf1b397b14840313a591547328fd792d0d4905a2a4a061df3513c2f7aea22; tools/_runtime.py: c107887084d2167edffd2d7256d880e0968402dcbdddcec4890e7917fdb9a7ef; tools/compare_guide_arrays.py: 735a1f556ee68cbabc4baf25b6d90d79241d58896b84111a237a458a6067d6c6; tools/guide_protocols.py: 77d19408ed8a3613cd8a21275d4a71817f3bd517aaf38f93791c4fa0e9e37ce8; tools/provenance.py: b4117b103394c7effdfbb46dcf1cf616da24f516ba907aae25436b8299c89aec; tools/run_dataloader_resume.py: 70422d702905f4375615559a089801dc290222677eba34562c992bcff3c20ef1; tools/run_guide_tasks.py: 6f7e733dff12db600e3a683af51fa33d7d10dd276ffa7df5c372b9c302140f48; tools/scenarios/__init__.py: 8a1e73162778c4e34812a22e634155482bf8da9f66da8b6d0d79023d0429a707; tools/scenarios/pytorch.py: a2b2eb7711beb6d72fd68c6b2a4fe8083ebf74bac9a4ccee282434b590dd4788 |
| execution_environment | CUDA_VISIBLE_DEVICES: GPU-318f7ff5-3b0a-a59b-7fbf-ef3694ad7361; CUDA_LAUNCH_BLOCKING: —; JT_BACKEND: —; nvcc_path: — |
| arrays | path: use-with-pytorch-cuda-candidate.npz; sha256: 55784b55b8bc90115a9b1c881d2ad8e759c14c3e7059dca81c59bab57dc3f935; entries: format_row: shape: 2; dtype: int64; format_batch: shape: 2, 2; dtype: int64; fixed: shape: 2, 2, 2; dtype: int64; ragged_0_0: shape: 2; dtype: int64; ragged_0_1: shape: 1; dtype: int64; ragged_1_0: shape: 3; dtype: int64; ragged_1_1: shape: 2; dtype: int64; array2d: shape: 2, 2, 2; dtype: int64; class_labels: shape: 3; dtype: int64; images: shape: 2, 3, 12, 16; dtype: uint8; loader_host: shape: 16; dtype: float32; loader_input: shape: 16; dtype: float32; loader_labels: shape: 16; dtype: int64; loader_output: shape: 16; dtype: float32; loader_loss: shape: —; dtype: float32; loader_gradient: shape: 16; dtype: float32; workers_host: shape: 10000; dtype: int64; workers_input: shape: 10000; dtype: float32; workers_output: shape: 10000; dtype: float32; workers_loss: shape: —; dtype: float32; workers_gradient: shape: 10000; dtype: float32; stream_host: shape: 128; dtype: int64; stream_input: shape: 128; dtype: float32; stream_output: shape: 128; dtype: float32; stream_loss: shape: —; dtype: float32; stream_gradient: shape: 128; dtype: float32; split_rank_0: shape: 5; dtype: int64; split_rank_1: shape: 5; dtype: int64; resume_reference_future_host: shape: 40; dtype: int64; resume_restarted_future_host: shape: 40; dtype: int64; resume_reference_future_input: shape: 40; dtype: float32; resume_restarted_future_input: shape: 40; dtype: float32; resume_reference_future_output: shape: 40; dtype: float32; resume_restarted_future_output: shape: 40; dtype: float32; resume_reference_future_loss: shape: —; dtype: float32; resume_restarted_future_loss: shape: —; dtype: float32; resume_reference_future_gradient: shape: 40; dtype: float32; resume_restarted_future_gradient: shape: 40; dtype: float32 |
| comparison | path: use-with-pytorch-cuda-compare.json; sha256: dc691a5cf9d07d1ad57389be69a21c3fca3492a810b525739e05694a2b195a6c; scope: Complete selected torch formats, all 16 paired loader rows, 10000 disk-worker rows, 128 iterable rows, host rank partition values, explicit device consumers and all input gradients. Fresh-process StatefulDataLoader continuation after 24/64 rows with num_workers=0. Compat formatted worker fetching runs serially on the main thread and does not establish official process-worker equivalence; no distributed training, performance, Hub upload or remote-stream claim.; atol: 1e-06; rtol: 1e-06 |

Original selected nodes:


<a id="execution-guide-docs-source-stream-mdx-convert-from-a-dataset-cuda"></a>

### guide-docs-source-stream-mdx-convert-from-a-dataset-cuda

| Field | Recorded value |
|---|---|
| backend | jittor |
| device | cuda |
| hardware | NVIDIA GeForce RTX 4090 |
| exit_code | 0 |
| collected_nodes | 0 |
| call_results |  |
| versions |  |
| upstream_commit | 921c2a7c0c9494e86fd145e03f68d12fa4ef90a2 |
| framework_source_commit | 6af550ad8b49b3eb3cba6747bb12b1f72b2c1270 |
| fallback_before | 0 |
| fallback_after | 0 |
| placement_scope | Tensor ownership and explicit per-boundary placement asserted; host preprocessing stays on CPU and consumer tensors use the declared device |
| scope | — |
| selection | input: documented representative configuration |
| assertions | checks: name: converted rows; observed: [0, 1, 2], name: num_shards; observed: 4, name: shuffled take rows; observed: 4, name: shuffled rows are distinct; observed: 4, name: shuffled values stay in range; observed: True, name: dataloader batch count; observed: 4, name: dataloader first batch; observed: owner: jittor.Var; shape: 2; dtype: torch.int64; device: cpu, name: dataloader complete sorted rows; observed: [0, 1, 2, 3, 4, 5, 6, 7], name: stream convert host input; observed: owner: jittor.Var; shape: 8; dtype: torch.int64; device: cpu, name: stream convert consumer input; observed: owner: jittor.Var; shape: 8; dtype: torch.float32; device: cuda, name: stream convert consumer output; observed: owner: jittor.Var; shape: 8; dtype: torch.float32; device: cuda, name: stream convert consumer loss; observed: owner: jittor.Var; shape: —; dtype: torch.float32; device: cuda, name: stream convert consumer input gradient; observed: owner: jittor.Var; shape: 8; dtype: torch.float32; device: cuda, name: stream convert consumer parameter count; observed: 0, name: streaming hub row fields; observed: ['date', 'id', 'package_name', 'review', 'star', 'version_id']; notes: guide streams ethz/food101; a small public Hub repository is used instead, real 64-shard ethz/food101 process-worker streaming is validated separately under docs/stream-validation.md; optional_dependencies: ; reported: workflow: Dataset.to_iterable_dataset, shard+shuffle, DataLoader, explicit device consumer/gradient, load_dataset(streaming=True); atol: 1e-06; rtol: 1e-06 |
| upstream | version: 5.0.1; wheel_sha256: 9fbf73688f8c18f7529b4fe592abd04015f81d1e58001e4bac73ffb2b39d7cc4; payload_sha256: e39a9a423532ef288081c353ce8d06d996be03aaa1afb98686f8f7e726128dbb |
| setup_results |  |
| command | tools/run_guide_tasks.py --backend jittor --task 'docs/source/stream.mdx#convert-from-a-dataset' --device cuda --evidence stream-convert-cuda-candidate.json |
| error | — |
| validation_source | schema_version: 2; commit: e91565d367b523f74c0d10b89907d5a7916095ae; files: tools/_runtime.py: c107887084d2167edffd2d7256d880e0968402dcbdddcec4890e7917fdb9a7ef; tools/compare_guide_arrays.py: 735a1f556ee68cbabc4baf25b6d90d79241d58896b84111a237a458a6067d6c6; tools/guide_protocols.py: 77d19408ed8a3613cd8a21275d4a71817f3bd517aaf38f93791c4fa0e9e37ce8; tools/provenance.py: b4117b103394c7effdfbb46dcf1cf616da24f516ba907aae25436b8299c89aec; tools/run_guide_tasks.py: 6f7e733dff12db600e3a683af51fa33d7d10dd276ffa7df5c372b9c302140f48; tools/scenarios/__init__.py: 8a1e73162778c4e34812a22e634155482bf8da9f66da8b6d0d79023d0429a707; tools/scenarios/stream.py: ebb2cec762b14d789201731cf4130ba479e33fa87299ace22d3175f76409e247 |
| execution_environment | CUDA_VISIBLE_DEVICES: GPU-4a6d920e-bafd-0fc6-1a8c-479d6bef6d74; CUDA_LAUNCH_BLOCKING: —; JT_BACKEND: —; nvcc_path: — |
| arrays | path: stream-convert-cuda-candidate.npz; sha256: f8e59b1d465d5c2ff479c3270e608f5efdd8b26b9d18506b058a22863411b7d4; entries: converted_rows: shape: 3; dtype: int64; loader_host: shape: 8; dtype: int64; consumer_input: shape: 8; dtype: float32; consumer_output: shape: 8; dtype: float32; consumer_loss: shape: —; dtype: float32; consumer_input_gradient: shape: 8; dtype: float32 |
| comparison | path: stream-convert-cuda-compare.json; sha256: 37f9e5352942b7d4c9bfbde2313c6a82ba0f3b2f34f997001dd5fb59ac81d02d; scope: to_iterable_dataset conversion, 4-shard shuffle, DataLoader host batching, explicit device consumer output/loss and input gradient, and small public Hub streaming; 64-shard Food101 process-worker streaming is validated separately under docs/stream-validation.md.; atol: 1e-06; rtol: 1e-06 |

Original selected nodes:


<a id="execution-guide-docs-source-stream-mdx-stream-in-a-training-loop-cuda"></a>

### guide-docs-source-stream-mdx-stream-in-a-training-loop-cuda

| Field | Recorded value |
|---|---|
| backend | jittor |
| device | cuda |
| hardware | NVIDIA GeForce RTX 4090 |
| exit_code | 0 |
| collected_nodes | 0 |
| call_results |  |
| versions |  |
| upstream_commit | 921c2a7c0c9494e86fd145e03f68d12fa4ef90a2 |
| framework_source_commit | 6af550ad8b49b3eb3cba6747bb12b1f72b2c1270 |
| fallback_before | 0 |
| fallback_after | 0 |
| placement_scope | Tensor ownership and explicit per-boundary placement asserted; host preprocessing stays on CPU and consumer tensors use the declared device |
| scope | — |
| selection | input: documented representative configuration |
| assertions | checks: name: checkpoint prefix; observed: [0, 1, 2], name: resume suffix; observed: [3, 4, 5], name: training batch count; observed: 4, name: training first batch; observed: owner: jittor.Var; shape: 2; dtype: torch.int64; device: cpu, name: training host input; observed: owner: jittor.Var; shape: 8; dtype: torch.int64; device: cpu, name: training consumer input; observed: owner: jittor.Var; shape: 8; dtype: torch.float32; device: cuda, name: training consumer output; observed: owner: jittor.Var; shape: 8; dtype: torch.float32; device: cuda, name: training consumer loss; observed: owner: jittor.Var; shape: —; dtype: torch.float32; device: cuda, name: training consumer input gradient; observed: owner: jittor.Var; shape: 8; dtype: torch.float32; device: cuda, name: epoch 0 rows; observed: 3, name: epoch 1 rows; observed: 3, name: stateful dataloader prefix; observed: [0, 1, 2, 3], name: stateful dataloader resume suffix; observed: [4, 5, 6, 7], name: stream training consumer parameter count; observed: 0; notes: the guide's distilbert masked-LM training step is not exercised: transformers/model weights are outside this data-workflow fixture, StatefulDataLoader continuation is exercised with num_workers=0 rather than num_workers=4; optional_dependencies: ; reported: workflow: IterableDataset state_dict checkpoint/resume, shuffle+set_epoch, torch DataLoader device consumer/gradient, StatefulDataLoader resume; stateful_dataloader: functional: True; state_keys: batches_yielded, dataset_state, has_dataset_state, in_epoch, items_yielded, kind, version; atol: 1e-06; rtol: 1e-06 |
| upstream | version: 5.0.1; wheel_sha256: 9fbf73688f8c18f7529b4fe592abd04015f81d1e58001e4bac73ffb2b39d7cc4; payload_sha256: e39a9a423532ef288081c353ce8d06d996be03aaa1afb98686f8f7e726128dbb |
| setup_results |  |
| command | tools/run_guide_tasks.py --backend jittor --task 'docs/source/stream.mdx#stream-in-a-training-loop' --device cuda --evidence stream-train-cuda-candidate.json |
| error | — |
| validation_source | schema_version: 2; commit: e91565d367b523f74c0d10b89907d5a7916095ae; files: tools/_runtime.py: c107887084d2167edffd2d7256d880e0968402dcbdddcec4890e7917fdb9a7ef; tools/compare_guide_arrays.py: 735a1f556ee68cbabc4baf25b6d90d79241d58896b84111a237a458a6067d6c6; tools/guide_protocols.py: 77d19408ed8a3613cd8a21275d4a71817f3bd517aaf38f93791c4fa0e9e37ce8; tools/provenance.py: b4117b103394c7effdfbb46dcf1cf616da24f516ba907aae25436b8299c89aec; tools/run_guide_tasks.py: 6f7e733dff12db600e3a683af51fa33d7d10dd276ffa7df5c372b9c302140f48; tools/scenarios/__init__.py: 8a1e73162778c4e34812a22e634155482bf8da9f66da8b6d0d79023d0429a707; tools/scenarios/stream.py: ebb2cec762b14d789201731cf4130ba479e33fa87299ace22d3175f76409e247 |
| execution_environment | CUDA_VISIBLE_DEVICES: GPU-4a6d920e-bafd-0fc6-1a8c-479d6bef6d74; CUDA_LAUNCH_BLOCKING: —; JT_BACKEND: —; nvcc_path: — |
| arrays | path: stream-train-cuda-candidate.npz; sha256: 4a572a61e2050866a172ff0bf65bd1391b7714a0269be715924571807a42e49b; entries: checkpoint_prefix: shape: 3; dtype: int64; resume_suffix: shape: 3; dtype: int64; loop_host: shape: 8; dtype: int64; consumer_input: shape: 8; dtype: float32; consumer_output: shape: 8; dtype: float32; consumer_loss: shape: —; dtype: float32; consumer_input_gradient: shape: 8; dtype: float32; stateful_prefix: shape: 4; dtype: int64; stateful_suffix: shape: 4; dtype: int64 |
| comparison | path: stream-train-cuda-compare.json; sha256: 4d169dc5af84b0ed70e79333aacc32f7f52f1264c7c9803df546d9949a5b142a; scope: IterableDataset state_dict checkpoint/resume, shuffle+set_epoch, torch DataLoader host batching, explicit device consumer output/loss and input gradient, and StatefulDataLoader num_workers=0 resume; distilbert masked-LM training and num_workers=4 streaming are not exercised.; atol: 1e-06; rtol: 1e-06 |

Original selected nodes:


<a id="execution-guide-docs-source-nifti-dataset-mdx-cuda"></a>

### guide-docs-source-nifti-dataset-mdx-cuda

| Field | Recorded value |
|---|---|
| backend | jittor |
| device | cuda |
| hardware | NVIDIA GeForce RTX 4090 |
| exit_code | 0 |
| collected_nodes | 0 |
| call_results |  |
| versions |  |
| upstream_commit | 921c2a7c0c9494e86fd145e03f68d12fa4ef90a2 |
| framework_source_commit | 6af550ad8b49b3eb3cba6747bb12b1f72b2c1270 |
| fallback_before | 0 |
| fallback_after | 0 |
| placement_scope | Tensor ownership and explicit per-boundary placement asserted; host preprocessing stays on CPU and consumer tensors use the declared device |
| scope | — |
| selection | input: documented representative configuration |
| assertions | checks: name: nifti image owner; observed: True, name: nifti image shape; observed: (32, 32, 32), name: nifti first voxel; observed: 1.0, name: nifti second voxel; observed: 2.0, name: nifti decode=False path matches; observed: True, name: nifti decode=False filename; observed: 'scan_001.nii.gz', name: nifti decode=False bytes; observed: None, name: nifti folder splits; observed: ['test', 'train', 'validation'], name: nifti folder rows; observed: {'train': '2', 'validation': '1', 'test': '1'}, name: nifti folder columns; observed: ['nifti', 'patient_id', 'age', 'diagnosis'], name: nifti folder patient; observed: 'P001', name: nifti folder image owner; observed: True, name: nifti folder image shape; observed: (8, 8, 8), name: nifti torch tensor; observed: owner: jittor.Var; shape: 32, 32, 32; dtype: torch.float64; device: cuda, name: nifti consumer input; observed: owner: jittor.Var; shape: 32, 32, 32; dtype: torch.float32; device: cuda, name: nifti consumer output; observed: owner: jittor.Var; shape: 32, 32, 32; dtype: torch.float32; device: cuda, name: nifti consumer loss; observed: owner: jittor.Var; shape: —; dtype: torch.float32; device: cuda, name: nifti consumer input gradient; observed: owner: jittor.Var; shape: 32, 32, 32; dtype: torch.float32; device: cuda, name: nifti consumer parameter count; observed: 0, name: nifti slices plotted; observed: 3, name: nifti slice figure written; observed: True; notes: push_to_hub/loading a personal Hub NIfTI repository is not exercised: it needs an authenticated Hub write token; optional_dependencies: nibabel: 5.4.2; reported: workflow: Dataset.cast_column(Nifti) decode/decode=False, NiftiFolder train/validation/test metadata, set_transform to torch tensors, slice plotting |
| upstream | version: 5.0.1; wheel_sha256: 9fbf73688f8c18f7529b4fe592abd04015f81d1e58001e4bac73ffb2b39d7cc4; payload_sha256: e39a9a423532ef288081c353ce8d06d996be03aaa1afb98686f8f7e726128dbb |
| setup_results |  |
| command | tools/run_guide_tasks.py --backend jittor --task docs/source/nifti_dataset.mdx --device cuda --optional-path candidate-overlay --evidence nifti-dataset-cuda-candidate.json |
| error | — |
| validation_source | schema_version: 2; commit: e91565d367b523f74c0d10b89907d5a7916095ae; files: tools/_runtime.py: c107887084d2167edffd2d7256d880e0968402dcbdddcec4890e7917fdb9a7ef; tools/compare_guide_arrays.py: 735a1f556ee68cbabc4baf25b6d90d79241d58896b84111a237a458a6067d6c6; tools/guide_protocols.py: 77d19408ed8a3613cd8a21275d4a71817f3bd517aaf38f93791c4fa0e9e37ce8; tools/provenance.py: b4117b103394c7effdfbb46dcf1cf616da24f516ba907aae25436b8299c89aec; tools/run_guide_tasks.py: 6f7e733dff12db600e3a683af51fa33d7d10dd276ffa7df5c372b9c302140f48; tools/scenarios/__init__.py: 8a1e73162778c4e34812a22e634155482bf8da9f66da8b6d0d79023d0429a707; tools/scenarios/applications.py: 25555cca216b164ba39f5c8509c9840cb7f6015823027fb5bef43a99c82ec27a |
| execution_environment | CUDA_VISIBLE_DEVICES: GPU-318f7ff5-3b0a-a59b-7fbf-ef3694ad7361; CUDA_LAUNCH_BLOCKING: —; JT_BACKEND: —; nvcc_path: — |
| arrays | path: nifti-dataset-cuda-candidate.npz; sha256: 7440be5f3569094b97f2f4bd0be4384b35b5879560e4ac8222ed251c2069f228; entries: nifti_host: shape: 32, 32, 32; dtype: float64; nifti_torch: shape: 32, 32, 32; dtype: float64; consumer_input: shape: 32, 32, 32; dtype: float32; consumer_output: shape: 32, 32, 32; dtype: float32; consumer_loss: shape: —; dtype: float32; consumer_input_gradient: shape: 32, 32, 32; dtype: float32 |
| comparison | path: nifti-dataset-cuda-compare.json; sha256: e715a219ea2e88edf25a12afd6fd258e49682409f0692e0997ed8393d7bae905; scope: Complete 32x32x32 NIfTI decode, NiftiFolder metadata, set_transform torch tensor, explicit device consumer output/loss and input gradient, and matplotlib slice plotting; no Hub upload claim.; atol: 1e-06; rtol: 1e-06 |

Original selected nodes:


<a id="execution-guide-docs-source-nlp-load-mdx-cpu"></a>

### guide-docs-source-nlp-load-mdx-cpu

| Field | Recorded value |
|---|---|
| backend | jittor |
| device | cpu |
| hardware | Intel(R) Xeon(R) Gold 6348 CPU @ 2.60GHz |
| exit_code | 0 |
| collected_nodes | 0 |
| call_results |  |
| versions |  |
| upstream_commit | 921c2a7c0c9494e86fd145e03f68d12fa4ef90a2 |
| framework_source_commit | e9f936937565ecf5608eabaa86b82f91385fcd60 |
| fallback_before | 0 |
| fallback_after | — |
| placement_scope | Jittor Var ownership and declared device asserted for every tensor value; remaining steps are host data operations |
| scope | — |
| selection | input: documented representative configuration |
| assertions | checks: name: splits; observed: ['test', 'train'], name: train lines; observed: Column(['line one', 'line two', 'line three']), name: test lines; observed: Column(['test line']), name: data_dir rows; observed: 3, name: data_dir splits; observed: ['train'], name: paragraph rows; observed: 3, name: paragraph first; observed: 'first paragraph line 1\nfirst paragraph line 2', name: document rows; observed: 1, name: document preserves whole file; observed: 'first paragraph line 1\nfirst paragraph line 2\n\nsecond paragraph\n\n\nthird paragraph\n', name: grep pattern shards; observed: 4, name: remote columns; observed: ['text'], name: remote rows; observed: 10; notes: allenai/c4 shard pattern substituted with two local text shards, huggingface.co remote URL served through hf-mirror.com, xml loader not exercised: datasets 5.0.1 Xml builder passes a FilesIterable to open() (FileNotFoundError: [Errno 2] No such file or directory: '&lt;datasets.utils.file_utils.FilesIterable object at 0x790fff9ff010>'); optional_dependencies: ; reported: workflow: text data_files/data_dir/sample_by paragraph+document, grep pattern, remote HTTP text, xml document loader |
| upstream | version: 5.0.1; wheel_sha256: 9fbf73688f8c18f7529b4fe592abd04015f81d1e58001e4bac73ffb2b39d7cc4; payload_sha256: e39a9a423532ef288081c353ce8d06d996be03aaa1afb98686f8f7e726128dbb |
| setup_results |  |
| command | /home/cgq/jittor-lab/worktrees/hf-ecosystem-migration/datasets/tools/run_guide_tasks.py --task docs/source/nlp_load.mdx --device cpu --evidence /data6/cgq/jittor-lab/_state/hf-ecosystem-migration/20261108-r1/evidence/datasets-guides-release/guide-docs-source-nlp-load-mdx-cpu.json --record --optional-path /data6/cgq/jittor-lab/_state/hf-ecosystem-migration/20261108-r1/datasets-extras-overlay |
| error | — |

Original selected nodes:


<a id="execution-guide-docs-source-image-process-mdx-cuda"></a>

### guide-docs-source-image-process-mdx-cuda

| Field | Recorded value |
|---|---|
| backend | jittor |
| device | cuda |
| hardware | NVIDIA GeForce RTX 4090 |
| exit_code | 0 |
| collected_nodes | 0 |
| call_results |  |
| versions |  |
| upstream_commit | 921c2a7c0c9494e86fd145e03f68d12fa4ef90a2 |
| framework_source_commit | 6af550ad8b49b3eb3cba6747bb12b1f72b2c1270 |
| fallback_before | 0 |
| fallback_after | 0 |
| placement_scope | Tensor ownership and explicit per-boundary placement asserted; host preprocessing stays on CPU and consumer tensors use the declared device |
| scope | — |
| selection | input: documented representative configuration |
| assertions | checks: name: mapped schema; observed: ['pixel_values'], name: pixel_values class; observed: 'PIL.PngImagePlugin.PngImageFile', name: pixel_values size; observed: (100, 100), name: pixel_values mode; observed: 'RGB', name: mapped rows; observed: 3, name: cache reload size; observed: (100, 100), name: batch_size/writer_batch_size rows; observed: 3, name: augmented batch size; observed: 1, name: torchvision ToTensor pixel_values; observed: owner: jittor.Var; shape: 3, 12, 16; dtype: torch.float32; device: cpu, name: augmented consumer input; observed: owner: jittor.Var; shape: 3, 12, 16; dtype: torch.float32; device: cuda, name: augmented consumer output; observed: owner: jittor.Var; shape: 3, 12, 16; dtype: torch.float32; device: cuda, name: augmented consumer values; observed: True, name: canonical ToTensor CPU output; observed: owner: jittor.Var; shape: 3, 12, 16; dtype: torch.float32; device: cpu, name: canonical consumer input; observed: owner: jittor.Var; shape: 3, 12, 16; dtype: torch.float32; device: cuda, name: canonical consumer output; observed: owner: jittor.Var; shape: 3, 12, 16; dtype: torch.float32; device: cuda, name: canonical consumer loss; observed: owner: jittor.Var; shape: —; dtype: torch.float32; device: cuda, name: canonical consumer input gradient; observed: owner: jittor.Var; shape: 3, 12, 16; dtype: torch.float32; device: cuda, name: consumer parameter count; observed: 0; notes: —; optional_dependencies: torchvision: 2.11.0; reported: workflow: Dataset.map(batched, remove_columns, cache, batch_size/writer_batch_size), torchvision ColorJitter + ToTensor with set_transform; explicit CPU-to-device handoff, full consumer output and input gradient; comparison_scope: deterministic ToTensor input and arithmetic consumer; stochastic ColorJitter checked within each runtime; atol: 1e-06; rtol: 1e-06 |
| upstream | version: 5.0.1; wheel_sha256: 9fbf73688f8c18f7529b4fe592abd04015f81d1e58001e4bac73ffb2b39d7cc4; payload_sha256: e39a9a423532ef288081c353ce8d06d996be03aaa1afb98686f8f7e726128dbb |
| setup_results |  |
| command | tools/run_guide_tasks.py --backend jittor --task docs/source/image_process.mdx --device cuda --evidence image-process-cuda-candidate.json |
| error | — |
| validation_source | schema_version: 2; commit: e91565d367b523f74c0d10b89907d5a7916095ae; files: tools/_runtime.py: c107887084d2167edffd2d7256d880e0968402dcbdddcec4890e7917fdb9a7ef; tools/compare_guide_arrays.py: 735a1f556ee68cbabc4baf25b6d90d79241d58896b84111a237a458a6067d6c6; tools/guide_protocols.py: 77d19408ed8a3613cd8a21275d4a71817f3bd517aaf38f93791c4fa0e9e37ce8; tools/provenance.py: b4117b103394c7effdfbb46dcf1cf616da24f516ba907aae25436b8299c89aec; tools/run_guide_tasks.py: 6f7e733dff12db600e3a683af51fa33d7d10dd276ffa7df5c372b9c302140f48; tools/scenarios/__init__.py: 8a1e73162778c4e34812a22e634155482bf8da9f66da8b6d0d79023d0429a707; tools/scenarios/media.py: c74aa2197ed3c2b04a6439cb89e7a1a21f24d65c2b4f533dd515dc4467f9086a |
| execution_environment | CUDA_VISIBLE_DEVICES: GPU-318f7ff5-3b0a-a59b-7fbf-ef3694ad7361; CUDA_LAUNCH_BLOCKING: —; JT_BACKEND: —; nvcc_path: — |
| arrays | path: image-process-cuda-candidate.npz; sha256: 784a9f33f4e5cfe0eb65991c506a9721b4623a8c4cc8e80c55791d695d4293d2; entries: cpu_pixels: shape: 3, 12, 16; dtype: float32; device_pixels: shape: 3, 12, 16; dtype: float32; consumer_output: shape: 3, 12, 16; dtype: float32; consumer_loss: shape: —; dtype: float32; consumer_input_gradient: shape: 3, 12, 16; dtype: float32 |
| comparison | path: image-process-cuda-compare.json; sha256: a9891c526e0527a36689749df7f3f61d13cb8089516173ad80a31e19cf56f465; scope: Full deterministic ToTensor input, consumer output/loss and input gradient; stochastic ColorJitter checked within each runtime, no cross-runtime RNG equality claim; atol: 1e-06; rtol: 1e-06 |

Original selected nodes:


Host tooling checks: 103 passed.
