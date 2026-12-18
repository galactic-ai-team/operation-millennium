#!/usr/bin/env bash
# Set up the Gate E canonical environment (docs/phase4/GATE_E_CHECKLIST.md §1).
#
#   lab/env/setup_canonical_env.sh [--root DIR] [--force]
#
# Builds, under a single root (default $OM_CANONICAL_ENV_ROOT, else
# /workspace):
#   om-canonical-venv/   a CPython 3.12.3 venv with the pinned dependencies
#                         from lab/constraints-om-c001-r2.txt, installed with
#                         --require-hashes
#   drat-trim            the DRAT-trim executable, built from the pinned
#                         upstream commit (see DRAT_TRIM_COMMIT below)
#                         by compiling drat-trim.c directly with gcc -O2
#                         (the upstream Makefile is NOT used: it hardcodes
#                         -std=c99, which fails on gcc 14, and ignores
#                         CFLAGS — see the build section below)
#   drat-trim-src/       the drat-trim source tree (pinned commit)
#   drat-trim.provenance.json
#                         {repo, commit, binary_sha256, built_utc, gcc,
#                          compiler, build_command, cflags}
#   environment-record.json
#                         written by lab/env/check_canonical_env.py at the end
#
# Everything the script writes lives under the root: venv, pip cache,
# uv cache, uv-managed Pythons, drat-trim source and binary. It writes
# nothing outside the root (no ~/.cache, no ~/.pyenv, no /tmp). If the
# root does not exist or is not writable, the script fails loudly and
# tells you to set OM_CANONICAL_ENV_ROOT.
#
# Python 3.12.3 is found in this order:
#   1. a `python3.12` / `python3` / `python` on PATH that reports exactly
#      3.12.3 AND whose stdlib imports (encodings, ensurepip). Each
#      candidate is resolved to its real path first: a bare symlink
#      left by an earlier uv install (e.g. ~/.local/bin/python3.12)
#      reports the version when run directly, but a venv made from it
#      records home=<the symlink's directory> and then cannot find
#      the stdlib ("No module named 'encodings'" from ensurepip).
#      A candidate that fails either check is skipped; every match on
#      PATH is tried before falling through to uv.
#   2. uv (standalone 0.13.10, downloaded into the root, hash-verified):
#      `uv python install 3.12.3` into $ROOT/python (validated the
#      same way before the venv is made)
# pyenv is NOT implemented: uv covers the missing-interpreter case, and
# pinning a pyenv commit was not verified. If uv cannot run on the box,
# install CPython 3.12.3 yourself (free: python.org / deadsnakes) and
# re-run; the script will pick it up from PATH.
#
# The script fails loudly (non-zero exit, message on stderr) on any
# mismatch: wrong platform, no 3.12.3 available, a version that does not
# match the constraints, a hash that does not match, a drat-trim source
# commit that is not the pinned one, a CaDiCaL probe that does not return
# UNSAT, or the final checker (lab/env/check_canonical_env.py) failing.
# It never silently continues past a failed step.
#
# Test hook: OM_FORCE_PYTHON_SOURCE=uv forces the uv path even when a
# system 3.12.3 exists (exercises the downloader; not for normal use).
# Test hook: OM_STOP_AFTER_PYTHON_SELECTION=1 stops after interpreter
# selection and prints the chosen path (used by the test suite to test
# selection without building the whole environment).
# Test hook: OM_STOP_AFTER_PYTHON_INSTALL=1 stops after the uv install
# (only when the uv path was taken) and prints the installed path (used
# by the test suite to test the uv install without building the whole
# environment).
#
# Claim level: the script's outputs are Empirical Observation (it measures
# and records the environment it builds). Nothing here claims anything
# about P vs NP.

set -euo pipefail

# --- Pins -----------------------------------------------------------------
EXPECTED_PYTHON="3.12.3"
DRAT_TRIM_REPO="https://github.com/marijnheule/drat-trim"
DRAT_TRIM_COMMIT="2e3b2dc0ecf938addbd779d42877b6ed69d9a985"
UV_VERSION="0.13.10"
UV_TARBALL_SHA256="bf65ac1a0af10f92c522d91ac096c7c0a39657647b155577e7836c2cbbb4526c"
UV_URL="https://github.com/astral-sh/uv/releases/download/${UV_VERSION}/uv-x86_64-unknown-linux-gnu.tar.gz"

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
REPO_ROOT="$(cd "${SCRIPT_DIR}/../.." && pwd)"
LAB_DIR="${REPO_ROOT}/lab"
CONSTRAINTS="${LAB_DIR}/constraints-om-c001-r2.txt"
REQUIREMENTS="${LAB_DIR}/requirements.txt"
CHECKER="${LAB_DIR}/env/check_canonical_env.py"

ROOT="${OM_CANONICAL_ENV_ROOT:-/workspace}"
FORCE=0
while [ $# -gt 0 ]; do
    case "$1" in
        --root) ROOT="$2"; shift 2 ;;
        --force) FORCE=1; shift ;;
        *) echo "usage: $0 [--root DIR] [--force]" >&2; exit 2 ;;
    esac
done

die() { echo "setup_canonical_env: ERROR: $*" >&2; exit 1; }
say() { echo "setup_canonical_env: $*"; }

# --- Root and platform ----------------------------------------------------
[ -d "${ROOT}" ] || die "root ${ROOT} does not exist; create it or set OM_CANONICAL_ENV_ROOT to a writable directory under your workspace"
[ -w "${ROOT}" ] || die "root ${ROOT} is not writable"
[ "$(uname -s)" = "Linux" ] || die "canonical platform is Linux x86_64; this box is $(uname -s)"
[ "$(uname -m)" = "x86_64" ] || die "canonical platform is Linux x86_64; this box is $(uname -m)"
[ -f "${CONSTRAINTS}" ] || die "constraints file not found: ${CONSTRAINTS}"
[ -f "${REQUIREMENTS}" ] || die "requirements file not found: ${REQUIREMENTS}"
[ -f "${CHECKER}" ] || die "checker not found: ${CHECKER}"
command -v git >/dev/null 2>&1 || die "git is required (to pin the drat-trim source commit)"
# make is deliberately NOT required: drat-trim.c is compiled directly
# with the C compiler (see the build section below); the upstream
# Makefile is not used.
command -v gcc >/dev/null 2>&1 || command -v cc >/dev/null 2>&1 || die "a C compiler (gcc/cc) is required (to build drat-trim); install build tools (free: build-essential) and re-run"
command -v curl >/dev/null 2>&1 || command -v wget >/dev/null 2>&1 || die "curl or wget is required (to fetch uv if Python 3.12.3 is missing)"

VENV="${ROOT}/om-canonical-venv"
DRAT_TRIM_BIN="${ROOT}/drat-trim"
DRAT_TRIM_SRC="${ROOT}/drat-trim-src"
PROVENANCE="${ROOT}/drat-trim.provenance.json"
RECORD="${ROOT}/environment-record.json"

if [ -e "${VENV}" ] && [ "${FORCE}" -eq 0 ]; then
    die "${VENV} already exists; remove it or re-run with --force"
fi
if [ -e "${DRAT_TRIM_BIN}" ] && [ "${FORCE}" -eq 0 ]; then
    die "${DRAT_TRIM_BIN} already exists; remove it (and ${DRAT_TRIM_SRC}) or re-run with --force"
fi

export PIP_CACHE_DIR="${ROOT}/pip-cache"
export UV_CACHE_DIR="${ROOT}/uv-cache"
export UV_PYTHON_INSTALL_DIR="${ROOT}/python"
export PIP_DISABLE_PIP_VERSION_CHECK=1
# Keep even ephemeral temp files (pip's wheel cache, etc.) under the root,
# so the script writes nothing outside it.
export TMPDIR="${ROOT}/tmp"
mkdir -p "${ROOT}/pip-cache" "${ROOT}/uv-cache" "${ROOT}/python" "${ROOT}/bin" "${ROOT}/tmp"

# --- Python 3.12.3 --------------------------------------------------------
python_version_of() { "$1" -c "import sys; print('.'.join(map(str, sys.version_info[:3])))" 2>/dev/null || echo ""; }

# python_usable <path>: resolve the interpreter to its real path and check
# it is a usable CPython 3.12.3. Prints the resolved path on success.
# Two checks, both needed (Lumi's box, 2026-11-28): the version check
# alone is not enough, and the path must be resolved before the venv is
# made. A bare symlink left by an earlier uv install (e.g.
# ~/.local/bin/python3.12) reports 3.12.3 when run directly, but a venv
# made from it records home=<the symlink's directory> and then cannot
# find the stdlib ("No module named 'encodings'" from ensurepip).
# Resolving first makes the venv's home the real install's bin dir.
# The stdlib check (`import encodings, ensurepip`) rejects an interpreter
# whose stdlib is missing or broken outright. A candidate that fails
# either check is skipped, never fatal by itself.
python_usable() {
    local raw="$1" real v
    real="$(readlink -f "${raw}" 2>/dev/null || echo "${raw}")"
    [ -x "${real}" ] || return 1
    v="$(python_version_of "${real}")"
    [ "${v}" = "${EXPECTED_PYTHON}" ] || return 1
    "${real}" -c "import encodings, ensurepip" >/dev/null 2>&1 || return 1
    printf '%s' "${real}"
    return 0
}

PYTHON_BIN=""
if [ "${OM_FORCE_PYTHON_SOURCE:-}" != "uv" ]; then
    for cand in python3.12 python3 python; do
        # type -a -P lists every match on PATH, in order: a broken
        # symlink early on PATH must not shadow a good interpreter
        # later on PATH. (bash's `command -v` has no -a flag, so it
        # cannot list all matches; `type -a -P` is the bash way.)
        while IFS= read -r raw; do
            [ -n "${raw}" ] || continue
            if real="$(python_usable "${raw}")"; then
                PYTHON_BIN="${real}"
                if [ "${real}" != "${raw}" ]; then
                    say "found usable CPython ${EXPECTED_PYTHON} on PATH: ${PYTHON_BIN} (resolved from ${raw})"
                else
                    say "found usable CPython ${EXPECTED_PYTHON} on PATH: ${PYTHON_BIN}"
                fi
                break 2
            fi
            say "skipping ${raw}: not a usable CPython ${EXPECTED_PYTHON} (wrong version, dangling, or stdlib does not import)"
        done < <(type -a -P "${cand}" 2>/dev/null || true)
    done
fi

if [ -z "${PYTHON_BIN}" ]; then
    say "no CPython ${EXPECTED_PYTHON} on PATH; installing it with uv ${UV_VERSION}"
    UV_BIN="${ROOT}/bin/uv"
    if [ ! -x "${UV_BIN}" ]; then
        TARBALL="${ROOT}/uv-${UV_VERSION}.tar.gz"
        if command -v curl >/dev/null 2>&1; then
            curl -sSL --max-time 120 -o "${TARBALL}" "${UV_URL}" \
                || die "failed to download uv ${UV_VERSION} from ${UV_URL}"
        else
            wget -q --timeout=120 -O "${TARBALL}" "${UV_URL}" \
                || die "failed to download uv ${UV_VERSION} from ${UV_URL}"
        fi
        GOT="$(sha256sum "${TARBALL}" | cut -d' ' -f1)"
        [ "${GOT}" = "${UV_TARBALL_SHA256}" ] \
            || die "uv tarball sha256 mismatch: got ${GOT}, expected ${UV_TARBALL_SHA256}"
        tar --no-same-owner -xzf "${TARBALL}" -C "${ROOT}" \
            || die "failed to extract uv tarball"
        cp "${ROOT}/uv-x86_64-unknown-linux-gnu/uv" "${UV_BIN}" \
            || die "uv binary not found in the extracted tarball"
        chmod +x "${UV_BIN}"
        rm -rf "${ROOT}/uv-x86_64-unknown-linux-gnu" "${TARBALL}"
        say "uv ${UV_VERSION} installed at ${UV_BIN} (sha256 verified)"
    fi
    # --no-bin: `uv python install` creates ~/.local/bin/python3.12 by
    # default, a symlink into this root that outlives it. When the root
    # is deleted the symlink goes stale, and a later run finds a
    # python3.12 on PATH that points into a deleted directory — the
    # leak that made the stale ~/.local/bin/python3.12 on Lumi's box
    # and the one CI hit in PR #44 (the symlink pointed into a pytest
    # tmp dir). The script finds the installed python with `find`
    # under $ROOT/python, so the bin symlink is never needed. Verified
    # 2026-11-28 with uv 0.13.10: default install creates
    # ~/.local/bin/python3.12; --no-bin leaves HOME completely empty.
    "${UV_BIN}" python install "${EXPECTED_PYTHON}" --no-bin \
        || die "uv failed to install CPython ${EXPECTED_PYTHON}"
    PYTHON_BIN="$(find "${ROOT}/python" -path "*/bin/python" -name python 2>/dev/null | head -n 1)"
    [ -n "${PYTHON_BIN}" ] || die "uv installed Python ${EXPECTED_PYTHON} but no bin/python was found under ${ROOT}/python"
    if ! real="$(python_usable "${PYTHON_BIN}")"; then
        die "uv-installed python at ${PYTHON_BIN} failed the version/stdlib check"
    fi
    PYTHON_BIN="${real}"
    say "uv installed CPython ${EXPECTED_PYTHON}: ${PYTHON_BIN}"
    # Test hook: stop after the uv install (see the header).
    if [ "${OM_STOP_AFTER_PYTHON_INSTALL:-}" = "1" ]; then
        echo "installed python: ${PYTHON_BIN}"
        exit 0
    fi
fi

# Test hook: stop after interpreter selection (see the header).
if [ "${OM_STOP_AFTER_PYTHON_SELECTION:-}" = "1" ]; then
    echo "selected python: ${PYTHON_BIN}"
    exit 0
fi

# --- Venv -----------------------------------------------------------------
if [ -e "${VENV}" ]; then
    say "--force: removing existing ${VENV}"
    rm -rf "${VENV}"
fi
"${PYTHON_BIN}" -m venv "${VENV}" || die "failed to create the venv at ${VENV}"
VENV_PY="${VENV}/bin/python"
v="$("${VENV_PY}" -c "import sys; print('.'.join(map(str, sys.version_info[:3])))" )"
[ "${v}" = "${EXPECTED_PYTHON}" ] \
    || die "venv python reports ${v}, expected ${EXPECTED_PYTHON}"
say "venv created at ${VENV} (CPython ${v})"

# --- Pinned dependencies, hash-verified ------------------------------------
say "installing the pinned set with --require-hashes"
# The constraints file is installed as a requirements file (-r), not as
# constraints (-c): pip 24.0 — the version a fresh `python -m venv` ships —
# does NOT honour --hash lines from a -c constraints file (verified
# 2026-11-28: it rejects the install as unpinned/unhashed), while pip 26.3
# does. Installing the same file with -r works on both, because --hash
# lines in a requirements file are honoured by every pip version. The
# file stays usable as -c with lab/requirements.txt as well.
"${VENV_PY}" -m pip install --require-hashes -r "${CONSTRAINTS}" \
    || die "hash-verified install of the pinned dependencies failed; see pip output above"

# --- om-lab (editable, from this checkout) ----------------------------------
say "installing om-lab editable from ${LAB_DIR}"
if ! "${VENV_PY}" -m pip install --no-build-isolation --require-hashes -e "${LAB_DIR}" 2>"${ROOT}/pip-om-lab-hashes.err"; then
    say "NOTE: this pip version does not accept --require-hashes for a local-directory install; retrying without it."
    say "All index packages above were already hash-verified; only the local om-lab install is unhashed."
    cat "${ROOT}/pip-om-lab-hashes.err" >&2
    "${VENV_PY}" -m pip install --no-build-isolation -e "${LAB_DIR}" \
        || die "editable install of om-lab failed"
fi
rm -f "${ROOT}/pip-om-lab-hashes.err"
"${VENV_PY}" -c "import om_lab; print('om_lab from:', om_lab.__file__)" \
    || die "om_lab is not importable from the new venv"

# --- drat-trim (pinned source commit) ---------------------------------------
if [ -d "${DRAT_TRIM_SRC}/.git" ]; then
    say "reusing existing drat-trim source tree at ${DRAT_TRIM_SRC}"
    (cd "${DRAT_TRIM_SRC}" && git fetch -q origin 2>/dev/null || true)
    REMOTE="$(cd "${DRAT_TRIM_SRC}" && git remote get-url origin 2>/dev/null || echo "")"
    [ "${REMOTE}" = "${DRAT_TRIM_REPO}" ] \
        || die "existing ${DRAT_TRIM_SRC} has remote ${REMOTE}, expected ${DRAT_TRIM_REPO}; remove it or re-run with --force after deleting it"
else
    if [ -e "${DRAT_TRIM_SRC}" ]; then
        [ "${FORCE}" -eq 1 ] || die "${DRAT_TRIM_SRC} exists but is not a git checkout; remove it or re-run with --force"
        rm -rf "${DRAT_TRIM_SRC}"
    fi
    say "cloning drat-trim from ${DRAT_TRIM_REPO}"
    git clone -q "${DRAT_TRIM_REPO}" "${DRAT_TRIM_SRC}" \
        || die "failed to clone ${DRAT_TRIM_REPO}"
fi
(cd "${DRAT_TRIM_SRC}" && git checkout -q "${DRAT_TRIM_COMMIT}") \
    || die "failed to check out pinned drat-trim commit ${DRAT_TRIM_COMMIT}"
HEAD="$(cd "${DRAT_TRIM_SRC}" && git rev-parse HEAD)"
[ "${HEAD}" = "${DRAT_TRIM_COMMIT}" ] \
    || die "drat-trim HEAD is ${HEAD}, expected pinned ${DRAT_TRIM_COMMIT}"
(cd "${DRAT_TRIM_SRC}" && git status --porcelain | grep -q .) \
    && die "drat-trim source tree at ${DRAT_TRIM_COMMIT} is dirty; refusing to build from a modified tree"
say "drat-trim source at pinned commit ${DRAT_TRIM_COMMIT} (clean)"
# Build drat-trim.c directly with the C compiler instead of the upstream
# Makefile. The Makefile hardcodes `gcc drat-trim.c -std=c99 -O2` and
# ignores CFLAGS, so it cannot be fixed by passing flags: on gcc 14,
# -std=c99 makes the implicit declaration of getc_unlocked an error
# (gcc 14 promotes it; strict c99 also hides the POSIX declaration),
# which is exactly the failure Lumi hit on gcc 14.2.0. `gcc drat-trim.c
# -O2` builds on gcc 13 and gcc 14 alike and is the exact command that
# built the items 6-9 binary. Verified hashes from commit 2e3b2dc0:
# gcc 13.3.0 -O2 -> fcc6f026...; gcc 14.2.0 -O2 -> b6974d09...;
# gcc 13.3.0 via the Makefile (-std=c99 -O2) -> 92f0aa... . All three
# verify proofs. The source commit is the pin; the executable hash is
# recorded evidence (see the provenance file and the checker).
if command -v gcc >/dev/null 2>&1; then CC_BIN=gcc; else CC_BIN=cc; fi
DRAT_BUILD_CMD="${CC_BIN} drat-trim.c -O2 -o drat-trim"
(cd "${DRAT_TRIM_SRC}" && "${CC_BIN}" drat-trim.c -O2 -o drat-trim) \
    || die "failed to build drat-trim from ${DRAT_TRIM_COMMIT}"
cp "${DRAT_TRIM_SRC}/drat-trim" "${DRAT_TRIM_BIN}" \
    || die "failed to copy the built drat-trim to ${DRAT_TRIM_BIN}"
chmod +x "${DRAT_TRIM_BIN}"
DRAT_SHA="$(sha256sum "${DRAT_TRIM_BIN}" | cut -d' ' -f1)"
GCC_VERSION="$("${CC_BIN}" --version | head -n 1)"
# Smoke-test the built binary on a synthetic 2-clause UNSAT formula (no
# registered instance is involved): it must print "s VERIFIED" and exit 0.
mkdir -p "${ROOT}/drat-trim-smoke"
printf 'p cnf 1 2\n1 0\n-1 0\n' > "${ROOT}/drat-trim-smoke/smoke.cnf"
printf '0\n' > "${ROOT}/drat-trim-smoke/smoke.drat"
"${DRAT_TRIM_BIN}" "${ROOT}/drat-trim-smoke/smoke.cnf" "${ROOT}/drat-trim-smoke/smoke.drat" \
    > "${ROOT}/drat-trim-smoke/smoke.out" 2>&1 \
    || die "built drat-trim failed its smoke test; see ${ROOT}/drat-trim-smoke/smoke.out"
grep -q "^s VERIFIED" <(tr -d '\r' < "${ROOT}/drat-trim-smoke/smoke.out") \
    || die "built drat-trim smoke test did not print 's VERIFIED'; see ${ROOT}/drat-trim-smoke/smoke.out"
say "drat-trim smoke test passed (synthetic [[1],[-1]] verified)"
"${VENV_PY}" - <<EOF || die "failed to write the drat-trim provenance file"
import json
json.dump({
    "repo": "${DRAT_TRIM_REPO}",
    "commit": "${DRAT_TRIM_COMMIT}",
    "binary_sha256": "${DRAT_SHA}",
    "built_utc": __import__("datetime").datetime.now(__import__("datetime").timezone.utc).isoformat(),
    "gcc": "${GCC_VERSION}",
    "compiler": "${GCC_VERSION}",
    "build_command": "${DRAT_BUILD_CMD}",
    "cflags": "-O2",
    "built_from": "${DRAT_TRIM_SRC}",
}, open("${PROVENANCE}", "w"), indent=2, sort_keys=True)
EOF
say "drat-trim built: ${DRAT_TRIM_BIN}"
say "drat-trim sha256: ${DRAT_SHA}"

# --- CaDiCaL cd195 through PySAT -------------------------------------------
say "checking CaDiCaL cd195 through PySAT"
"${VENV_PY}" - <<'EOF' || die "CaDiCaL cd195 check failed"
from pysat.solvers import Cadical195
print("CaDiCaL class:", Cadical195.__module__ + "." + Cadical195.__name__)
print("CaDiCaL docstring:", (Cadical195.__doc__ or "").strip().splitlines()[0])
with Cadical195(bootstrap_with=[[1], [-1]]) as s:
    assert s.solve() is False, "expected UNSAT on [[1], [-1]]"
print("CaDiCaL probe [[1], [-1]]: UNSAT (as expected)")
EOF

# --- Final verification: the checker, strict -------------------------------
say "running the canonical-environment checker (strict)"
"${VENV_PY}" "${CHECKER}" --venv "${VENV}" --drat-trim "${DRAT_TRIM_BIN}" --out "${RECORD}" \
    || die "checker failed; the environment does not match the Gate E section 1 table (see the report above)"
say "canonical environment is ready"
say "venv: ${VENV}"
say "drat-trim: ${DRAT_TRIM_BIN} (sha256 ${DRAT_SHA})"
say "environment record: ${RECORD}"
