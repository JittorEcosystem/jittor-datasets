"""Host ownership guards; real streamed subprocess exit is tested separately."""
import hashlib
import inspect
import sys
import textwrap
from pathlib import Path
from unittest.mock import patch

import pytest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT))
from jittor_datasets import parquet_cleanup as adapter


def test_scope_restores_real_original_on_success_and_error():
    from datasets.packaged_modules.parquet import parquet
    original = parquet.Parquet._generate_tables
    digest = hashlib.sha256(textwrap.dedent(inspect.getsource(original)).encode()).hexdigest()
    assert digest == adapter.ORIGINAL_SOURCE_SHA256
    with adapter.parquet_stream_cleanup() as receipt:
        assert parquet.Parquet._generate_tables is not original
        assert receipt['patched_ast_sha256'] == adapter.PATCHED_AST_SHA256
    assert parquet.Parquet._generate_tables is original
    with pytest.raises(ValueError,match='test body'):
        with adapter.parquet_stream_cleanup():
            raise ValueError('test body failure')
    assert parquet.Parquet._generate_tables is original


def test_scope_refuses_nested_activation():
    with adapter.parquet_stream_cleanup():
        with pytest.raises(RuntimeError,match='already active'):
            with adapter.parquet_stream_cleanup():
                pass


def test_scope_refuses_unverified_dependency_versions():
    with patch.object(adapter.metadata,'version',side_effect=lambda name:'25.0.0' if name=='pyarrow' else '5.0.1'):
        with pytest.raises(RuntimeError,match='verified only'):
            with adapter.parquet_stream_cleanup():
                pass


def test_scope_refuses_changed_upstream_function_and_preserves_it():
    from datasets.packaged_modules.parquet import parquet
    def external(self,files,row_groups_list):
        yield 'unverified'
    with patch.object(parquet.Parquet,'_generate_tables',external):
        with pytest.raises(RuntimeError,match='source differs'):
            with adapter.parquet_stream_cleanup():
                pass
        assert parquet.Parquet._generate_tables is external


def test_rollback_conflict_preserves_external_owner():
    from datasets.packaged_modules.parquet import parquet
    original = parquet.Parquet._generate_tables
    def external(self,files,row_groups_list):
        yield 'external owner'
    try:
        with pytest.raises(RuntimeError,match='rollback conflict'):
            with adapter.parquet_stream_cleanup():
                parquet.Parquet._generate_tables = external
        assert parquet.Parquet._generate_tables is external
    finally:
        parquet.Parquet._generate_tables = original
