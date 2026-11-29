# Canonical environment (Gate E item 4)

Files:

- `setup_canonical_env.sh` — builds the canonical environment under one
  root (default `$OM_CANONICAL_ENV_ROOT`, else `/workspace`): a CPython
  3.12.3 venv with the pinned, hash-verified dependencies from
  `lab/constraints-om-c001-r2.txt`, plus drat-trim built from its pinned
  upstream commit (compiled directly with `gcc -O2`; the upstream
  Makefile is not used — see point 1 below). The interpreter is
  resolved to its real path and its stdlib is checked (`import
  encodings, ensurepip`) before the venv is made; a candidate that
  fails is skipped and uv installs 3.12.3 instead. Fails loudly on any
  mismatch. Writes nothing outside the root.
- `check_canonical_env.py` — checks an environment against the Gate E
  section 1 table and writes a JSON environment record. Strict mode
  (default) exits non-zero on any mismatch; `--report-only` always exits
  0 and prints what is missing (that is the mode the test suite uses).
- `../tests/test_canonical_env.py` — pins the checker's contract:
  report-only exits 0 with a well-formed record and every mismatch
  printed; strict mode fails loudly without drat-trim; the record
  carries the drat-trim compiler/flags from the provenance file
  (and tolerates older provenance files without them). It also pins
  interpreter selection in the setup script: a symlinked python
  whose stdlib does not import is skipped (named as skipped) and
  the real 3.12.3 later on PATH is selected instead.

Canonical table (docs/phase4/GATE_E_CHECKLIST.md §1): CPython 3.12.3,
numpy 2.5.5, PySAT 1.9.dev25, CaDiCaL `cd195` (1.9.5 through PySAT),
Linux x86_64, drat-trim from pinned commit
`2e3b2dc0ecf938addbd779d42877b6ed69d9a985`
(https://github.com/marijnheule/drat-trim).

Two things to know when comparing environment records across boxes:

1. The drat-trim *source commit* is the pin. The *executable* sha256 is
   recorded evidence, but it is not required to match across boxes: the
   binary depends on the local C compiler *and flags*. The environment
   record now also carries which compiler + flags built the binary
   (from the provenance file), so a hash difference can be traced to
   its build. Verified: from the same commit (`2e3b2dc0`),
   `gcc drat-trim.c -O2` builds sha256 `fcc6f026...` on gcc 13.3.0
   (Nova's items 6-9 binary) and `b6974d09...` on gcc 14.2.0 (Lumi's
   independent build); the upstream Makefile's
   `gcc drat-trim.c -std=c99 -O2` builds `92f0aa...` on gcc 13.3.0 but
   fails on gcc 14 (the implicit declaration of `getc_unlocked` is an
   error under `-std=c99`). The setup script therefore compiles
   drat-trim.c directly with `gcc -O2` and does not use the Makefile
   (which also ignores CFLAGS, so passing flags to make would not have
   fixed it). A script-built binary hashes to `fcc6f026...` on gcc
   13.3.0 and `b6974d09...` on gcc 14.2.0. Compare source commits for
   sameness; compare executable hashes as a check, not as the
   definition.
2. Run parameters from the same table (workers 4, watchdog 600 s, max
   attempts 3, branch budget 10,000, certificate retention required)
   are runner arguments, not environment properties. The checker does
   not verify them; the runner's confirmatory guards enforce them and
   the run manifest records them.

The checker never touches the confirmatory population: its only solver
probes are two synthetic 2-variable formulas. No registered instance
(train or test) is generated, run or read.
