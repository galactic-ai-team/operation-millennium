"""Canonical-environment checker: report-only test.

The checker (lab/env/check_canonical_env.py) has two modes. Strict mode
exits non-zero on any mismatch against the Gate E section 1 table; that is
what lab/env/setup_canonical_env.sh runs at the end of a build, and what a
human runs to verify a box. Report-only mode always exits 0 and prints
what is missing instead: that is the mode used here, so this file stays
green on boxes that do not (yet) have the canonical environment — Lumi's
box is CPython 3.13.5 with no drat-trim, and that must not turn CI red.

These tests pin the checker's *contract*, not the box's environment:
report-only exits 0, writes a well-formed record, and prints every
mismatch it records (never a silent skip); strict mode fails loudly when
drat-trim is absent. Nothing here executes a registered instance: the
checker only queries versions and runs two synthetic 2-variable solver
probes. Everything asserted is [Claim Level: Empirical Observation].
"""

from __future__ import annotations

import json
import os
import subprocess
import sys
from pathlib import Path

CHECKER = Path(__file__).resolve().parent.parent / "env" / "check_canonical_env.py"

REQUIRED_RECORD_KEYS = {
    "python", "numpy", "pysat", "cadical", "pip", "drat_trim",
    "mismatches", "passed",
}


def _run_checker(*args: str) -> subprocess.CompletedProcess:
    return subprocess.run(
        [sys.executable, str(CHECKER), *args],
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        text=True,
        timeout=180,
    )


def test_canonical_env_report_only_prints_what_is_missing(tmp_path):
    """Report-only mode: exit 0, a well-formed record, every mismatch printed."""
    out = tmp_path / "environment-record.json"
    args = [
        "--python", sys.executable,
        "--out", str(out),
        "--report-only",
    ]
    drat_trim = os.environ.get("OM_DRAT_TRIM")
    if drat_trim:
        args += ["--drat-trim", drat_trim]
    proc = _run_checker(*args)
    assert proc.returncode == 0, proc.stdout + proc.stderr
    assert out.exists(), "report-only mode must still write the JSON record"
    record = json.loads(out.read_text(encoding="utf-8"))
    assert REQUIRED_RECORD_KEYS <= record.keys(), sorted(record.keys())
    assert isinstance(record["mismatches"], list)
    assert isinstance(record["passed"], bool)
    assert record["passed"] == (not record["mismatches"])
    assert "canonical environment:" in proc.stdout
    if record["mismatches"]:
        # Never a silent skip: every recorded mismatch must be named in print.
        for mismatch in record["mismatches"]:
            assert mismatch in proc.stdout, (
                f"mismatch recorded but not printed: {mismatch!r}\n{proc.stdout}"
            )
    else:
        assert "canonical environment: OK" in proc.stdout


def test_canonical_env_strict_fails_without_drat_trim(tmp_path):
    """Strict mode fails loudly when drat-trim is absent (deterministic on any box)."""
    out = tmp_path / "environment-record.json"
    missing = tmp_path / "no-such-drat-trim"
    proc = _run_checker(
        "--python", sys.executable,
        "--drat-trim", str(missing),
        "--out", str(out),
    )
    assert proc.returncode != 0, proc.stdout + proc.stderr
    assert "drat-trim" in proc.stdout + proc.stderr
    assert out.exists(), "strict mode must still write the JSON record"
    record = json.loads(out.read_text(encoding="utf-8"))
    assert record["passed"] is False
    assert any("drat-trim" in m for m in record["mismatches"]), record["mismatches"]
    assert "canonical environment: NOT OK" in proc.stdout


def _write_fake_drat_trim(tmp_path, *, with_build_fields: bool):
    """A fake drat-trim binary + a matching provenance file.

    The binary is not executed by the checker (only hashed and checked
    for executability), so a synthetic file is enough to pin the
    record-carrying contract. Returns (binary path, record path).
    """
    import hashlib

    binary = tmp_path / "drat-trim"
    binary.write_bytes(b"fake drat-trim for the record contract test")
    binary.chmod(0o755)
    sha = hashlib.sha256(binary.read_bytes()).hexdigest()
    prov = {
        "repo": "https://github.com/marijnheule/drat-trim",
        "commit": "2e3b2dc0ecf938addbd779d42877b6ed69d9a985",
        "binary_sha256": sha,
    }
    if with_build_fields:
        prov["compiler"] = "gcc (test) 14.2.0"
        prov["build_command"] = "gcc drat-trim.c -O2 -o drat-trim"
        prov["cflags"] = "-O2"
    (tmp_path / "drat-trim.provenance.json").write_text(
        json.dumps(prov), encoding="utf-8"
    )
    return binary, tmp_path / "environment-record.json"


def test_canonical_env_record_carries_drat_trim_build(tmp_path):
    """The record carries the compiler + flags from the provenance file."""
    binary, out = _write_fake_drat_trim(tmp_path, with_build_fields=True)
    proc = _run_checker(
        "--python", sys.executable,
        "--drat-trim", str(binary),
        "--out", str(out),
        "--report-only",
    )
    assert proc.returncode == 0, proc.stdout + proc.stderr
    record = json.loads(out.read_text(encoding="utf-8"))
    dt = record["drat_trim"]
    assert dt["provenance_matches_binary"] is True
    assert dt["compiler"] == "gcc (test) 14.2.0"
    assert dt["build_command"] == "gcc drat-trim.c -O2 -o drat-trim"
    assert dt["cflags"] == "-O2"
    assert "drat-trim build:" in proc.stdout


def test_canonical_env_record_tolerates_old_provenance(tmp_path):
    """A provenance file without compiler/flags is a note, not a mismatch."""
    binary, out = _write_fake_drat_trim(tmp_path, with_build_fields=False)
    proc = _run_checker(
        "--python", sys.executable,
        "--drat-trim", str(binary),
        "--out", str(out),
        "--report-only",
    )
    assert proc.returncode == 0, proc.stdout + proc.stderr
    record = json.loads(out.read_text(encoding="utf-8"))
    dt = record["drat_trim"]
    assert dt["provenance_matches_binary"] is True
    assert dt["compiler"] is None
    assert dt["build_command"] is None
    assert dt["cflags"] is None
    assert not any("provenance" in m for m in record["mismatches"])
    assert any("compiler" in n for n in record["notes"]), record["notes"]


SETUP_SCRIPT = Path(__file__).resolve().parent.parent / "env" / "setup_canonical_env.sh"


def _stub_python(path: Path) -> None:
    """A fake `python3.12`: reports 3.12.3 but has no usable stdlib.

    Models the broken symlink Lumi hit (a bare symlink left by an
    earlier uv install): the version check passes, the stdlib check
    (`import encodings, ensurepip`) fails.
    """
    path.write_text(
        "#!/bin/sh\n"
        "# Fake CPython 3.12.3: right version, broken stdlib.\n"
        'case "$*" in\n'
        '  *"import encodings"*) exit 1 ;;\n'
        '  *"import sys"*) echo "3.12.3" ;;\n'
        '  *) echo "Python 3.12.3" ;;\n'
        "esac\n",
        encoding="utf-8",
    )
    path.chmod(0o755)


def _run_setup_selection(*, path_env: str, root: Path) -> subprocess.CompletedProcess:
    """Run the setup script only as far as interpreter selection.

    `OM_STOP_AFTER_PYTHON_SELECTION=1` makes the script print the
    chosen interpreter and exit before building anything, so this
    stays fast and offline.
    """
    env = dict(os.environ)
    env["PATH"] = path_env
    env["OM_STOP_AFTER_PYTHON_SELECTION"] = "1"
    env.pop("OM_FORCE_PYTHON_SOURCE", None)
    root.mkdir(parents=True, exist_ok=True)  # the script requires the root to exist
    return subprocess.run(
        ["bash", str(SETUP_SCRIPT), "--root", str(root)],
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        text=True,
        timeout=120,
        env=env,
    )


def test_setup_skips_broken_symlink_python(tmp_path):
    """A symlinked python with a broken stdlib is skipped, not used.

    Regression test for Lumi's box (2026-11-28): ~/.local/bin/python3.12
    was a symlink left by an earlier uv install; the script took it
    because it reported 3.12.3, and the venv made from it had no
    stdlib (ensurepip: "No module named 'encodings'"). The stub below
    is a symlink to a fake interpreter that reports 3.12.3 but fails
    the stdlib check; the script must skip it, say so, and select the
    real python3.12 later on PATH.
    """
    import shutil

    real = shutil.which("python3.12")
    assert real is not None, "this test needs a real python3.12 on PATH"
    expected = os.path.realpath(real)
    fakebin = tmp_path / "fakebin"
    fakebin.mkdir()
    stub = tmp_path / "stub-python.sh"
    _stub_python(stub)
    (fakebin / "python3.12").symlink_to(stub)
    proc = _run_setup_selection(
        path_env=os.pathsep.join([str(fakebin), os.environ["PATH"]]),
        root=tmp_path / "root",
    )
    assert proc.returncode == 0, proc.stdout + proc.stderr
    assert "skipping" in proc.stdout and str(fakebin / "python3.12") in proc.stdout, (
        "the broken candidate must be named as skipped, not passed over silently:\n"
        + proc.stdout
    )
    selected = [
        line for line in proc.stdout.splitlines()
        if line.startswith("selected python: ")
    ]
    assert len(selected) == 1, proc.stdout
    assert selected[0].removeprefix("selected python: ") == expected, proc.stdout
    assert str(fakebin) not in selected[0]


def test_setup_selects_real_python_without_stub(tmp_path):
    """Control: with no broken candidate, selection picks the real 3.12.3."""
    import shutil

    real = shutil.which("python3.12")
    assert real is not None, "this test needs a real python3.12 on PATH"
    expected = os.path.realpath(real)
    proc = _run_setup_selection(path_env=os.environ["PATH"], root=tmp_path / "root")
    assert proc.returncode == 0, proc.stdout + proc.stderr
    assert f"selected python: {expected}" in proc.stdout, proc.stdout
