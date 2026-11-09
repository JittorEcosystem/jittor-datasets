"""Reviewed full-array contracts for selected official guide configurations."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
IMAGE = 'docs/source/image_process.mdx'
FORMAT = 'docs/source/process.mdx#format'
COMMON_SOURCE = {'tools/run_guide_tasks.py', 'tools/_runtime.py',
                 'tools/scenarios/__init__.py', 'tools/provenance.py', 'tools/guide_protocols.py',
                 'tools/compare_guide_arrays.py'}
ATOL = RTOL = 1e-6


def source_files(scenario_file, task):
    names = COMMON_SOURCE | {scenario_file}
    if task == FORMAT:
        names.add('support/format-profile.json')
    return names


def format_profile():
    return json.loads((ROOT / 'support/format-profile.json').read_text())


def protocol(task):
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
