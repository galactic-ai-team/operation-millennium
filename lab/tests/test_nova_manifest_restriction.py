"""--reproducibility-manifest restriction (Nova, Gate E follow-up to D02-R3).

When a reproducibility manifest is offered alongside the official
Stage A/B handoff, :func:`analyze_width.validate_reproducibility_manifest_against_stage_a`
must refuse it unless it is the frozen record's own manifest: the
file must resolve inside the directory containing
``freeze_stage_a.json`` (a wrong path, or a symlink escaping that
directory, is outside the frozen record), and its source hashes,
environment and fitted-model hash must match Stage A (a tampered
hash, or a valid manifest from a different freeze, refuses).

Fixtures are the shared ``_freeze_fixtures`` case (a real Stage A
over the 16-instance confirmatory training subset, plus a Stage B
written by ``freeze.authorize``). The second freeze is a real second
Stage A over a different training subset (indices 4-7 instead of
0-3), so its fitted model genuinely differs. Nothing here executes
a confirmatory test instance (indices 70-99); no solver is called
on test data.

[Claim Level: Empirical Observation] for every result below.
"""

from __future__ import annotations

import json
import os
import shutil
import subprocess
import sys
from pathlib import Path

import pytest

from _freeze_fixtures import (
    SETTINGS,
    build_training_base,
    clean_provenance,
    flip_hex,
    make_case,
    sha256_file,
)
from om_lab import analyze_width as aw
from om_lab import freeze
from om_lab import width_experiment as wx

_LAB_DIR = Path(__file__).resolve().parent.parent
OTHER_SUBSET = dict(n_values=[30, 40], a_values=[426, 500], indices=range(4, 8))


@pytest.fixture(scope="module")
def training_base(tmp_path_factory):
    base = tmp_path_factory.mktemp("manifest_base")
    return base, build_training_base(base)


@pytest.fixture(scope="module")
def other_training_base(tmp_path_factory):
    """A second 16-instance training subset (indices 4-7): a genuinely
    different fit, hence a genuinely different freeze."""
    base = tmp_path_factory.mktemp("manifest_base_other")
    train = wx.run_split(
        population="confirmatory", split="train", out_dir=base / "train", workers=0,
        keep_certificates=True, diagnostic_subset=True, **OTHER_SUBSET,
    )
    return base, train


@pytest.fixture(scope="module")
def base_provenance():
    return clean_provenance()


@pytest.fixture
def case(tmp_path, monkeypatch, training_base, base_provenance):
    return make_case(tmp_path, monkeypatch, training_base[0], base_provenance)


@pytest.fixture
def other_case(tmp_path, monkeypatch, other_training_base, base_provenance):
    """A real second freeze over the other training subset."""
    from _freeze_fixtures import FakeLive, FreezeCase
    import copy

    root = tmp_path / "other_case"
    shutil.copytree(other_training_base[0] / "train", root / "train")
    specs = wx.build_specs("confirmatory", "train", **OTHER_SUBSET)
    monkeypatch.setattr(freeze, "expected_training_specs", lambda: list(specs))
    live = FakeLive(copy.deepcopy(base_provenance))
    monkeypatch.setattr(freeze, "current_provenance", live)
    train = root / "train"
    records = train / "confirmatory_train_DIAGNOSTIC_SUBSET_results.jsonl"
    manifest = train / "confirmatory_train_DIAGNOSTIC_SUBSET_certificate_manifest.json"
    cert_dir = train / "certificates"
    built = freeze.build_stage_a(
        out_dir=root / "freeze", training_records_path=records, training_certificates_dir=cert_dir,
        training_certificate_manifest_path=manifest, independent_reproduction_sha256=sha256_file(records),
        reproduced_by="independent reproducer (test)", settings=freeze.make_settings(**SETTINGS),
    )
    stage_b = root / "freeze" / "freeze_stage_b.json"
    freeze.authorize(built["stage_a_path"], authorized_by="Lumi (test)", test_split_unexposed=True,
                     out_path=stage_b)
    return FreezeCase(root=root, live=live, records_path=records, cert_manifest_path=manifest,
                      cert_dir=cert_dir, stage_a=Path(built["stage_a_path"]), stage_b=stage_b,
                      model=Path(built["model_path"]))


def _manifest_for_case(a_case) -> dict:
    """The manifest the frozen record itself would carry: Stage A's
    environment and source hashes, and the fingerprint of the fitted
    model Stage A pins."""
    stage_a = json.loads(a_case.stage_a.read_text(encoding="utf-8"))
    fingerprint = aw._fingerprint_from_stored_model(
        json.loads(a_case.model.read_text(encoding="utf-8"))
    )
    return {
        "status": "FROZEN",
        "confirmatory_authorized": True,
        "environment": stage_a["environment"],
        "source_sha256": stage_a["source_sha256"],
        "fitted_model_sha256": fingerprint,
    }


def _write(path: Path, doc: dict) -> Path:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(doc), encoding="utf-8")
    return path


# --- The valid case ---------------------------------------------------------


def test_valid_manifest_inside_freeze_dir_passes(case):
    """The frozen record's own manifest, living in the freeze
    directory, validates and is returned."""
    manifest_path = _write(case.stage_a.parent / "freeze.json", _manifest_for_case(case))
    got = aw.validate_reproducibility_manifest_against_stage_a(manifest_path, case.stage_a)
    assert got["fitted_model_sha256"] == _manifest_for_case(case)["fitted_model_sha256"]
    assert got["source_sha256"] == _manifest_for_case(case)["source_sha256"]


# --- Break-it: wrong path ---------------------------------------------------


def test_manifest_outside_freeze_dir_refused(case, tmp_path):
    """A manifest with matching hashes but the wrong path is outside
    the frozen Stage A record: the file must live with the freeze."""
    manifest_path = _write(tmp_path / "elsewhere" / "freeze.json", _manifest_for_case(case))
    with pytest.raises(ValueError, match="outside the frozen Stage A record"):
        aw.validate_reproducibility_manifest_against_stage_a(manifest_path, case.stage_a)


# --- Break-it: tampered hash -----------------------------------------------


def test_tampered_source_hash_refused(case):
    """One flipped source hash refuses, even though the file is in
    the freeze directory and everything else matches."""
    doc = _manifest_for_case(case)
    first = next(iter(doc["source_sha256"]))
    doc["source_sha256"][first] = flip_hex(doc["source_sha256"][first])
    manifest_path = _write(case.stage_a.parent / "freeze.json", doc)
    with pytest.raises(ValueError, match="source hashes differ"):
        aw.validate_reproducibility_manifest_against_stage_a(manifest_path, case.stage_a)


def test_tampered_fitted_model_hash_refused(case):
    """A flipped fitted-model hash refuses: the manifest no longer
    matches the frozen coefficients."""
    doc = _manifest_for_case(case)
    doc["fitted_model_sha256"] = flip_hex(doc["fitted_model_sha256"])
    manifest_path = _write(case.stage_a.parent / "freeze.json", doc)
    with pytest.raises(ValueError, match="fitted model hash differs"):
        aw.validate_reproducibility_manifest_against_stage_a(manifest_path, case.stage_a)


def test_tampered_environment_refused(case):
    """A changed environment (here the numpy version) refuses."""
    doc = _manifest_for_case(case)
    doc["environment"]["packages"]["numpy"] = "0.0.0-tampered"
    manifest_path = _write(case.stage_a.parent / "freeze.json", doc)
    with pytest.raises(ValueError, match="environment differs"):
        aw.validate_reproducibility_manifest_against_stage_a(manifest_path, case.stage_a)


# --- Break-it: symlink escape ----------------------------------------------


def test_symlink_escape_refused(case, tmp_path):
    """A symlink inside the freeze directory pointing at a valid
    manifest outside it resolves outside the record and refuses."""
    target = _write(tmp_path / "outside" / "freeze.json", _manifest_for_case(case))
    link = case.stage_a.parent / "freeze.json"
    os.symlink(target, link)
    assert link.is_symlink()
    with pytest.raises(ValueError, match="outside the frozen Stage A record"):
        aw.validate_reproducibility_manifest_against_stage_a(link, case.stage_a)


# --- Break-it: manifest from a different freeze ----------------------------


def test_manifest_from_different_freeze_refused(case, other_case):
    """A manifest that is genuinely valid for a different freeze --
    it validates against its own Stage A -- refuses against this
    one, because the fitted model differs. The file is placed inside
    this freeze's directory so the path check passes and the hash
    check is the one that refuses."""
    other_manifest = _manifest_for_case(other_case)
    assert other_manifest["fitted_model_sha256"] != _manifest_for_case(case)["fitted_model_sha256"]
    # Sanity: the other manifest really is valid for its own freeze.
    other_path = _write(other_case.stage_a.parent / "freeze.json", other_manifest)
    aw.validate_reproducibility_manifest_against_stage_a(other_path, other_case.stage_a)
    # Against this freeze it refuses.
    manifest_path = _write(case.stage_a.parent / "freeze.json", other_manifest)
    with pytest.raises(ValueError, match="fitted model hash differs"):
        aw.validate_reproducibility_manifest_against_stage_a(manifest_path, case.stage_a)


# --- CLI wiring --------------------------------------------------------------


def test_cli_refuses_mismatched_manifest_with_handoff(case, tmp_path):
    """CLI end to end: the official command with a manifest outside
    the frozen record refuses with a non-zero exit before the
    handoff is built, and writes no analysis output."""
    manifest_path = _write(tmp_path / "elsewhere" / "freeze.json", _manifest_for_case(case))
    result = subprocess.run(
        [
            sys.executable, "-m", "om_lab.analyze_width",
            "--records", str(case.records_path),
            "--population", "confirmatory",
            "--stage-a", str(case.stage_a),
            "--stage-b", str(case.stage_b),
            "--test-run-manifest", str(tmp_path / "does-not-exist.json"),
            "--combine-manifest", str(tmp_path / "does-not-exist.json"),
            "--reproducibility-manifest", str(manifest_path),
            "--out-dir", str(tmp_path / "out"),
        ],
        cwd=_LAB_DIR,
        capture_output=True,
        text=True,
        timeout=600,
    )
    assert result.returncode != 0
    assert "outside the frozen Stage A record" in result.stderr
    assert not (tmp_path / "out" / "width_analysis.json").exists()
