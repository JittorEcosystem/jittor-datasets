"""A numerical file alone cannot prove successful interpreter teardown."""
import hashlib
import json

import pytest

from compare_stream_probe import load


@pytest.mark.parametrize('exit_code',[-6,1,134])
def test_comparison_rejects_unclean_supervised_exit(tmp_path,exit_code):
    raw = tmp_path/'raw.json'
    raw.write_text(json.dumps({'outcome':'passed','exit_code':0}))
    raw.with_suffix('.process.json').write_text(json.dumps({
        'kind':'supervised-process-exit','actual_exit_code':exit_code,
        'raw_sha256':hashlib.sha256(raw.read_bytes()).hexdigest()}))
    with pytest.raises(ValueError,match='clean authoritative process exit'):
        load(raw,'torch')


def test_comparison_rejects_modified_raw_record(tmp_path):
    raw = tmp_path/'raw.json'
    raw.write_text('{}')
    receipt = {'kind':'supervised-process-exit','actual_exit_code':0,
               'raw_sha256':hashlib.sha256(raw.read_bytes()).hexdigest()}
    raw.with_suffix('.process.json').write_text(json.dumps(receipt))
    raw.write_text('{"outcome":"passed"}')
    with pytest.raises(ValueError,match='clean authoritative process exit'):
        load(raw,'torch')


def test_comparison_requires_supervisor_receipt(tmp_path):
    raw = tmp_path/'raw.json'
    raw.write_text('{"outcome":"passed","exit_code":0}')
    with pytest.raises(FileNotFoundError):
        load(raw,'torch')
