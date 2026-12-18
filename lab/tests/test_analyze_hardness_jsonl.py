"""NOVA-R10-16: analyze_hardness.read_jsonl names the file and line on malformed JSON.

Mirrors test_analyze_width_jsonl.py (for the analysis reader,
analyze_width.read_jsonl, PR #65) for the hardness reader, which the
hardness CLI uses to load --jsonl.
"""

import json

import pytest

from om_lab.analyze_hardness import read_jsonl


def test_read_jsonl_malformed_line_names_file_and_line(tmp_path):
    # Finding NOVA-R10-16: a malformed line in the hardness reader used to
    # raise a raw json.JSONDecodeError.
    bad = tmp_path / "bad.jsonl"
    bad.write_text('{"ok": true}\nnot json\n', encoding="utf-8")
    with pytest.raises(ValueError, match=r"bad\.jsonl:2: malformed record") as info:
        read_jsonl(bad)
    assert not isinstance(info.value, json.JSONDecodeError)


def test_read_jsonl_well_formed_file_reads_fine(tmp_path):
    good = tmp_path / "good.jsonl"
    good.write_text('{"a": 1}\n\n{"b": 2}\n', encoding="utf-8")
    assert read_jsonl(good) == [{"a": 1}, {"b": 2}]
