#!/usr/bin/env python3
"""Check a Python environment against the Gate E canonical environment.

Canonical table: docs/phase4/GATE_E_CHECKLIST.md section 1 (Ace's decision,
"adopt Nova's environment as the canonical configuration"):

    Python            CPython 3.12.3
    NumPy             2.5.5
    PySAT             1.9.dev25
    Reference solver  CaDiCaL ``cd195`` (CaDiCaL 1.9.5 through PySAT)
    Other deps        complete frozen inventory (lab/constraints-om-c001-r2.txt)
    DRAT-trim         pinned executable hash, built from a pinned source commit
    Platform          Linux x86_64 (lab/constraints-om-c001-r2.txt header)

Run parameters from the same table (workers 4, watchdog 600 s, max attempts 3,
branch budget 10,000, certificate retention required) are NOT checked here:
they are runner arguments, enforced by the runner's confirmatory guards and
recorded in the run manifest, not properties of the environment.

Usage (from the repo root, or anywhere with the paths given)::

    python lab/env/check_canonical_env.py --venv /workspace/om-canonical-venv
    python lab/env/check_canonical_env.py --venv /workspace/om-canonical-venv --report-only
    python lab/env/check_canonical_env.py --python /path/to/python --drat-trim /path/to/drat-trim

The checker writes a JSON environment record (default:
``<venv>/environment-record.json``) and prints a one-line-per-check report.
Strict mode (default) exits non-zero if anything differs from the table.
``--report-only`` always exits 0 and prints what is missing instead: that is
the mode the test suite uses, so CI stays green on boxes without drat-trim.

The checker never touches the confirmatory population: the only solver
probes are two synthetic 2-variable formulas ([[1], [-1]] and its 4-clause
sibling). No registered instance (train or test) is generated, run or read.

Claim level of everything this script reports: Empirical Observation (it
measures the environment it is run against; it proves nothing about P vs NP).
"""

from __future__ import annotations

import argparse
import hashlib
import json
import os
import platform
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path

# --- The canonical table (GATE_E_CHECKLIST.md section 1) -------------------
EXPECTED_PYTHON = "3.12.3"
EXPECTED_NUMPY = "2.5.5"
EXPECTED_PYSAT = "1.9.dev25"
EXPECTED_CADICAL_BACKEND = "cd195"
EXPECTED_CADICAL_VERSION = "1.9.5"
EXPECTED_PLATFORM_SYSTEM = "Linux"
EXPECTED_PLATFORM_MACHINE = "x86_64"

# DRAT-trim pin. The source commit is the HEAD of the tree Nova built the
# items 6-9 binary from (2026-11-28): a clone of
# https://github.com/marijnheule/drat-trim at commit 2e3b2dc0 (the repo's
# only commit; origin/master == HEAD). Two binaries exist from that commit
# and both verify proofs; they differ ONLY in the C-standard flag used:
#   gcc drat-trim.c -O2 -o drat-trim             -> sha256 fcc6f026... (Nova's
#                                                 items 6-9 binary, built
#                                                 by hand on Nov 28; verified
#                                                 by byte-identical rebuild)
#   gcc drat-trim.c -std=c99 -O2 -o drat-trim    -> sha256 92f0aa... (the
#                                                 Makefile's command; what
#                                                 setup_canonical_env.sh
#                                                 builds)
# The executable hash is recorded as evidence; it is NOT required to equal
# Nova's hash on another box, because the binary depends on the local C
# compiler and flags (same source, same Makefile, different gcc can give
# different bytes — and here even the same gcc gives different bytes under
# a different -std flag). What is pinned is the SOURCE commit; the
# executable hash is what lets two boxes compare what they actually built.
# Pass --expect-drat-trim-sha256 to require a specific executable hash as well.
DRAT_TRIM_REPO = "https://github.com/marijnheule/drat-trim"
DRAT_TRIM_COMMIT = "2e3b2dc0ecf938addbd779d42877b6ed69d9a985"

# Every entry of lab/constraints-om-c001-r2.txt must be present at its pinned
# version (checked from `pip freeze` of the target venv).
CONSTRAINTS = {
    "python-sat": "1.9.dev25",
    "numpy": "2.5.5",
    "matplotlib": "3.11.2",
    "pytest": "9.2.0",
    "contourpy": "1.4.0",
    "cycler": "0.12.1",
    "fonttools": "4.68.0",
    "kiwisolver": "1.5.1",
    "packaging": "26.4",
    "pillow": "13.0.0",
    "pyparsing": "3.3.3",
    "python-dateutil": "4.0.0",
    "six": "1.17.0",
    "iniconfig": "2.3.1",
    "pluggy": "1.7.0",
    "Pygments": "2.21.0",
    "tzdata": "2026.6",
    "setuptools": "84.2.1",
    "wheel": "0.48.0",
}


def _sha256_file(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def _run_target(python: str, code: str) -> subprocess.CompletedProcess:
    """Run `code` (stdin script) under the target interpreter; stdlib only."""
    return subprocess.run(
        [python, "-"],
        input=code.encode("utf-8"),
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        timeout=120,
    )


_TARGET_PROBE = r"""
import json, sys
out = {"python": sys.version.split()[0], "implementation": sys.implementation.name}
try:
    import numpy
    out["numpy"] = numpy.__version__
except Exception as exc:
    out["numpy"] = None
    out["numpy_error"] = f"{type(exc).__name__}: {exc}"
try:
    import pysat
    out["pysat"] = getattr(pysat, "__version__", None)
except Exception as exc:
    out["pysat"] = None
    out["pysat_error"] = f"{type(exc).__name__}: {exc}"
try:
    from pysat.solvers import Cadical195
    out["cadical_class"] = "pysat.solvers.Cadical195"
    doc = (Cadical195.__doc__ or "")
    out["cadical_docstring"] = doc.strip().splitlines()[0] if doc.strip() else ""
    # Synthetic probes only: no registered instance is involved.
    with Cadical195(bootstrap_with=[[1], [-1]]) as s:
        out["cadical_probe_unsat"] = (s.solve() is False)
    with Cadical195(bootstrap_with=[[1, 2], [-1, 2], [1, -2], [-1, -2]]) as s:
        out["cadical_probe_unsat_4clause"] = (s.solve() is False)
except Exception as exc:
    out["cadical_class"] = None
    out["cadical_error"] = f"{type(exc).__name__}: {exc}"
try:
    import om_lab
    out["om_lab_file"] = getattr(om_lab, "__file__", None)
except Exception as exc:
    out["om_lab_file"] = None
    out["om_lab_error"] = f"{type(exc).__name__}: {exc}"
print(json.dumps(out))
"""


def check_environment(
    *,
    python: str,
    drat_trim: Path | None,
    provenance: Path | None,
    expect_drat_trim_sha256: str | None,
) -> dict:
    mismatches: list[str] = []
    notes: list[str] = []

    record: dict = {
        "generated_utc": datetime.now(timezone.utc).isoformat(),
        "checker": "lab/env/check_canonical_env.py",
        "canonical_table": "docs/phase4/GATE_E_CHECKLIST.md section 1 (dev 85d3393)",
        "python": {"executable": python, "version": None, "implementation": None},
        "platform": {"system": platform.system(), "machine": platform.machine()},
        "numpy": None,
        "pysat": None,
        "cadical": {
            "backend": EXPECTED_CADICAL_BACKEND,
            "class": None,
            "version": None,
            "probe_unsat": None,
            "probe_unsat_4clause": None,
        },
        "pip": {"version": None, "freeze": []},
        "drat_trim": {
            "path": str(drat_trim) if drat_trim else None,
            "exists": False,
            "executable": False,
            "sha256": None,
            "source_repo": DRAT_TRIM_REPO,
            "source_commit": None,
            "compiler": None,
            "build_command": None,
            "cflags": None,
            "provenance_file": str(provenance) if provenance else None,
            "provenance_matches_binary": None,
        },
        "om_lab": {"file": None, "repo_commit": None},
        "mismatches": mismatches,
        "notes": notes,
        "passed": False,
    }

    if record["platform"]["system"] != EXPECTED_PLATFORM_SYSTEM:
        mismatches.append(
            f"platform system is {record['platform']['system']}, expected {EXPECTED_PLATFORM_SYSTEM}"
        )
    if record["platform"]["machine"] != EXPECTED_PLATFORM_MACHINE:
        mismatches.append(
            f"platform machine is {record['platform']['machine']}, expected {EXPECTED_PLATFORM_MACHINE}"
        )

    # --- Target interpreter: versions, CaDiCaL probe, om_lab import --------
    try:
        proc = _run_target(python, _TARGET_PROBE)
    except (OSError, subprocess.SubprocessError) as exc:
        mismatches.append(f"cannot run the target python {python}: {exc}")
        return record
    if proc.returncode != 0:
        mismatches.append(
            f"target python {python} failed the version probe: "
            f"{proc.stderr.decode('utf-8', 'replace').strip()[:300]}"
        )
        return record
    try:
        probe = json.loads(proc.stdout.decode("utf-8"))
    except ValueError as exc:
        mismatches.append(f"target python probe returned unparseable output: {exc}")
        return record

    record["python"]["version"] = probe.get("python")
    record["python"]["implementation"] = probe.get("implementation")
    if probe.get("implementation") != "cpython":
        mismatches.append(
            f"python implementation is {probe.get('implementation')}, expected cpython"
        )
    if probe.get("python") != EXPECTED_PYTHON:
        mismatches.append(
            f"python version is {probe.get('python')}, expected {EXPECTED_PYTHON}"
        )

    record["numpy"] = probe.get("numpy")
    if probe.get("numpy") is None:
        mismatches.append(f"numpy is not importable: {probe.get('numpy_error')}")
    elif probe.get("numpy") != EXPECTED_NUMPY:
        mismatches.append(f"numpy is {probe.get('numpy')}, expected {EXPECTED_NUMPY}")

    record["pysat"] = probe.get("pysat")
    if probe.get("pysat") is None:
        mismatches.append(f"PySAT is not importable: {probe.get('pysat_error')}")
    elif probe.get("pysat") != EXPECTED_PYSAT:
        mismatches.append(f"PySAT is {probe.get('pysat')}, expected {EXPECTED_PYSAT}")

    cad = record["cadical"]
    cad["class"] = probe.get("cadical_class")
    doc = probe.get("cadical_docstring") or ""
    if EXPECTED_CADICAL_VERSION in doc:
        cad["version"] = EXPECTED_CADICAL_VERSION
    elif doc:
        cad["version"] = doc
    if probe.get("cadical_class") is None:
        mismatches.append(
            f"CaDiCaL {EXPECTED_CADICAL_BACKEND} is not importable: {probe.get('cadical_error')}"
        )
    else:
        if cad["version"] != EXPECTED_CADICAL_VERSION:
            mismatches.append(
                f"CaDiCaL docstring does not name {EXPECTED_CADICAL_VERSION}: {doc!r}"
            )
        cad["probe_unsat"] = probe.get("cadical_probe_unsat")
        cad["probe_unsat_4clause"] = probe.get("cadical_probe_unsat_4clause")
        if probe.get("cadical_probe_unsat") is not True:
            mismatches.append("CaDiCaL probe [[1], [-1]] did not return UNSAT")
        if probe.get("cadical_probe_unsat_4clause") is not True:
            mismatches.append(
                "CaDiCaL probe [[1,2],[-1,2],[1,-2],[-1,-2]] did not return UNSAT"
            )

    record["om_lab"]["file"] = probe.get("om_lab_file")
    if probe.get("om_lab_file") is None:
        notes.append(
            f"om_lab is not importable from the target python: {probe.get('om_lab_error')} "
            "(not a canonical-table row; the runner needs PYTHONPATH=lab or an editable install)"
        )
    else:
        lab_dir = Path(probe["om_lab_file"]).resolve().parent.parent
        git = subprocess.run(
            ["git", "-C", str(lab_dir), "rev-parse", "HEAD"],
            stdout=subprocess.PIPE, stderr=subprocess.DEVNULL, timeout=30,
        )
        if git.returncode == 0:
            record["om_lab"]["repo_commit"] = git.stdout.decode("utf-8").strip()

    # --- pip freeze: full inventory + pinned versions -----------------------
    freeze_proc = subprocess.run(
        [python, "-m", "pip", "freeze"],
        stdout=subprocess.PIPE, stderr=subprocess.PIPE, timeout=120,
    )
    if freeze_proc.returncode != 0:
        mismatches.append(
            f"`{python} -m pip freeze` failed: "
            f"{freeze_proc.stderr.decode('utf-8', 'replace').strip()[:300]}"
        )
    else:
        freeze_lines = [
            line.strip()
            for line in freeze_proc.stdout.decode("utf-8").splitlines()
            if line.strip()
        ]
        record["pip"]["freeze"] = freeze_lines
        frozen: dict[str, str] = {}
        for line in freeze_lines:
            if "==" in line and not line.startswith("-e "):
                name, _, version = line.partition("==")
                frozen[name.lower()] = version.strip()
        for name, expected in CONSTRAINTS.items():
            got = frozen.get(name.lower())
            if got is None:
                mismatches.append(f"pinned package {name}=={expected} is not installed")
            elif got != expected:
                mismatches.append(f"{name} is {got}, expected {expected}")
        pip_version_proc = subprocess.run(
            [python, "-m", "pip", "--version"],
            stdout=subprocess.PIPE, stderr=subprocess.DEVNULL, timeout=30,
        )
        if pip_version_proc.returncode == 0:
            record["pip"]["version"] = (
                pip_version_proc.stdout.decode("utf-8").strip().split()[1]
            )

    # --- drat-trim: existence, executable hash, pinned source commit --------
    dt = record["drat_trim"]
    if drat_trim is None:
        mismatches.append("no drat-trim path given (canonical table requires DRAT-trim)")
    elif not drat_trim.exists():
        mismatches.append(f"drat-trim not found at {drat_trim}")
    else:
        dt["exists"] = True
        dt["executable"] = os.access(drat_trim, os.X_OK)
        if not dt["executable"]:
            mismatches.append(f"drat-trim at {drat_trim} is not executable")
        try:
            dt["sha256"] = _sha256_file(drat_trim)
        except OSError as exc:
            mismatches.append(f"cannot hash drat-trim at {drat_trim}: {exc}")
        if expect_drat_trim_sha256 and dt["sha256"] != expect_drat_trim_sha256:
            mismatches.append(
                f"drat-trim sha256 is {dt['sha256']}, expected {expect_drat_trim_sha256}"
            )
        prov_path = provenance or drat_trim.with_name(drat_trim.name + ".provenance.json")
        dt["provenance_file"] = str(prov_path)
        if not prov_path.exists():
            mismatches.append(
                f"drat-trim provenance file is missing: {prov_path} "
                "(build drat-trim with lab/env/setup_canonical_env.sh, which writes it)"
            )
        else:
            try:
                prov = json.loads(prov_path.read_text(encoding="utf-8"))
            except (OSError, ValueError) as exc:
                mismatches.append(f"cannot read drat-trim provenance file {prov_path}: {exc}")
            else:
                dt["source_repo"] = prov.get("repo", DRAT_TRIM_REPO)
                dt["source_commit"] = prov.get("commit")
                # Which compiler + flags built the binary (Gate E item 4,
                # gcc 14 fix): recorded from the provenance file when the
                # build wrote them. Their absence is a note, not a
                # mismatch — provenance files written before the fix do
                # not have them, and the binary is still identified by
                # its source commit + executable hash.
                dt["compiler"] = prov.get("compiler") or prov.get("gcc")
                dt["build_command"] = prov.get("build_command")
                dt["cflags"] = prov.get("cflags")
                if dt["compiler"] is None and dt["build_command"] is None:
                    notes.append(
                        "drat-trim provenance does not record the compiler "
                        "or build flags (built before the gcc 14 fix; "
                        "re-run lab/env/setup_canonical_env.sh to record them)"
                    )
                if prov.get("repo") not in (None, DRAT_TRIM_REPO):
                    mismatches.append(
                        f"drat-trim source repo is {prov.get('repo')}, expected {DRAT_TRIM_REPO}"
                    )
                if prov.get("commit") != DRAT_TRIM_COMMIT:
                    mismatches.append(
                        f"drat-trim source commit is {prov.get('commit')}, "
                        f"expected pinned {DRAT_TRIM_COMMIT}"
                    )
                recorded_sha = prov.get("binary_sha256")
                if recorded_sha is not None and dt["sha256"] is not None:
                    dt["provenance_matches_binary"] = recorded_sha == dt["sha256"]
                    if not dt["provenance_matches_binary"]:
                        mismatches.append(
                            "drat-trim provenance binary_sha256 does not match "
                            "the executable on disk (the binary was replaced after the build)"
                        )

    record["passed"] = not mismatches
    return record


def _print_report(record: dict) -> None:
    print(f"canonical environment check ({record['checker']})")
    print(f"  python: {record['python']['version']} "
          f"({record['python']['implementation']}, {record['python']['executable']})")
    print(f"  platform: {record['platform']['system']} {record['platform']['machine']}")
    print(f"  numpy: {record['numpy']}  PySAT: {record['pysat']}")
    cad = record["cadical"]
    print(f"  CaDiCaL: backend={cad['backend']} class={cad['class']} "
          f"version={cad['version']} probe_unsat={cad['probe_unsat']}")
    dt = record["drat_trim"]
    print(f"  drat-trim: path={dt['path']} sha256={dt['sha256']} "
          f"source_commit={dt['source_commit']}")
    if dt.get("compiler") or dt.get("build_command"):
        print(f"  drat-trim build: {dt.get('compiler')} :: {dt.get('build_command')}")
    print(f"  pip freeze: {len(record['pip']['freeze'])} entries")
    print(f"  om_lab: {record['om_lab']['file']}")
    for note in record["notes"]:
        print(f"  note: {note}")
    if record["mismatches"]:
        print(f"  MISMATCHES ({len(record['mismatches'])}):")
        for mismatch in record["mismatches"]:
            print(f"    - {mismatch}")
        print("  canonical environment: NOT OK")
    else:
        print("  canonical environment: OK")


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Check an environment against the Gate E canonical table."
    )
    parser.add_argument("--venv", default=None,
                        help="canonical venv dir (default: $OM_CANONICAL_ENV_ROOT/om-canonical-venv, else /workspace/om-canonical-venv)")
    parser.add_argument("--python", default=None,
                        help="python executable to check (overrides --venv)")
    parser.add_argument("--drat-trim", default=None,
                        help="drat-trim executable (default: $OM_CANONICAL_ENV_ROOT/drat-trim, else /workspace/drat-trim)")
    parser.add_argument("--provenance", default=None,
                        help="drat-trim provenance JSON (default: <drat-trim>.provenance.json)")
    parser.add_argument("--out", default=None,
                        help="where to write the JSON record (default: <venv>/environment-record.json)")
    parser.add_argument("--expect-drat-trim-sha256", default=None,
                        help="additionally require this drat-trim executable sha256")
    parser.add_argument("--report-only", action="store_true",
                        help="always exit 0; print what is missing instead of failing")
    args = parser.parse_args(argv)

    env_root = os.environ.get("OM_CANONICAL_ENV_ROOT", "/workspace")
    venv = Path(args.venv) if args.venv else Path(env_root) / "om-canonical-venv"
    python = args.python or str(venv / "bin" / "python")
    drat_trim = (
        Path(args.drat_trim)
        if args.drat_trim
        else Path(env_root) / "drat-trim"
    )
    out = Path(args.out) if args.out else venv / "environment-record.json"

    record = check_environment(
        python=python,
        drat_trim=drat_trim,
        provenance=Path(args.provenance) if args.provenance else None,
        expect_drat_trim_sha256=args.expect_drat_trim_sha256,
    )
    _print_report(record)
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(record, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    print(f"  record written to {out}")
    if record["passed"]:
        return 0
    return 0 if args.report_only else 1


if __name__ == "__main__":
    raise SystemExit(main())
