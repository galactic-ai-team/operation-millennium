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


def _stub_python(path: Path, *, version: str, stdlib_ok: bool) -> None:
    """A fake python: reports `version`; the stdlib check passes iff `stdlib_ok`.

    Models a real interpreter as far as the setup script can tell: the
    script only runs `python -c "import sys; ..."` (version) and
    `python -c "import encodings, ensurepip"` (stdlib).
    """
    ok = "exit 0" if stdlib_ok else "exit 1"
    path.write_text(
        "#!/bin/sh\n"
        "# Fake python for selection tests: reports the given version;\n"
        "# the stdlib check passes only when stdlib_ok.\n"
        'case "$*" in\n'
        f'  *"import encodings"*) {ok} ;;\n'
        f'  *"import sys"*) echo "{version}" ;;\n'
        f'  *) echo "Python {version}" ;;\n'
        "esac\n",
        encoding="utf-8",
    )
    path.chmod(0o755)


def _run_setup(
    *,
    path_env: str,
    home: Path,
    root: Path,
    extra_env: dict | None = None,
) -> subprocess.CompletedProcess:
    """Run the setup script with a controlled PATH and HOME.

    HOME is pointed at tmp, so nothing the script (or uv) does can touch
    the user's real home. The root must already exist (the script
    requires it). `extra_env` carries the test hook (selection or
    install), which stops the script before it builds anything heavy.
    """
    env = dict(os.environ)
    env["PATH"] = path_env
    env["HOME"] = str(home)
    env.pop("OM_FORCE_PYTHON_SOURCE", None)
    if extra_env:
        env.update(extra_env)
    root.mkdir(parents=True, exist_ok=True)
    # Resolve bash from the test process's PATH: the controlled PATH
    # handed to the script may not contain it (the uv test's PATH is
    # stub + tool dirs only), and subprocess resolves the executable
    # against the child's env PATH.
    import shutil

    bash = shutil.which("bash")
    assert bash is not None, "this test needs bash on PATH"
    return subprocess.run(
        [bash, str(SETUP_SCRIPT), "--root", str(root)],
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        text=True,
        timeout=300,
        env=env,
    )


def _selected_python(stdout: str) -> str:
    selected = [
        line for line in stdout.splitlines()
        if line.startswith("selected python: ")
    ]
    assert len(selected) == 1, stdout
    return selected[0].removeprefix("selected python: ")


def test_setup_skips_broken_symlink_python(tmp_path):
    """A symlinked python with a broken stdlib is skipped, not used.

    Regression test for Lumi's box (2026-11-28): ~/.local/bin/python3.12
    was a symlink left by an earlier uv install; the script took it
    because it reported 3.12.3, and the venv made from it had no
    stdlib (ensurepip: "No module named 'encodings'").

    Hermetic: PATH carries a broken python3.12 first, a good one
    second, then the host PATH. The test assumes nothing about the
    host's python3.12 (on CI it is 3.12.16, not 3.12.3): the good stub
    is selected before the host python is ever reached.
    """
    broken_dir = tmp_path / "brokenbin"
    good_dir = tmp_path / "goodbin"
    broken_dir.mkdir()
    good_dir.mkdir()
    broken_stub = tmp_path / "broken-python.sh"
    good_stub = tmp_path / "good-python.sh"
    _stub_python(broken_stub, version="3.12.3", stdlib_ok=False)
    _stub_python(good_stub, version="3.12.3", stdlib_ok=True)
    (broken_dir / "python3.12").symlink_to(broken_stub)
    good_link = good_dir / "python3.12"
    good_link.symlink_to(good_stub)
    expected = os.path.realpath(good_link)
    proc = _run_setup(
        path_env=os.pathsep.join(
            [str(broken_dir), str(good_dir), os.environ["PATH"]]
        ),
        home=tmp_path / "home",
        root=tmp_path / "root",
        extra_env={"OM_STOP_AFTER_PYTHON_SELECTION": "1"},
    )
    assert proc.returncode == 0, proc.stdout + proc.stderr
    assert "skipping" in proc.stdout and str(broken_dir / "python3.12") in proc.stdout, (
        "the broken candidate must be named as skipped, not passed over silently:\n"
        + proc.stdout
    )
    assert _selected_python(proc.stdout) == expected, proc.stdout


def test_setup_selects_good_python_without_stub(tmp_path):
    """Control: with no broken candidate, selection picks the good 3.12.3.

    Hermetic: the only 3.12.3 the script can reach before the host PATH
    is the good stub, so the result does not depend on the host python.
    """
    good_dir = tmp_path / "goodbin"
    good_dir.mkdir()
    good_stub = tmp_path / "good-python.sh"
    _stub_python(good_stub, version="3.12.3", stdlib_ok=True)
    good_link = good_dir / "python3.12"
    good_link.symlink_to(good_stub)
    expected = os.path.realpath(good_link)
    proc = _run_setup(
        path_env=os.pathsep.join([str(good_dir), os.environ["PATH"]]),
        home=tmp_path / "home",
        root=tmp_path / "root",
        extra_env={"OM_STOP_AFTER_PYTHON_SELECTION": "1"},
    )
    assert proc.returncode == 0, proc.stdout + proc.stderr
    assert _selected_python(proc.stdout) == expected, proc.stdout


def _roomy_tmp_dir(prefix: str) -> Path:
    """A temp dir with room for a ~200 MB uv install.

    pytest's tmp_path lives on /tmp, which on some boxes is a small
    tmpfs (512 MB here). Prefer the user's workspace (big disk) when
    it exists and has room; otherwise fall back to the system temp
    dir. Raises if no candidate has 500 MB free.
    """
    import shutil
    import tempfile

    candidates = [Path.home() / "workspace", Path(tempfile.gettempdir())]
    for base in candidates:
        if base.is_dir() and os.access(base, os.W_OK):
            if shutil.disk_usage(base).free > 500 * 1024 * 1024:
                return Path(tempfile.mkdtemp(prefix=prefix, dir=base))
    raise RuntimeError("no temp dir with 500 MB free for the uv install test")


def test_setup_uv_install_leaves_home_untouched(tmp_path):
    """`uv python install` via the script writes nothing to ~/.local/bin.

    Regression test for the PR #44 CI failure: the script's uv fallback
    created ~/.local/bin/python3.12 (uv's default bin dir), a symlink
    into a pytest tmp dir that went stale and then poisoned later
    interpreter selection — the same leak that made the stale symlink
    on Lumi's box. The script now passes --no-bin, and the test runs
    with HOME pointed at tmp: the install must land inside the root,
    and neither the tmp HOME nor the real ~/.local/bin may gain a
    python entry.

    The install needs ~200 MB, so its root and HOME live in a roomy
    temp dir (see `_roomy_tmp_dir`), not on pytest's /tmp tmp_path;
    the dir is removed afterwards.
    """
    import shutil

    scratch = _roomy_tmp_dir("om-test-uv-")
    try:
        _uv_install_leaves_home_untouched(scratch)
    finally:
        shutil.rmtree(scratch, ignore_errors=True)


def _uv_install_leaves_home_untouched(scratch: Path) -> None:
    import shutil

    # Snapshot the real ~/.local/bin before the run.
    real_local_bin = Path.home() / ".local" / "bin"
    before = (
        sorted(p.name for p in real_local_bin.iterdir())
        if real_local_bin.is_dir()
        else None
    )
    # A PATH with no usable 3.12.3 anywhere: wrong-version stubs for
    # every python name, plus a dir of symlinks to the tools the script
    # needs. The host PATH is NOT included, so the host python (whatever
    # version it is) cannot be reached.
    stub_dir = scratch / "stubbin"
    tool_dir = scratch / "toolbin"
    stub_dir.mkdir()
    tool_dir.mkdir()
    for name in ("python3.12", "python3", "python"):
        _stub_python(stub_dir / name, version="3.12.16", stdlib_ok=False)
    for tool in (
        "git", "gcc", "cc", "curl", "wget", "readlink", "sha256sum",
        "tar", "gzip", "find", "head", "cut", "mkdir", "cp", "chmod",
        "rm", "uname", "dirname",
    ):
        found = shutil.which(tool)
        if found is not None:
            (tool_dir / tool).symlink_to(found)
    fake_home = scratch / "home"
    fake_home.mkdir()
    root = scratch / "root"
    proc = _run_setup(
        path_env=os.pathsep.join([str(stub_dir), str(tool_dir)]),
        home=fake_home,
        root=root,
        extra_env={"OM_STOP_AFTER_PYTHON_INSTALL": "1"},
    )
    assert proc.returncode == 0, proc.stdout + proc.stderr
    installed = [
        line for line in proc.stdout.splitlines()
        if line.startswith("installed python: ")
    ]
    assert len(installed) == 1, proc.stdout
    selected = installed[0].removeprefix("installed python: ")
    assert selected.startswith(str(root)), proc.stdout
    # The installed python is real: it reports 3.12.3.
    check = subprocess.run(
        [selected, "-c",
         "import sys; print('.'.join(map(str, sys.version_info[:3])))"],
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        text=True,
        timeout=60,
    )
    assert check.returncode == 0, check.stderr
    assert check.stdout.strip() == "3.12.3", check.stdout
    # Nothing was written to either HOME's .local/bin.
    fake_bin = fake_home / ".local" / "bin"
    if fake_bin.is_dir():
        assert not any(
            p.name.startswith("python") for p in fake_bin.iterdir()
        ), sorted(p.name for p in fake_bin.iterdir())
    after = (
        sorted(p.name for p in real_local_bin.iterdir())
        if real_local_bin.is_dir()
        else None
    )
    assert after == before, (
        f"the real ~/.local/bin changed during the run: before={before}, after={after}"
    )
