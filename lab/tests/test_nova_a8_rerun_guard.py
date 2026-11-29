"""A-8 rerun guard: the first complete confirmatory test result is
never overwritten by the normal path.

``width_experiment._refuse_if_first_complete_test_result_exists``
refuses when the target directory already holds a complete run
manifest for the same frozen population (same schedule hash). A
partial manifest does not block a rerun, and neither does a complete
manifest for a different population, split or schedule. A manifest
that cannot be read or parsed is refused fail-closed.

[Claim Level: Empirical Observation] for every result below.
"""

from __future__ import annotations

import json
from pathlib import Path

import pytest

from om_lab import width_experiment as wx

SCHEDULE = "abc123"


def _write_manifest(tmp_path, **overrides):
    manifest = {
        "population": "confirmatory",
        "split": "test",
        "complete": True,
        "schedule_sha256": SCHEDULE,
    }
    manifest.update(overrides)
    path = Path(tmp_path) / "confirmatory_test_run_manifest.json"
    path.write_text(json.dumps(manifest), encoding="utf-8")
    return path


def test_no_manifest_allows_run(tmp_path):
    wx._refuse_if_first_complete_test_result_exists(tmp_path, SCHEDULE)


def test_complete_manifest_same_schedule_refused(tmp_path):
    _write_manifest(tmp_path)
    with pytest.raises(wx.ConfirmatoryRunNotAuthorized, match="already exists"):
        wx._refuse_if_first_complete_test_result_exists(tmp_path, SCHEDULE)


def test_partial_manifest_same_schedule_allowed(tmp_path):
    _write_manifest(tmp_path, complete=False)
    wx._refuse_if_first_complete_test_result_exists(tmp_path, SCHEDULE)


def test_complete_flag_must_be_exactly_true(tmp_path):
    # Strict True, as elsewhere (D02-R3): a truthy non-bool does not
    # establish a complete result.
    _write_manifest(tmp_path, complete=1)
    wx._refuse_if_first_complete_test_result_exists(tmp_path, SCHEDULE)


def test_complete_manifest_different_schedule_allowed(tmp_path):
    _write_manifest(tmp_path, schedule_sha256="different")
    wx._refuse_if_first_complete_test_result_exists(tmp_path, SCHEDULE)


@pytest.mark.parametrize("field,value", [("population", "pilot"), ("split", "train")])
def test_complete_manifest_wrong_population_or_split_allowed(tmp_path, field, value):
    _write_manifest(tmp_path, **{field: value})
    wx._refuse_if_first_complete_test_result_exists(tmp_path, SCHEDULE)


def test_unreadable_manifest_refused(tmp_path):
    path = Path(tmp_path) / "confirmatory_test_run_manifest.json"
    path.write_text("{not json", encoding="utf-8")
    with pytest.raises(wx.ConfirmatoryRunNotAuthorized, match="cannot read"):
        wx._refuse_if_first_complete_test_result_exists(tmp_path, SCHEDULE)


def test_non_object_manifest_refused(tmp_path):
    path = Path(tmp_path) / "confirmatory_test_run_manifest.json"
    path.write_text("[1, 2]", encoding="utf-8")
    with pytest.raises(wx.ConfirmatoryRunNotAuthorized, match="not a manifest object"):
        wx._refuse_if_first_complete_test_result_exists(tmp_path, SCHEDULE)
