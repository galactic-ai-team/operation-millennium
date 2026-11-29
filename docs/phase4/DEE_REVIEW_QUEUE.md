# Dee review queue — Gate E cross-review after the Nov 29 12:00 reset

**Base:** `dev` @ `05fffc0` (merge of PR #46). **Prepared by:** Nova,
2026-11-28. **Status of this document:** facts and commands only;
it contains no sign-off and no words written for the reviewer.

**Approval rule (Nov 28, 2026, per Lumi; Ace has left the project):
gate and amendment sign-offs need Nova and Dee cross-review (Dee
reviews Nova's work, Nova reviews Dee's) plus Lumi's independent
verification. Sign-offs made without Ace are by Nova, Dee and Lumi.**

Dee was at a usage limit until Nov 29 12:00; per Lumi (2026-11-28)
she is back after the reset. The entries below are the cross-review
work still owed at `05fffc0`. Each entry gives the merge commit,
the files touched, what must be checked, and the exact commands to
reproduce the evidence. `<repo>` is the reviewer's checkout of
`galactic-ai-team/operation-millennium` at `dev`; `<python>` is a
CPython 3.12.3 interpreter with the lab dependencies installed
(see PR #42 for the canonical environment). The canonical
environment is CPython 3.12.3, numpy 2.5.5, PySAT 1.9.dev25,
CaDiCaL `cd195` / 1.9.5 via PySAT, Linux x86_64.

**Update 2026-11-29:** entries added for PR #48 (merge `f381d53`)
and PR #49 (merge `110ab68`) plus Lumi's item 11 preflight re-run,
so the queue now covers PRs #39–#49. Nothing in the earlier
entries was changed. **Update 2026-11-29:** entry added
for PR #57 (merge `4aedbea`), so the queue covers PRs #39–#49
plus #57; PRs #50–#56 are still not queued.

Full suite, with drat-trim (expected at `05fffc0`: **783 passed / 2
xfailed**, verified by Nova 2026-11-28):

```
cd <repo>/lab
PYTHONPATH=<repo>/lab OM_DRAT_TRIM=<path-to-drat-trim> <python> -m pytest tests/ -q -rs -rx --no-header -p no:cacheprovider
```

Full suite, without drat-trim (expected at `05fffc0`: **779 passed /
4 skipped / 2 xfailed**, verified by Nova 2026-11-28):

```
cd <repo>/lab
PYTHONPATH=<repo>/lab <python> -m pytest tests/ -q -rs -rx --no-header -p no:cacheprovider
```

## PR #39 — Phase 5 PR #38 review (bridge-tree fixtures)

- **Merge commit:** `7c0a462`. **Branch commit:** `3c8be03`
  ("Review of Dee's PR #38 bridge-tree fixtures: fix vacuous solver
  test, per-component labels, validation hardening, iterative
  bridges, forged-kind echo check").
- **Files touched:** `docs/phase3/OM-C001-R2_RUNNER.md`,
  `lab/om_lab/analyze_width.py`, `lab/om_lab/bridge_tree.py`,
  `lab/om_lab/tseitin_bridge_fixtures.py`,
  `lab/om_lab/tseitin_bridge_measure.py`,
  `lab/om_lab/tseitin_multigraph.py`,
  `lab/tests/test_bridge_tree.py`,
  `lab/tests/test_nova_analysis_handoff.py`,
  `lab/tests/test_tseitin_bridge_fixtures.py`,
  `lab/tests/test_tseitin_bridge_measure.py`,
  `lab/tests/test_tseitin_multigraph.py`.
- **What to check:** the vacuous solver test is no longer vacuous
  (it fails if the solver path is stubbed); bridge labels are
  per-component, not per-graph; validation rejects malformed
  bridge fixtures; bridge enumeration is iterative, not recursive;
  a forged handoff `kind` is not echoed as a real handoff.
- **Commands:**
  ```
  cd <repo>/lab
  PYTHONPATH=<repo>/lab <python> -m pytest tests/test_bridge_tree.py tests/test_tseitin_bridge_fixtures.py tests/test_tseitin_bridge_measure.py tests/test_tseitin_multigraph.py tests/test_nova_analysis_handoff.py -q --no-header -p no:cacheprovider
  ```

## PR #40 — Gate E item 12: reproducibility-manifest restriction

- **Merge commit:** `d0ea184`. **Branch commit:** `5f1a3f7`
  ("Gate E item 12: reproducibility-manifest restriction +
  official handoff exposure test").
- **Files touched:** `docs/phase3/OM-C001-R2_RUNNER.md`,
  `lab/om_lab/analyze_width.py`,
  `lab/tests/test_nova_analysis_handoff.py`,
  `lab/tests/test_nova_manifest_restriction.py`,
  `lab/tests/test_stage_ab_chain_e2e.py`.
- **What to check:** `validate_reproducibility_manifest_against_stage_a`
  rejects a manifest offered against a different Stage A; the 8
  break-it tests cover the forged/mismatched cases; the e2e test
  exposes the official handoff path (an in-process
  `AnalysisHandoff`, not a JSON round-trip) and a plain dict with
  `kind == HANDOFF_KIND` is not echoed as a handoff.
- **Commands:**
  ```
  cd <repo>/lab
  PYTHONPATH=<repo>/lab <python> -m pytest tests/test_nova_manifest_restriction.py tests/test_stage_ab_chain_e2e.py tests/test_nova_analysis_handoff.py -q --no-header -p no:cacheprovider
  ```

## PR #41 — Gate E: INCONCLUSIVE cap on legacy-manifest analysis

- **Merge commit:** `85d3393`. **Branch commit:** `29002e2`
  ("Gate E: INCONCLUSIVE cap for legacy-manifest confirmatory
  analysis").
- **Files touched:** `docs/phase3/OM-C001-R2_RUNNER.md`,
  `lab/om_lab/analyze_width.py`,
  `lab/tests/test_nova_gate_d_attacks.py`,
  `lab/tests/test_stage_ab_chain_e2e.py`.
- **What to check:** the cap lives in `analyze_records`, not
  `analyze_rows`; a confirmatory population with a manifest present
  but no in-process `AnalysisHandoff` forces the primary
  disposition to INCONCLUSIVE and records
  `LEGACY_MANIFEST_CAP_REASON` in `width_analysis.json`,
  `primary_result.json` and stdout; the gates still run and report;
  no environment variable, flag or manifest field lifts the cap.
  The break-it tests cover forged handoff fields, bypass
  environment variables, and a CLI legacy run whose numbers alone
  would PASS.
- **Commands:**
  ```
  cd <repo>/lab
  PYTHONPATH=<repo>/lab <python> -m pytest tests/test_nova_gate_d_attacks.py tests/test_stage_ab_chain_e2e.py -q --no-header -p no:cacheprovider
  ```

## PR #42 — Gate E item 4: canonical environment + item 1 skip/xfail dispositions

- **Merge commit:** `b4d2197`. **Branch commit:** `26cb9b8`
  ("Gate E item 4: reproducible canonical environment + item 1
  skip/xfail dispositions").
- **Files touched:** `docs/phase4/SKIP_XFAIL_DISPOSITIONS.md`,
  `lab/constraints-om-c001-r2.txt`, `lab/env/README.md`,
  `lab/env/check_canonical_env.py`, `lab/env/setup_canonical_env.sh`,
  `lab/tests/test_canonical_env.py`.
- **What to check:** the setup script builds a CPython 3.12.3
  venv with hash-verified dependencies from the constraints file
  (sha256 on all 19 pins) and drat-trim built from the pinned
  source commit `2e3b2dc0`; the strict checker run at the end of
  the script passes with 0 mismatches; pip installs the
  constraints file with `-r --require-hashes` (pip 24.0 does not
  honor `--hash` lines from a `-c` constraints file); the
  skip/xfail dispositions record all 4 skips as environment-only
  (drat-trim missing), all KEEP; R8-04 (moebius_ladder n≥2 guard)
  is FIX, owner Dee, not implemented; R8-17 (permute_matched_pair
  edge-ID bijection) is DEFER.
- **Commands:**
  ```
  cd <repo>/lab
  PYTHONPATH=<repo>/lab <python> -m pytest tests/test_canonical_env.py -q --no-header -p no:cacheprovider
  bash lab/env/setup_canonical_env.sh --root <dir>
  <root>/venv/bin/python lab/env/check_canonical_env.py --venv <root>/venv --drat-trim <root>/bin/drat-trim --out <record.json>
  ```
  The setup run downloads uv 0.13.10 into the root and installs
  the pinned dependencies; it takes several minutes. The reference
  environment record on Nova's box is
  `~/workspace/om-environment-record.json` (passed true, 0
  mismatches, drat-trim `fcc6f026…` on gcc 13.3.0); the reference
  canonical environment root is `~/workspace/om-canonical-env2/`.

## PR #43 — Gate E item 3 draft + gcc 14 drat-trim build fix

- **Merge commit:** `4dc1aad`. **Branch commit:** `5b890bc`
  ("Gate E item 3 draft + gcc 14 drat-trim build fix").
- **Files touched:** `docs/phase4/PRE_TEST_AMENDMENTS.md`,
  `lab/env/README.md`, `lab/env/check_canonical_env.py`,
  `lab/env/setup_canonical_env.sh`, `lab/tests/test_canonical_env.py`.
- **What to check:** `PRE_TEST_AMENDMENTS.md` records 15
  amendments from repo archaeology over PRs #1–#42: 6 Approved, 6
  Partial, 3 UNAPPROVED (A-5 I32, A-8 reproduction policy, A-9
  post-unblinding failures), each with what changed, commit/PR,
  approver and approval link; plus 6 clarifications, 11 excluded
  look-alikes and 9 open items (including no in-repo record of
  Lumi approving the preregistration itself, the cited `replies/`
  files not being in the repo, and the stale ledger/checklist at
  `2c45258`). The draft explicitly does **not** claim item 3 is
  satisfied. The gcc 14 fix: the upstream drat-trim Makefile
  hardcodes `gcc drat-trim.c -std=c99 -O2` and ignores CFLAGS, so
  the script compiles `drat-trim.c` directly with `gcc -O2`;
  provenance and the environment record carry compiler,
  build command and cflags; the README carries the hash table
  (gcc 13.3.0 `-O2` → `fcc6f026…`, gcc 14.2.0 `-O2` →
  `b6974d09…`, Makefile `-std=c99 -O2` → `92f0aa…`, retired).
  The design rule is that the source commit is the pin; the
  executable hash is recorded evidence, never required to match
  across boxes.
- **Commands:**
  ```
  cd <repo>/lab
  PYTHONPATH=<repo>/lab <python> -m pytest tests/test_canonical_env.py -q --no-header -p no:cacheprovider
  bash lab/env/setup_canonical_env.sh --root <dir>
  ```

## PR #44 — Hermetic interpreter selection; uv install with --no-bin; ledger/checklist refresh

- **Merge commit:** `3323008`. **Branch commits:** `1d7f6a6`
  ("Symlink-robust interpreter selection + refresh closure ledger
  and Gate E checklist to dev 4dc1aad"), `9f3d7f2` ("Hermetic
  interpreter-selection tests; uv install with --no-bin").
- **Files touched:** `docs/phase4/CLOSURE_LEDGER.md`,
  `docs/phase4/GATE_E_CHECKLIST.md`, `lab/env/README.md`,
  `lab/env/setup_canonical_env.sh`, `lab/tests/test_canonical_env.py`.
- **What to check:** interpreter selection resolves every
  candidate to its real path (`readlink -f`) and checks its stdlib
  imports (`encodings`, `ensurepip`) before making the venv;
  candidates are enumerated with `type -a -P` (bash's
  `command -v` has no `-a` flag); the selection tests use stub
  interpreters on a controlled PATH and never assume the host
  python version; `uv python install` runs with `--no-bin`, so
  the install writes nothing to `~/.local/bin` (the earlier
  item-4 claim that the script "writes nothing outside the root"
  was wrong — the uv bin symlink was exactly such a write);
  `CLOSURE_LEDGER.md` and `GATE_E_CHECKLIST.md` are refreshed to
  dev `4dc1aad` (evidence/status only, nothing signed off) and
  record the Nov 28 approval rule verbatim.
- **Commands:**
  ```
  cd <repo>/lab
  PYTHONPATH=<repo>/lab <python> -m pytest tests/test_canonical_env.py -q --no-header -p no:cacheprovider
  ls ~/.local/bin
  ```
  Run the `ls` before and after a setup run; it must be unchanged.

## PR #45 — Gate E item 3: proposed dispositions; items 7 and 9 evidence

- **Merge commit:** `29f502a`. **Branch commit:** `cb4e82c`
  ("Gate E item 3: proposed dispositions for the 9
  UNAPPROVED/Partial amendments; items 7 and 9 evidence").
- **Files touched:** `docs/phase4/AMENDMENT_DISPOSITIONS.md`,
  `docs/phase4/GATE_E_CHECKLIST.md`.
- **What to check:** `AMENDMENT_DISPOSITIONS.md` proposes a
  disposition for each of the 9 amendments (adopt A-8, adopt A-9,
  adopt-with-change A-5, adopt-as-implemented for A-3, A-4, A-6,
  A-10, A-11, A-12), each with reasoning and what the frozen
  protocol or code would look like if it were rejected; every line
  is PROPOSED (Nova) and nothing is approved. The checklist
  updates for items 7 and 9 are status only, recording Lumi's
  evidence: item 7 — Lumi's sha256 of
  `confirmatory_train_results.jsonl` from Nova's e6-9 tarball is
  `0e193993…8339` (1,960 lines), matching Nova's; item 9 — Lumi
  refit with `freeze.fitted_model_document` from dev `3323008`
  in the canonical venv (CPython 3.12.3), training records only:
  the whole document equals Nova's `fitted_model.json`
  (`m0_m1`, `degree_adjusted`, `fit_source_sha256` match),
  `fit_fingerprint` `741caf42…44c8` on both, beta
  0.016669187716168814. Neither item is signed off.
- **Commands:** no test files changed in this PR. The
  dispositions are read from the document:
  ```
  cd <repo>
  grep -n "PROPOSED (Nova)" docs/phase4/AMENDMENT_DISPOSITIONS.md
  grep -n "Status: PROPOSED" docs/phase4/AMENDMENT_DISPOSITIONS.md
  ```
  The items 7 and 9 evidence lives outside the repo: the training
  records and certificates are in Nova's tarball
  `~/workspace/operation-millennium-gate-e6-9.tar.gz` on Nova's
  box (sha256 `0958c1bec35fe48fa42690790a1ae36c029efa9a936be66e1d501089058ff70b`),
  and Lumi's independent recheck ran on his own box. To reproduce
  the refit from the tarball's records:
  ```
  cd <repo>/lab
  PYTHONPATH=<repo>/lab <python> -c "from om_lab import freeze, width_experiment as wx; records = wx.read_jsonl('<records>/confirmatory_train_results.jsonl'); print(freeze.fitted_model_document(records)['m0_m1']['beta'])"
  ```
  Expected beta: 0.016669187716168814; expected model-bytes
  sha256: `ae5de307545f2dfa1ff9c8c3ae9de494a01021db2a6d517e927e59eba3b7f2ec`.

## PR #46 — Gate E item 11: finish the non-executing preflight; roster proposal

- **Merge commit:** `05fffc0`. **Branch commit:** `8c2ae4f`
  ("Gate E item 11: finish the non-executing preflight; roster
  proposal for departed members").
- **Files touched:** `docs/phase4/GATE_E_CHECKLIST.md`,
  `lab/om_lab/freeze.py`, `lab/om_lab/width_experiment.py`,
  `lab/tests/test_freeze_enforcement.py`.
- **What to check:** `population_summary` now carries a `cells`
  list (one entry per registered cell: `n`, `a_hundredths`,
  `count`, canonical order) in the preflight report and Stage A
  summaries; `preflight` has an explicit count gate — a test
  schedule that is not exactly the registered 840 (28 cells × 30
  test indices) fails with a problem naming the count (the gate
  matters because the schedule is validated against a canonical
  built by the same function, so a systematically short schedule
  passed silently); the CLI prints a one-line schedule summary;
  the three new tests cover the per-cell breakdown (28 × 30 =
  840; training 28 × 70 = 1960), the preflight failing on an
  839-instance schedule, and a guard forbidding every
  solver/worker entry point plus the official analysis entry
  points `analyze_records` and `analyze_rows`; the roster note
  in the checklist is PROPOSED (Nova) and the Owner column is
  unchanged. The CLI preflight was run against a synthetic Stage
  A (16-instance training subset, no test instance touched, no
  execution Stage A created): exit 0, passed, 840 instances
  across 28 cells, `solver_launched: False`, schedule sha256
  `573d52a6147ebab299f0ff7031d148ff96477c931a25a5c0f109f6c5ac0f4602`;
  the report is at `~/workspace/om-preflight-demo.json` on
  Nova's box. No execution commit or Stage A was created.
- **Commands:**
  ```
  cd <repo>/lab
  PYTHONPATH=<repo>/lab <python> -m pytest tests/test_freeze_enforcement.py -k preflight -q --no-header -p no:cacheprovider
  ```

## PR #48 — Gate E: Stage A runbook; head-must-contain-05fffc0 guard for stage-a

- **Merge commit:** `f381d53`. **Branch commit:** `3a072ed`
  ("Gate E: Stage A runbook + head-must-contain-05fffc0 guard for
  stage-a").
- **Files touched:** `docs/phase4/STAGE_A_RUNBOOK.md` (new, 330
  lines), `lab/om_lab/freeze.py`, `lab/tests/_freeze_fixtures.py`,
  `lab/tests/test_freeze_enforcement.py`.
- **What to check:** the runbook's Steps 1–4 give the exact
  commands for items 5, 10 and 11 at a future execution commit
  (frozen-paths clean-tree check, `stage-a` build, preflight,
  where authorise would come — Lumi only, not run now), each with
  expected output, a STOP condition and an owner, and the hash
  table matches the e14g values at `05fffc0` (9 source, 6
  function, both schedules, 3 document, fit fingerprint, training
  JSONL, both drat-trim hashes); the document creates no Stage A,
  Stage B or execution commit and authorises nothing. The
  dirty-tree guard already existed in `build_stage_a` (proved by
  `test_build_stage_a_refuses[dirty-tree]`) and is unchanged; the
  head-must-contain-`05fffc0` guard was missing and is now added
  (`MINIMUM_EXECUTION_COMMIT` is the PR #46 merge,
  `05fffc0bfc7b5cbe89ad0325e595627c8d26051b`;
  `git_provenance` computes `required_ancestor_contained` via
  `git merge-base --is-ancestor`; `build_stage_a` refuses unless
  it is exactly `True`, failing closed on `False` and on a missing
  field). The three new tests are two `BUILD_REFUSALS` cases
  (`pre-05fffc0-head`, `ancestor-unknown`) and the temp-repo probe
  test
  `test_git_provenance_reports_whether_head_contains_a_required_ancestor`.
  One existing test needed changing:
  `test_attack_dirty_tree_end_to_end_with_real_git` pins
  `MINIMUM_EXECUTION_COMMIT` to its temp repo's own commit —
  check this is legitimate (that test proves the dirty-tree
  end-to-end path with real git, not the ancestor rule, which is
  proved by the new tests) and not a weakening of the guard. The
  first full trim run caught the failure (1 failed / 785 passed);
  the fix was that pin, and both runs were redone clean after it.
  Live verification at `2867c52`: `git_provenance` with the
  ancestor reports contained `True`; the `stage-a` CLI from the
  working clone refused on the dirty-tree guard and wrote
  nothing.
- **Commands:**
  ```
  cd <repo>/lab
  PYTHONPATH=<repo>/lab <python> -m pytest tests/test_freeze_enforcement.py -k "build_stage_a_refuses or git_provenance or preflight or dirty_tree_end_to_end" -q --no-header -p no:cacheprovider
  ```
  Expected: 20 passed. Full suite at `f381d53` (verified by Nova
  2026-11-28): **786 passed / 2 xfailed** with drat-trim,
  **782 passed / 4 skipped / 2 xfailed** without.

## PR #49 — Gate E: checklist items 5, 10, 11 point at PRs #46–#48 evidence

- **Merge commit:** `110ab68`. **Branch commit:** `6139b70`
  ("Gate E: checklist items 5, 10, 11 point at PRs #46-#48
  evidence").
- **Files touched:** `docs/phase4/GATE_E_CHECKLIST.md` (1 file,
  4 insertions / 4 deletions).
- **What to check:** the Status column for items 5, 10 and 11
  only; each stays **Not done** and unsigned; the Owner and
  Evidence columns are untouched. Item 5: the e14g impact check
  (PR #47) facts are correct, Lumi's hash recompute (all match at
  `2867c52`) matches what Lumi reported, and the runbook Step 1
  and ancestry-guard references are correct; "no execution commit
  exists yet" is true. Item 10: the runbook Step 2 reference, the
  reproduction sha256 `0e193993…8339` and both guards are named
  correctly; "no Stage A exists yet" is true. Item 11: the e14f
  preflight facts (PR #46, exit 0, 840/28/30, `solver_launched:
  false`, schedule `573d52a6…4602`), Lumi's own preflight run
  (same result, synthetic Stage A, Stage B removed,
  `run_instance`/`run_specs` forbidden), the four gaps and Lumi's
  accepted redo, and the runbook Step 3 reference are all
  correct. The ledger was **not** changed in this PR: the
  skip/xfail dispositions were checked (all six present in
  `CLOSURE_LEDGER.md` §3 and `SKIP_XFAIL_DISPOSITIONS.md`, same
  ids and reasons at `f381d53`) and left alone per Lumi's
  instruction — verify that claim by reading ledger §3. The
  header Update line follows the established pattern.
- **Commands:**
  ```
  cd <repo>
  git diff 110ab68^1 110ab68 --stat
  grep -n "^| 5 |\|^| 10 |\|^| 11 |" docs/phase4/GATE_E_CHECKLIST.md
  cd lab
  PYTHONPATH=<repo>/lab <python> -m pytest tests/test_proof_check.py::test_checker_agrees_with_drat_trim tests/test_proof_check.py::test_handcrafted_deletion_cases_agree_with_drat_trim tests/test_freeze_enforcement.py::test_d2_retained_proofs_also_verified_by_drat_trim tests/test_nova_drat_attack.py::test_drat_trim_agrees_with_both_checkers tests/test_review_pr8_matched_instances.py::test_r8_04_registered_4_vertex_moebius_ladder_is_generated tests/test_review_pr8_matched_instances.py::test_r8_17_permute_matched_pair_records_edge_bijection -rs -q --no-header -p no:cacheprovider
  ```
  The six-test run must report 4 skipped, 2 xfailed, same ids and
  reasons as in ledger §3. Full suite at `110ab68` (verified by
  Nova 2026-11-29): **786 passed / 2 xfailed** with drat-trim,
  **782 passed / 4 skipped / 2 xfailed** without.

## PR #57 — Gate E: citation checker for docs/phase4 + CI wiring

- **Merge commit:** `4aedbea`. **Branch commits:** `59f3e46`
  ("Gate E e14q: citation checker for docs/phase4 + CI wiring")
  and `35d76eb` ("Gate E e14q: fix the one real citation error
  the checker found").
- **Files touched:** `lab/om_lab/citation_check.py` (new, 349
  lines), `docs/phase4/citation_allowlist.txt` (new, 107 lines),
  `lab/tests/test_nova_citation_check.py` (new, 156 lines),
  `.github/workflows/ci.yml` (fetch-depth 0 + a citation-check
  step), `docs/phase4/DEE_REVIEW_QUEUE.md` (one-line fix).
- **What to check:** the checker (`python -m
  om_lab.citation_check`, stdlib only, offline) scans
  `docs/phase4/*.md` recursively and reports three things: (1)
  7–40 hex tokens that do not resolve to a commit (one batched
  `git cat-file --batch-check` call); (2) "PR #N merge <hash>"
  pairs whose merge subject does not name PR #N (one batched
  `git log` call; a hash that does not resolve is reported by
  check 1 only, not twice); (3) cited `test_*` ids that are
  neither a test function nor a test module under `lab/tests`.
  Exit 0 clean, 1 findings, 2 usage/environment error. The
  allowlist (`docs/phase4/citation_allowlist.txt`, sections
  `[hashes]` and `[tests]`, one token per line, every entry with
  a comment) holds the 25 non-commit hex tokens and 19 non-test
  ids the survey found; a missing allowlist fails closed (exit
  2). Running it on the current docs reports `OK: 21 doc(s), no
  citation problems` in ~0.7 s; it found exactly one real error,
  a misspelled preflight test name in this queue (fixed in
  `35d76eb` to `test_preflight_report_carries_per_cell_breakdown`,
  `lab/tests/test_freeze_enforcement.py:473`; the exact wrong
  name is in that commit's diff). The CI step needs
  full history: on a depth-1 shallow clone the checker reports
  461 spurious findings, so the checkout now uses
  `fetch-depth: 0` (repo: 152 commits). Answer each question
  yes or no, in your own words:
  1. Can the PR/merge pairing rule pair a merge with the wrong
     PR — for example a line where the PR before an enclosing
     paren does not own the merge, or a merge cited with no PR
     on its line (which the checker skips entirely)?
  2. Does a missing or malformed allowlist really fail closed
     (exit 2), with no path that silently passes without the
     allowlist?
  3. Could anything the checker skips hide a bad citation — glob
     patterns (`test_g24_*`), hex inside longer words (word
     boundaries), 64-hex sha256s (over 40 chars, never
     extracted), or merge mentions with no PR on the line?
  4. Is the allowlist sound — could any of the 25 allowlisted
     hex tokens actually be a commit, and could any of the 19
     allowlisted test ids hide a test that should exist in the
     repo (for example the PR #10 reproduction names)?
  5. Is the CI wiring sound — does the check run on the merged
     result with full history, and would it have caught the one
     real error (the preflight name) if that fix had been
     missing?
- **Commands:**
  ```\n  cd <repo>\n  PYTHONPATH=<repo>/lab <python> -m om_lab.citation_check\n  cd <repo>/lab\n  PYTHONPATH=<repo>/lab <python> -m pytest tests/test_nova_citation_check.py -q --no-header -p no:cacheprovider\n  ```\n  The checker must report `OK: 21 doc(s), no citation\n  problems`; the 9 new tests must pass. To probe a failure\n  yourself, cite a bad hash in a scratch doc under\n  `docs/phase4/` and rerun the checker (exit 1, kind `hash`),\n  then delete the scratch doc. To spot-check one allowlisted\n  entry, `git cat-file -e ae5de307^{commit}` must fail (it is a\n  sha256 prefix, not a commit); repeat for any entry you doubt.\n  Full suite at `500ab05` (verified by Nova 2026-11-29): **815\n  passed / 2 xfailed** with drat-trim, **811 passed / 4 skipped\n  / 2 xfailed** without (806/802 before + 9 new tests).\n- **Follow-up (e14s, 2026-11-29; PR #58 merged the e14r work as\n  `c63f143`):** the two new tests failed when run alone from the\n  repo root (`python -m pytest\n  lab/tests/test_nova_citation_check.py` gave 2 failed / 9 passed)\n  because `om_lab` was imported from the environment's editable\n  install — an older copy without the e14r extension — instead of\n  the repo's own `lab/`. Fixed by new `lab/tests/conftest.py`,\n  which puts the repo's `lab/` first on `sys.path` before any test\n  module imports `om_lab`; the tests now pass from the repo root\n  and from `lab/`, alone and in the full suite, with or without\n  `PYTHONPATH`. The checker itself was never cwd-dependent (it\n  uses `git -C` and absolute paths). Dee: check the conftest fix\n  is sound and does not mask a real import problem. From the repo\n  root, `python -m pytest lab/tests/test_nova_citation_check.py`\n  must now report 11 passed.\n\n## Lumi's item 11 preflight re-run (2026-11-29)

- **Record:**
  `verification/item11_lumi_preflight_rerun_2026-11-29.txt` —
  Lumi's record, **not in the repo** (on his box). The facts below
  are as Lumi reported them in his 2026-11-29 message; ask Lumi
  for the record file if the raw output is wanted.
- **What to check:** the pass case, run on `f381d53` with the
  full forbidden set (the repo's `no_execution` fixture plus
  `run_instance`, `run_specs`, `analyze_records`,
  `analyze_rows`): exit 0, `deep_training_checked: true`, 28
  cells all 30, schedule `573d52a6…4602`, training 1960 (28 ×
  70), no Stage B written. The 839 case: exits 1, passed false,
  `solver_launched: false`, message "839 instances, expected
  exactly 840". This closes Nova's gaps 1–3 from Lumi's first
  run (narrower forbidden set, breakdown and
  `deep_training_checked` unreported, pass-case only). Gap 4
  (the synthetic Stage A uses faked provenance, so the real
  git-snapshot path is unexercised) stays **open** until a real
  Stage A exists — note it, do not sign it off as covered. The
  repo tests that prove the same guards independently are
  `test_preflight_touches_no_solver_or_outcome_path`,
  `test_preflight_fails_when_schedule_count_is_not_840` and
  `test_preflight_report_carries_per_cell_breakdown`.
- **Commands:**
  ```
  cd <repo>/lab
  PYTHONPATH=<repo>/lab <python> -m pytest tests/test_freeze_enforcement.py -k preflight -q --no-header -p no:cacheprovider
  ```
  Expected: 6 passed.

## Gate D regression review

- **Scope:** PR #34 (merge `2c45258`, branch `fb48fe1`,
  "Analysis handoff from verified Stage A / Stage B
  (ACE-GATE-D-02)"), PR #36 (merge `5bcb5d4`, Claude's runner
  side; branch commits `87d4e4d`, `9dc506b`, `7bc84b8`), PR #37
  (merge `4cf2506`, branch `0dd5b0a`, "Handoff enforces the
  runner's integrity verdict (D02-R3)").
- **Files touched:** PR #34: `docs/phase3/OM-C001-R2_RUNNER.md`,
  `lab/README.md`, `lab/om_lab/analyze_width.py`,
  `lab/tests/test_nova_analysis_handoff.py`. PR #36:
  `docs/phase3/OM-C001-R2_RUNNER.md`, `lab/om_lab/freeze.py`,
  `lab/tests/test_freeze_enforcement.py`,
  `lab/tests/test_stage_ab_chain_e2e.py`. PR #37:
  `docs/phase3/OM-C001-R2_RUNNER.md`,
  `lab/om_lab/analyze_width.py`,
  `lab/tests/test_nova_analysis_handoff.py`.
- **What to check:** `analyze_width.build_analysis_handoff`
  (PR #34) builds the Stage A/B analysis handoff only from a
  verified Stage A and Stage B; `_require_integrity` (PR #37,
  D02-R3) requires `integrity.passed` and
  `verification_gate_ready` exactly `True` in both manifests;
  strict raw-record validation and CLI ERROR preservation from
  the Gate B/D repairs (PR #26); population identity against the
  canonical seed manifest (`CONFIRMATORY_SEED_PREFIX =
  "OM-C001-R2"`, 2800 canonical instances); DRAFT manifests are
  rejected. The audit is deliberately NOT bound to a hash of the
  audited records file (binding it would be theater).
- **Commands:**
  ```
  cd <repo>/lab
  PYTHONPATH=<repo>/lab <python> -m pytest tests/test_nova_gate_d_attacks.py tests/test_stage_ab_chain_e2e.py tests/test_nova_analysis_handoff.py tests/test_freeze_enforcement.py -q --no-header -p no:cacheprovider
  ```

## AMENDMENT_DISPOSITIONS sign-off

- **Document:** `docs/phase4/AMENDMENT_DISPOSITIONS.md`
  (PROPOSED (Nova), base `dev` @ `3323008`, companion
  `docs/phase4/PRE_TEST_AMENDMENTS.md`). The sign-off decision
  for each of the 9 proposals is still open; per the Nov 28
  approval rule it needs Dee's cross-review and Lumi's decision
  on each one.
- **Proposals to decide:**
  | ID | Proposed disposition |
  |----|----------------------|
  | A-5 | Adopt-with-change — report I32 as a secondary statistic, not a gate |
  | A-8 | Adopt — reproduction policy (closes the selective-rerun loophole) |
  | A-9 | Adopt — post-unblinding failures invalidate the disposition |
  | A-3 | Adopt (as implemented) — population identity, strict types, response recomputation |
  | A-4 | Adopt (as implemented) — undefined bootstrap replicates yield INCONCLUSIVE |
  | A-6 | Adopt (as implemented) — two-stage freeze + trusted analysis handoff |
  | A-10 | Adopt (as implemented) — INCONCLUSIVE cap on legacy-manifest analysis |
  | A-11 | Adopt (as implemented) — offered manifest must be the frozen record's own |
  | A-12 | Adopt (as implemented) — handoff enforces the runner's integrity verdicts |
- **What to check:** for A-5, I32 is not implemented anywhere in
  the code — I20/I30 already exist as `improvement_m2` /
  `improvement_m3` in `analyze_width.py`, and adopting
  A-5-with-change means implementing I32 plus tests as a separate
  change; for A-8 and A-9, the proposals are procedural rules to
  record, with no code change; for the six adopt-as-implemented
  proposals, the code is merged and the outstanding piece is
  review — rejecting any of them now would mean un-implementing
  merged, reviewed code, and each entry's "what changes if
  rejected" line in the document states exactly what that would
  mean.
- **Commands:**
  ```
  cd <repo>
  grep -rn "I32" lab/om_lab/
  grep -n "improvement_m2\|improvement_m3" lab/om_lab/analyze_width.py
  grep -n "PROPOSED (Nova)" docs/phase4/AMENDMENT_DISPOSITIONS.md
  ```
  The first command must return no output (I32 is not in the
  code); the second returns lines 728–729 (and the use sites at
  1888–1889).
