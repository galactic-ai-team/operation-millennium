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
