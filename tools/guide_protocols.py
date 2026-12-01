"""Reviewed full-array contracts for selected official guide configurations."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
IMAGE = 'docs/source/image_process.mdx'
FORMAT = 'docs/source/process.mdx#format'
PYTORCH = 'docs/source/use_with_pytorch.mdx'
NIFTI = 'docs/source/nifti_dataset.mdx'
STREAM_CONVERT = 'docs/source/stream.mdx#convert-from-a-dataset'
STREAM_TRAIN = 'docs/source/stream.mdx#stream-in-a-training-loop'
COMMON_SOURCE = {'tools/run_guide_tasks.py', 'tools/_runtime.py',
                 'tools/scenarios/__init__.py', 'tools/provenance.py', 'tools/guide_protocols.py',
                 'tools/compare_guide_arrays.py'}
ATOL = RTOL = 1e-6


def source_files(scenario_file, task):
    names = COMMON_SOURCE | {scenario_file}
    if task == FORMAT:
        names.add('support/format-profile.json')
    if task == PYTORCH:
        names |= {'support/pytorch-profile.json','tools/run_dataloader_resume.py'}
    return names


def format_profile():
    return json.loads((ROOT / 'support/format-profile.json').read_text())


def protocol(task):
    if task == PYTORCH:
        shapes = {'format_row':[2], 'format_batch':[2,2], 'fixed':[2,2,2],
                  'ragged_0_0':[2], 'ragged_0_1':[1], 'ragged_1_0':[3], 'ragged_1_1':[2],
                  'array2d':[2,2,2], 'class_labels':[3], 'images':[2,3,12,16],
                  'split_rank_0':[5], 'split_rank_1':[5]}
        entries = {key:{'shape':shape,'dtype':'uint8' if key=='images' else 'int64','exact':True}
                   for key,shape in shapes.items()}
        placements = [('explicit row','target'),('explicit batch','target')]
        for name, size, host_dtype in (('loader',16,'float32'),('workers',10000,'int64'),('stream',128,'int64')):
            entries[name+'_host'] = {'shape':[size],'dtype':host_dtype,'exact':True}
            placements.append((name+' host input','cpu'))
            for suffix in ('input','output','loss','gradient'):
                entries[name+'_'+suffix] = {'shape':[] if suffix=='loss' else [size],
                    'dtype':'float32','exact':suffix=='input'}
            placements += [(name+' '+suffix,'target') for suffix in ('device input','output','loss','input gradient')]
        entries['loader_labels']={'shape':[16],'dtype':'int64','exact':True}
        placements += [('loader host labels','cpu'),('loader device labels','target')]
        for phase in ('reference','restarted'):
            for suffix in ('host','input','output','loss','gradient'):
                entries['resume_'+phase+'_future_'+suffix] = {'shape':[] if suffix=='loss' else [40],
                    'dtype':'int64' if suffix=='host' else 'float32','exact':suffix in ('host','input')}
        return {'scenario_file':'tools/scenarios/pytorch.py','arrays':entries,'placements':placements,
                'parameter_check':'interop consumer parameter count',
                'scope':'Complete selected torch formats, all 16 paired loader rows, 10000 disk-worker rows, '
                        '128 iterable rows, host rank partition values, explicit device consumers and all input '
                        'gradients. Fresh-process StatefulDataLoader continuation after 24/64 rows with '
                        'num_workers=0. Compat formatted worker fetching runs serially on the main thread '
                        'and does not establish official process-worker equivalence; no distributed training, '
                        'performance, Hub upload or remote-stream claim.'}
    if task == IMAGE:
        entries = {name: {'shape': [] if name == 'consumer_loss' else [3,12,16],
                         'dtype': 'float32', 'exact': name == 'cpu_pixels'}
                   for name in ('cpu_pixels','device_pixels','consumer_output','consumer_loss','consumer_input_gradient')}
        return {'scenario_file': 'tools/scenarios/media.py', 'arrays': entries,
                'placements': [('canonical ToTensor CPU output','cpu'),
                               ('canonical consumer input','target'), ('canonical consumer output','target'),
                               ('canonical consumer loss','target'), ('canonical consumer input gradient','target')],
                'parameter_check': 'consumer parameter count',
                'scope': 'Full deterministic ToTensor input, consumer output/loss and input gradient; '
                         'stochastic ColorJitter checked within each runtime, no cross-runtime RNG equality claim'}
    if task == NIFTI:
        entries = {
            'nifti_host': {'shape': [32, 32, 32], 'dtype': 'float64', 'exact': True},
            'nifti_torch': {'shape': [32, 32, 32], 'dtype': 'float64', 'exact': True},
            'consumer_input': {'shape': [32, 32, 32], 'dtype': 'float32', 'exact': True},
            'consumer_output': {'shape': [32, 32, 32], 'dtype': 'float32', 'exact': False},
            'consumer_loss': {'shape': [], 'dtype': 'float32', 'exact': False},
            'consumer_input_gradient': {'shape': [32, 32, 32], 'dtype': 'float32', 'exact': False},
        }
        return {'scenario_file': 'tools/scenarios/applications.py', 'arrays': entries,
                'placements': [('nifti torch tensor', 'target'),
                               ('nifti consumer input', 'target'),
                               ('nifti consumer output', 'target'),
                               ('nifti consumer loss', 'target'),
                               ('nifti consumer input gradient', 'target')],
                'parameter_check': 'nifti consumer parameter count',
                'scope': 'Complete 32x32x32 NIfTI decode, NiftiFolder metadata, set_transform torch tensor, '
                         'explicit device consumer output/loss and input gradient, and matplotlib slice plotting; '
                         'no Hub upload claim.'}
    if task == STREAM_CONVERT:
        entries = {
            'converted_rows': {'shape': [3], 'dtype': 'int64', 'exact': True},
            'loader_host': {'shape': [8], 'dtype': 'int64', 'exact': True},
            'consumer_input': {'shape': [8], 'dtype': 'float32', 'exact': True},
            'consumer_output': {'shape': [8], 'dtype': 'float32', 'exact': False},
            'consumer_loss': {'shape': [], 'dtype': 'float32', 'exact': False},
            'consumer_input_gradient': {'shape': [8], 'dtype': 'float32', 'exact': False},
        }
        return {'scenario_file': 'tools/scenarios/stream.py', 'arrays': entries,
                'placements': [('dataloader first batch', 'cpu'),
                               ('stream convert host input', 'cpu'),
                               ('stream convert consumer input', 'target'),
                               ('stream convert consumer output', 'target'),
                               ('stream convert consumer loss', 'target'),
                               ('stream convert consumer input gradient', 'target')],
                'parameter_check': 'stream convert consumer parameter count',
                'scope': 'to_iterable_dataset conversion, 4-shard shuffle, DataLoader host batching, '
                         'explicit device consumer output/loss and input gradient, and small public Hub streaming; '
                         '64-shard Food101 process-worker streaming is validated separately under docs/stream-validation.md.'}
    if task == STREAM_TRAIN:
        entries = {
            'checkpoint_prefix': {'shape': [3], 'dtype': 'int64', 'exact': True},
            'resume_suffix': {'shape': [3], 'dtype': 'int64', 'exact': True},
            'loop_host': {'shape': [8], 'dtype': 'int64', 'exact': True},
            'consumer_input': {'shape': [8], 'dtype': 'float32', 'exact': True},
            'consumer_output': {'shape': [8], 'dtype': 'float32', 'exact': False},
            'consumer_loss': {'shape': [], 'dtype': 'float32', 'exact': False},
            'consumer_input_gradient': {'shape': [8], 'dtype': 'float32', 'exact': False},
            'stateful_prefix': {'shape': [4], 'dtype': 'int64', 'exact': True},
            'stateful_suffix': {'shape': [4], 'dtype': 'int64', 'exact': True},
        }
        return {'scenario_file': 'tools/scenarios/stream.py', 'arrays': entries,
                'placements': [('training first batch', 'cpu'),
                               ('training host input', 'cpu'),
                               ('training consumer input', 'target'),
                               ('training consumer output', 'target'),
                               ('training consumer loss', 'target'),
                               ('training consumer input gradient', 'target')],
                'parameter_check': 'stream training consumer parameter count',
                'scope': 'IterableDataset state_dict checkpoint/resume, shuffle+set_epoch, torch DataLoader host batching, '
                         'explicit device consumer output/loss and input gradient, and StatefulDataLoader num_workers=0 resume; '
                         'distilbert masked-LM training and num_workers=4 streaming are not exercised.'}
    if task != FORMAT:
        raise ValueError('No reviewed complete-array protocol for ' + str(task))
    profile = format_profile()
    entries = {name: {'shape': shape, 'dtype':'int64', 'exact':True}
               for name, shape in {'torch_single':[3], 'torch_batch':[2,3], 'torch_set':[3],
                    'numpy_tokens':[2,3], 'pandas_tokens':[2,3], 'arrow_tokens':[2,3],
                    'token_consumer':[2]}.items()}
    placements = [('single torch token tensor','target'), ('batched torch token tensor','target'),
                  ('set_format tensor','target'), ('token consumer output','target')]
    for key, shape in profile['tokenizer']['tensor_shapes'].items():
        for boundary, device in (('cpu','cpu'), ('device','target')):
            entries['tokenizer_' + boundary + '_' + key] = {'shape':shape, 'dtype':'int64', 'exact':True}
            placements.append(('tokenizer ' + boundary + ' ' + key, device))
    shape = profile['amr']['output_shape']
    for key in ('audio_cpu_samples','audio_device_samples','audio_consumer_output',
                'audio_consumer_loss','audio_consumer_input_gradient'):
        entries[key] = {'shape': [] if key == 'audio_consumer_loss' else shape,
                        'dtype':'float32', 'exact': key in ('audio_cpu_samples','audio_device_samples')}
    placements += [('audio consumer input','target'), ('audio consumer output','target'),
                   ('audio consumer loss','target'), ('audio consumer input gradient','target')]
    return {'scenario_file':'tools/scenarios/process.py', 'arrays':entries, 'placements':placements,
            'parameter_check':'format consumer parameter count',
            'scope':'Complete selected torch/numpy/pandas/arrow formatting, actual pinned BERT tokenizer '
                    'with_transform, complete AMR decode/resample/normalization via set_transform, '
                    'explicit device inputs and consumers, and all floating audio consumer input gradients. '
                    'Integer token IDs and the host codec have no differentiation claim; no trainable parameters.'}
