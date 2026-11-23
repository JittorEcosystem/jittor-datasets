"""Opt-in resource ownership for the fixed Datasets/PyArrow streaming recipe.

Keep the original fragment scanner options and table conversions. A context-owned
RecordBatchReader closes before the Python file, including early iterator exit.
No framework is imported here; native Torch and Jittor use the same resource fix.
"""
import ast
from contextlib import contextmanager
import hashlib
import importlib.metadata as metadata
import inspect
import textwrap
import threading

DATASETS_VERSION = '5.0.1'
PYARROW_VERSION = '26.0.0'
ORIGINAL_SOURCE_SHA256 = 'fcbd50b07aa0fed5a187304acbd5c78e0060c0614c8e771f42412afe5ce8b5aa'
PATCHED_AST_SHA256 = 'fcfda9d9d1d68078a5c5341739836e02062988b2c7bc94bc978aa2150cf76166'
_LOCK = threading.RLock()


class _OwnReader(ast.NodeTransformer):
    def __init__(self):
        self.replacements = 0

    def visit_For(self, node):
        node = self.generic_visit(node)
        iterator = node.iter
        if (isinstance(iterator, ast.Call) and isinstance(iterator.func, ast.Name)
                and iterator.func.id == 'enumerate' and len(iterator.args) == 1
                and isinstance(iterator.args[0], ast.Call)
                and isinstance(iterator.args[0].func, ast.Attribute)
                and iterator.args[0].func.attr == 'to_batches'
                and isinstance(iterator.args[0].func.value, ast.Name)
                and iterator.args[0].func.value.id == 'parquet_fragment'):
            call = iterator.args[0]
            scanner = ast.Call(func=ast.Attribute(value=ast.Name(id='parquet_fragment', ctx=ast.Load()),
                attr='scanner', ctx=ast.Load()), args=call.args, keywords=call.keywords)
            reader = ast.Call(func=ast.Attribute(value=scanner, attr='to_reader', ctx=ast.Load()),
                args=[], keywords=[])
            iterator.args[0] = ast.Name(id='_owned_reader', ctx=ast.Load())
            wrapped = ast.With(items=[ast.withitem(context_expr=reader,
                optional_vars=ast.Name(id='_owned_reader', ctx=ast.Store()))], body=[node])
            self.replacements += 1
            return ast.copy_location(wrapped, node)
        return node


def _replacement(original):
    source = textwrap.dedent(inspect.getsource(original))
    if hashlib.sha256(source.encode()).hexdigest() != ORIGINAL_SOURCE_SHA256:
        raise RuntimeError('Parquet generator source differs from the verified 5.0.1 implementation')
    transform = _OwnReader()
    tree = ast.fix_missing_locations(transform.visit(ast.parse(source)))
    digest = hashlib.sha256(ast.dump(tree, include_attributes=False).encode()).hexdigest()
    if transform.replacements != 1 or digest != PATCHED_AST_SHA256:
        raise RuntimeError('Parquet resource transformation differs from the verified adapter')
    namespace = {}
    exec(compile(tree, __file__, 'exec'), original.__globals__, namespace)
    replacement = namespace[original.__name__]
    replacement.__qualname__ = original.__qualname__
    replacement.__jittor_datasets_parquet_cleanup__ = True
    return replacement


@contextmanager
def parquet_stream_cleanup():
    """Scope the verified private lifetime repair and restore its exact owner.

    Call before creating the stream, and close/drop its iterator inside the
    scope. Unsupported versions, changed sources and rollback conflicts raise.
    This API does not alter filtering, column selection, prefetch or scan threads.
    """
    versions = {name: metadata.version(name) for name in ('datasets', 'pyarrow')}
    if versions != {'datasets': DATASETS_VERSION, 'pyarrow': PYARROW_VERSION}:
        raise RuntimeError('Parquet cleanup is verified only for datasets 5.0.1 / pyarrow 26.0.0')
    from datasets.packaged_modules.parquet import parquet
    with _LOCK:
        original = parquet.Parquet._generate_tables
        if getattr(original, '__jittor_datasets_parquet_cleanup__', False):
            raise RuntimeError('Parquet cleanup scope is already active')
        replacement = _replacement(original)
        parquet.Parquet._generate_tables = replacement
        try:
            yield {'adapter': 'jittor_datasets.parquet_cleanup', 'versions': versions,
                   'original_source_sha256': ORIGINAL_SOURCE_SHA256, 'patched_ast_sha256': PATCHED_AST_SHA256,
                   'scope': 'Explicit scanner reader lifetime; unchanged source rows/schema/options',
                   'upstream_issue': 'https://github.com/huggingface/datasets/issues/8793'}
        finally:
            if parquet.Parquet._generate_tables is not replacement:
                raise RuntimeError('Parquet cleanup rollback conflict: preserve the current external owner')
            parquet.Parquet._generate_tables = original
