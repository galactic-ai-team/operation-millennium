"""Non-object reproducibility manifest refusal (Dee's PR #40 Low).

:func:`analyze_width.validate_reproducibility_manifest_against_stage_a`
must refuse a reproducibility manifest that is not a JSON object with
``ValueError``, never an ``AttributeError`` from ``manifest.get(...)``.

Two layers are pinned here. End to end, a manifest file containing a
JSON array or string is refused with ``ValueError`` (today that error
comes from ``freeze.load_json_strict``, which enforces a dict
top-level, wrapped as "cannot read the reproducibility manifest: ...").
The explicit ``isinstance(manifest, dict)`` guard added after the load
-- mirroring the frozen-Stage-A-record guard above it in the same
function -- is pinned directly by monkeypatching the loader to return
a non-dict, so the guard's own message ("the reproducibility manifest
is not an object") is covered even though the current loader cannot
produce that state.

The Stage A record here is a minimal synthetic object: the non-object
check fires before any hash comparison, so no real freeze is needed.
Nothing here executes a confirmatory test instance (indices 70-99);
no solver is called.

[Claim Level: Empirical Observation] for every result below.
"""

from __future__ import annotations

import json
from pathlib import Path

import pytest

from om_lab import analyze_width as aw
from om_lab import freeze


def _write_case(tmp_path: Path, manifest_text: str) -> tuple[Path, Path]:
    """Minimal freeze dir: a Stage A record plus the offered manifest.

    The manifest sits inside the Stage A directory so the path check
    passes and execution reaches the manifest load.
    """
    stage_a_path = tmp_path / "freeze_stage_a.json"
    stage_a_path.write_text(
        json.dumps({"source_sha256": {}, "environment": {}}), encoding="utf-8"
    )
    manifest_path = tmp_path / "reproducibility_manifest.json"
    manifest_path.write_text(manifest_text, encoding="utf-8")
    return manifest_path, stage_a_path


def test_manifest_json_array_is_refused_with_value_error(tmp_path):
    manifest_path, stage_a_path = _write_case(tmp_path, "[]")
    with pytest.raises(ValueError) as excinfo:
        aw.validate_reproducibility_manifest_against_stage_a(
            manifest_path, stage_a_path
        )
    assert not isinstance(excinfo.value, AttributeError)


def test_manifest_json_string_is_refused_with_value_error(tmp_path):
    manifest_path, stage_a_path = _write_case(tmp_path, '"not a manifest"')
    with pytest.raises(ValueError) as excinfo:
        aw.validate_reproducibility_manifest_against_stage_a(
            manifest_path, stage_a_path
        )
    assert not isinstance(excinfo.value, AttributeError)


@pytest.mark.parametrize("non_object", [[], "not a manifest", 42, None])
def test_non_object_manifest_guard_message(tmp_path, monkeypatch, non_object):
    """Pin the isinstance guard itself (Dee's exact message).

    ``freeze.load_json_strict`` currently guarantees a dict, so the
    guard cannot fire through the real loader; simulate a loader that
    returns a non-dict for the manifest (and a valid Stage A record
    for the Stage A path) to exercise it.
    """
    manifest_path, stage_a_path = _write_case(tmp_path, "{}")
    real_load = freeze.load_json_strict

    def fake_load(path):
        if Path(path) == manifest_path:
            return b"[]", non_object
        return real_load(path)

    monkeypatch.setattr(freeze, "load_json_strict", fake_load)
    with pytest.raises(
        ValueError, match="the reproducibility manifest is not an object"
    ):
        aw.validate_reproducibility_manifest_against_stage_a(
            manifest_path, stage_a_path
        )
