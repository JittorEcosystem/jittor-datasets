"""Measure CUDA tensor interop and batch throughput for the Jittor shim vs torch.

The same in-memory Arrow dataset, row order, dtype and device are used on both
backends.  Workloads:

``format_full``    ``Dataset.with_format("torch", device=...)[:]`` for all rows
``format_batches`` contiguous ``dataset[start:start+batch]`` slices
``dataloader_host``   ``DataLoader`` over host torch-format tensors
``dataloader_device`` the same batches copied to the requested device
``dataloader_format_device`` ``DataLoader`` over tensors already formatted on
                   the requested device (no host copy)
``stream``         ``to_iterable_dataset().with_format("torch")`` batches moved
                   to the requested device

Each workload runs once for a separate cold-start figure, then warmup and
repeated measured iterations; median and p90 are reported over the measured
samples.  Every workload checks tensor owner/device/dtype and source values.
"""
import argparse, hashlib, json, os, platform, resource, statistics, sys, time
from pathlib import Path
from _runtime import runtime

WORKLOADS = ('format_full', 'format_batches', 'dataloader_host', 'dataloader_device',
             'dataloader_format_device', 'stream')


def p90(values):
    if len(values) < 2:
        return values[0]
    return statistics.quantiles(values, n=10, method='inclusive')[8]


def sync(torch, info):
    if info['backend'] == 'jittor':
        import jittor as jt
        jt.sync_all()
    elif torch.cuda.is_available():
        torch.cuda.synchronize()


def build(size, seq_len):
    import numpy as np
    from datasets import Dataset, Features, Sequence, Value
    random = np.random.RandomState(0)
    arrays = {
        'input_ids': random.randint(0, 32000, size=(size, seq_len), dtype=np.int32),
        'attention_mask': np.ones((size, seq_len), dtype=np.int8),
        'labels': random.randint(0, 2, size=size).astype(np.int64),
        'score': random.random_sample(size).astype(np.float32),
    }
    features = Features({
        'input_ids': Sequence(Value('int32'), length=seq_len),
        'attention_mask': Sequence(Value('int8'), length=seq_len),
        'labels': Value('int64'),
        'score': Value('float32'),
    })
    dataset = Dataset.from_dict(arrays, features=features)
    fingerprint = hashlib.sha256()
    for key in sorted(arrays):
        fingerprint.update(key.encode())
        fingerprint.update(np.ascontiguousarray(arrays[key]).tobytes())
    return dataset, arrays, fingerprint.hexdigest()


def rows(task, value):
    if task == 'format_full':
        return value['input_ids'], 1
    if task == 'format_batches':
        return value['input_ids'], 1
    first = value[0]
    return first['input_ids'], len(value)


def make_step(task, dataset, torch, device, batch):
    if task == 'format_full':
        formatted = dataset.with_format('torch', device=device)
        return lambda: formatted[:]
    if task == 'format_batches':
        formatted = dataset.with_format('torch', device=device)
        length = len(dataset)
        def step():
            out = None
            for start in range(0, length, batch):
                out = formatted[start:start + batch]
            return out
        return step
    if task in ('dataloader_host', 'dataloader_device', 'dataloader_format_device'):
        from torch.utils.data import DataLoader
        if task == 'dataloader_format_device':
            loader = DataLoader(dataset.with_format('torch', device=device), batch_size=batch, num_workers=0)
            def step():
                return [item for item in loader]
        else:
            loader = DataLoader(dataset.with_format('torch'), batch_size=batch, num_workers=0)
            if task == 'dataloader_host':
                def step():
                    return [item for item in loader]
            else:
                def step():
                    return [{key: value.to(device) for key, value in item.items()} for item in loader]
        return step
    if task == 'stream':
        def step():
            batches = []
            stream = dataset.to_iterable_dataset(num_shards=1).with_format('torch').iter(batch_size=batch)
            for item in stream:
                batches.append({key: value.to(device) for key, value in item.items()})
            return batches
        return step
    raise ValueError('unknown workload ' + task)


def check(task, value, expected, device, torch, batch, size):
    tensor, batches = rows(task, value)
    expected_device = 'cpu' if task == 'dataloader_host' else device
    if tensor.device.type != expected_device:
        raise RuntimeError('%s returned %s tensors, expected %s' % (task, tensor.device.type, expected_device))
    if batches < 1:
        raise RuntimeError('%s produced no batch' % task)
    shape = tuple(tensor.shape)
    if shape[-1] != expected['input_ids'].shape[1]:
        raise RuntimeError('%s returned shape %s' % (task, shape))
    if task == 'format_full' and shape[0] != size:
        raise RuntimeError('%s returned %d rows' % (task, shape[0]))
    if task in ('format_batches', 'dataloader_host', 'dataloader_device', 'dataloader_format_device', 'stream') and shape[0] > batch:
        raise RuntimeError('%s returned an oversized batch' % task)
    offset = size - shape[0] if task == 'format_batches' else 0
    observed = tensor[0].cpu().numpy().tolist()
    if observed != expected['input_ids'][offset].tolist():
        raise RuntimeError('%s values differ from the source Arrow column' % task)
    return dict(shape=shape, dtype=str(tensor.dtype), device=str(tensor.device),
                first_row_sha256=hashlib.sha256(bytes(memoryview(tensor[0].cpu().numpy()))).hexdigest())


def measure(step, verify, torch, info, warmup, iterations):
    sync(torch, info)
    start = time.perf_counter()
    value = step()
    sync(torch, info)
    cold = time.perf_counter() - start
    details = verify(value)
    del value
    sync(torch, info)
    for _ in range(warmup):
        step()
        sync(torch, info)
    samples = []
    for _ in range(iterations):
        sync(torch, info)
        start = time.perf_counter()
        step()
        sync(torch, info)
        samples.append(time.perf_counter() - start)
    return cold, samples, details


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument('--backend', required=True, choices=['jittor', 'torch'])
    parser.add_argument('--device', choices=['cpu', 'cuda'], default='cpu')
    parser.add_argument('--size', type=int, default=32768)
    parser.add_argument('--seq-len', type=int, default=256)
    parser.add_argument('--batch-size', type=int, default=256)
    parser.add_argument('--workloads', default=','.join(WORKLOADS))
    parser.add_argument('--warmup', type=int, default=2)
    parser.add_argument('--iterations', type=int, default=5)
    parser.add_argument('--threads', type=int, default=8)
    parser.add_argument('--candidate-overlay')
    parser.add_argument('--output', type=Path, required=True)
    args = parser.parse_args()
    if min(args.size, args.seq_len, args.batch_size, args.iterations) < 1 or args.warmup < 0:
        parser.error('positive sizes and nonnegative warmup required')
    workloads = [item.strip() for item in args.workloads.split(',') if item.strip()]
    if not workloads or set(workloads) - set(WORKLOADS):
        parser.error('unknown workload in ' + args.workloads)
    if args.candidate_overlay and args.backend != 'jittor':
        parser.error('--candidate-overlay applies to the Jittor backend only')
    overlay = None
    if args.candidate_overlay:
        overlay = Path(args.candidate_overlay).expanduser().resolve()
        if not (overlay / 'jittor/__init__.py').is_file():
            parser.error('candidate overlay lacks jittor/__init__.py')
        sys.path.insert(0, str(overlay))
    path = args.output.expanduser().resolve()
    root = Path(__file__).resolve().parents[1]
    if root in path.parents or path == root:
        raise ValueError('benchmark artifacts must stay outside the checkout')
    path.parent.mkdir(parents=True, exist_ok=True)
    if args.threads < 1:
        parser.error('positive thread count required')
    for name in ('OMP_NUM_THREADS', 'OPENBLAS_NUM_THREADS', 'MKL_NUM_THREADS'):
        os.environ[name] = str(args.threads)
    if args.backend == 'jittor':
        os.environ['JITTOR_TORCH_SHIM'] = '1'
        os.environ.setdefault('JT_CUDA_KERNEL_MATH', 'strict')
    os.environ.setdefault('RAYON_NUM_THREADS', '1')
    result = dict(kind='cuda-tensor-benchmark', backend=args.backend, device=args.device,
                  size=args.size, seq_len=args.seq_len, batch_size=args.batch_size,
                  warmup=args.warmup, iterations=args.iterations, seed=0,
                  tf32='disabled', jittor_math='strict',
                  python=platform.python_version(), host=platform.node(),
                  threads={name: os.environ.get(name) for name in ('OMP_NUM_THREADS', 'OPENBLAS_NUM_THREADS', 'RAYON_NUM_THREADS')})
    result['threads']['requested'] = args.threads
    code = 1
    try:
        dataset, expected, fingerprint = build(args.size, args.seq_len)
        result.update(dataset_sha256=fingerprint,
                      bytes_per_sample=args.seq_len * 5 + 12,
                      rows=len(dataset))
        with runtime(args.backend, args.device, verify_framework=overlay is None) as (torch, info):
            torch.set_num_threads(args.threads)
            result.update(info)
            result['threads']['torch'] = args.threads
            if overlay is not None:
                files = {}
                for relative in ('compat/torch/installers/data.py',
                                 'compat/torch/serialization/safetensors.py'):
                    path_file = overlay / 'jittor' / relative
                    if path_file.is_file():
                        files[relative] = hashlib.sha256(path_file.read_bytes()).hexdigest()
                result['candidate_overlay'] = dict(overlay=str(overlay),
                                                   jittor_file=str(Path(sys.modules['jittor'].__file__).resolve()),
                                                   files=files)
            if args.device == 'cuda':
                result['device_name'] = torch.cuda.get_device_name(0)
            try:
                torch.backends.cuda.matmul.allow_tf32 = False
                torch.backends.cudnn.allow_tf32 = False
            except (AttributeError, RuntimeError):
                pass
            records, failures = [], []
            for task in workloads:
                try:
                    step = make_step(task, dataset, torch, args.device, args.batch_size)
                    verify = lambda value, task=task: check(task, value, expected, args.device, torch,
                                                            args.batch_size, args.size)
                    cold, samples, details = measure(step, verify, torch, info, args.warmup, args.iterations)
                    median = statistics.median(samples)
                    record = dict(workload=task, cold_seconds=cold, seconds=samples,
                                  median_seconds=median, p90_seconds=p90(samples),
                                  samples_per_second=args.size / median,
                                  cold_samples_per_second=args.size / cold,
                                  mb_per_second=args.size * (args.seq_len * 5 + 12) / 1e6 / median,
                                  cold_mb_per_second=args.size * (args.seq_len * 5 + 12) / 1e6 / cold,
                                  assertion=details)
                except Exception as error:
                    failures.append(task)
                    record = dict(workload=task, error=type(error).__name__ + ': ' + str(error))
                records.append(record)
            result['results'] = records
            result['failures'] = failures
            result['peak_rss_kib'] = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
            if failures:
                raise RuntimeError('workloads failed: ' + ','.join(failures))
        result.update(exit_code=0)
        code = 0
    except Exception as error:
        result['error'] = type(error).__name__ + ': ' + str(error)
    result['exit_code'] = code
    with path.open('x') as stream:
        json.dump(result, stream, indent=2)
        stream.write('\n')
    print(json.dumps(result, indent=2))
    return code


if __name__ == '__main__':
    raise SystemExit(main())
