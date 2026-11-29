# Gate B / Gate D closure packet — for Dee's independent regression review

**Base:** `dev` @ `995f67a` (merge of PR #53).
**Prepared by:** Nova, 2026-11-29, at Lumi's direction.
**Status: a map, not a verdict.** This packet lists what was
repaired, where it landed, which tests pin it, and the question
Dee must answer for each repair. It signs off nothing. Dee's
review, in her own words, is what closes anything.

**Approval rule (Nov 28, 2026, per Lumi; Ace has left the
project):** gate and amendment sign-offs need Nova and Dee
cross-review (Dee reviews Nova's work, Nova reviews Dee's) plus
Lumi's independent verification. Sign-offs made without Ace are
by Nova, Dee and Lumi.

**Claim levels.** Every fact below is [Empirical Observation]
from git history and source inspection at the stated base (merge
commits, file lists and test ids were taken from `git log` /
`git diff` / `git log -S`, not from memory). The questions are
questions, not claims. Nothing here claims anything about P vs NP.

## Background: what Ace left open

Ace's ruling, `docs/phase4/ACE_GATES_BDE_RULING_2026-11-25.md`
(at `dev` @ `318c0c0`):

| Gate / Finding | Disposition | Reason |
| --- | --- | --- |
| Gate B overall | OPEN | One integration finding and final closure ledger outstanding. |
| Gate D overall | OPEN | Official analysis must be bound to the verified two-stage freeze. |
| ACE-GATE-D-02 | OPEN, HIGH for confirmatory reporting | See below. |

**ACE-GATE-D-02 (the finding).** The two-stage freeze uses two
artifacts — `freeze_stage_a.json` (environment, source hashes,
training hashes, fitted-model artifact hash) and
`freeze_stage_b.json` (authorization, status, timestamp, Stage A
hash) — but `analyze_width.reproducibility_gates` still expected
a single manifest containing `status`,
`confirmatory_authorized`, `environment.packages.numpy` and
`source_sha256`, and `verify_frozen_fit` expected
`fitted_model_sha256`. Neither Stage A nor Stage B individually
satisfied that interface. The SHA-256 of the complete
`fitted_model.json` document and the fingerprint from
`analyze_width.fit_fingerprint` are not interchangeable. The
documented final analysis command omitted the reproducibility
manifest entirely.

**Required repair (Ace's words, paraphrased):** create a trusted
analysis handoff from the verified Stage A and Stage B artifacts.
Preferably the official analyzer should accept both artifacts
directly and derive its required information only after
verification. The handoff must also bind the combined analysis
input to the frozen training records and the authorized test-run
output hashes. Do not resolve this by manually constructing a
JSON file with `confirmatory_authorized: true`.

**Responsibility (Ace's table):** Nova — analysis authorization
interface; Claude — Stage A/B integration; Dee — independent
regression review; Lumi — final acceptance.

**Ace's closure conditions:** the finding is resolved; the
closure ledger records the four skipped and two xfailed tests as
acceptable or repaired; and the integration tests cover both
directions — a legitimate authorized workflow can reach the
statistical disposition, and a forged, mismatched or unauthorized
workflow cannot — tested on synthetic fixtures, without
evaluating the real held-out instances.

## The repairs

### 1. PR #34 — Nova — the handoff itself

- **Finding it fixes:** ACE-GATE-D-02 (above).
- **Merge commit:** `2c45258` (branch `fb48fe1`, "Analysis
  handoff from verified Stage A / Stage B (ACE-GATE-D-02)").
- **Files changed:** `docs/phase3/OM-C001-R2_RUNNER.md`,
  `lab/README.md`, `lab/om_lab/analyze_width.py`,
  `lab/tests/test_nova_analysis_handoff.py`.
- **Repair:** `analyze_width.build_analysis_handoff` — the
  official analyzer accepts Stage A and Stage B directly and
  derives its gate inputs only after verification; the handoff
  binds the combined analysis input to the frozen training
  records and the authorized test-run output hashes. No
  hand-built `confirmatory_authorized: true` JSON is accepted.
- **Tests that pin it** (all in
  `tests/test_nova_analysis_handoff.py`):
  `test_valid_handoff_passes_and_gates_pass`,
  `test_handoff_without_records_file_is_unbound`,
  `test_records_file_without_combine_manifest_refused`,
  `test_tampered_stage_a_refused`,
  `test_stage_b_wrong_stage_a_hash_refused`,
  `test_unauthorized_stage_b_refused`,
  `test_altered_fitted_model_file_refused`,
  `test_recomputed_fitted_model_mismatch_refused`,
  `test_missing_test_output_hashes_refused`,
  `test_combine_manifest_missing_test_input_refused`,
  `test_records_file_hash_mismatch_refused`.
- **Question Dee must answer:** does `build_analysis_handoff`
  derive every gate input only from the verified Stage A/B
  artifacts and the manifests and records they bind, with no
  hand-written manifest accepted — and does a refusal happen
  before any analysis output is written?

### 2. PR #36 — Claude — runner-side integration

- **Finding it fixes:** ACE-GATE-D-02, runner side — the
  authorization must name the Stage B bytes that were verified,
  and the end-to-end chain must run through the authorized path.
- **Merge commit:** `5bcb5d4` (branches `87d4e4d` /
  `9dc506b` / `7bc84b8`; runner report §10.12, "the
  authorisation names the Stage B bytes that were verified",
  end-to-end Stage A/B chain on a synthetic design).
- **Files changed:** `docs/phase3/OM-C001-R2_RUNNER.md`,
  `lab/om_lab/freeze.py`,
  `lab/tests/test_freeze_enforcement.py`,
  `lab/tests/test_stage_ab_chain_e2e.py`.
- **Repair:** `freeze.authorize` names the verified Stage B
  bytes; the runner report documents the integration; the
  synthetic chain runs Stage A → Stage B → authorized test run
  → combine → audit → handoff → analysis.
- **Tests that pin it:**
  `tests/test_freeze_enforcement.py::test_authorisation_names_the_stage_b_bytes_that_were_verified`,
  `tests/test_stage_ab_chain_e2e.py::test_authorised_synthetic_chain_reaches_the_primary_disposition`,
  `tests/test_stage_ab_chain_e2e.py::test_forged_mismatched_or_unauthorised_links_are_refused`.
  (Note: `test_two_stage_freeze_issues_an_authorisation_for_exactly_this_stage_a`
  is *not* a #36 test — it predates D-02, introduced by `47f28fb`.)
- **Question Dee must answer:** does the runner side bind Stage
  B to exactly the Stage A that was verified — the authorization
  naming the Stage B bytes that were verified — and does the
  authorized synthetic chain reach the statistical disposition
  only through that binding, with forged, mismatched and
  unauthorized links refused?

### 3. PR #37 — Nova — D02-R3, the integrity verdict

- **Finding it fixes:** D02-R3 — the handoff must enforce the
  runner's integrity verdict, not just the authorization.
- **Merge commit:** `4cf2506` (branch `0dd5b0a`, "Handoff
  enforces the runner's integrity verdict (D02-R3)").
- **Files changed:** `docs/phase3/OM-C001-R2_RUNNER.md`,
  `lab/om_lab/analyze_width.py`,
  `lab/tests/test_nova_analysis_handoff.py`.
- **Repair:** `_require_integrity` inside
  `build_analysis_handoff` refuses unless
  `integrity.passed` and `integrity.verification_gate_ready`
  are exactly `True` in **both** the test-run and the combine
  manifests. Deliberate non-binding: the audit is *not* bound
  — no hash of the audited records file appears in the audit
  report, because binding it would be theater.
- **Tests that pin it** (all in
  `tests/test_nova_analysis_handoff.py`):
  `test_test_run_integrity_failure_refused`,
  `test_combine_integrity_failure_refused`,
  `test_verification_gate_not_ready_refused`,
  `test_missing_integrity_verdict_refused`.
- **Question Dee must answer:** does the handoff refuse unless
  `integrity.passed` and `verification_gate_ready` are exactly
  `True` in both manifests — and is the deliberate non-binding
  of the audit (no hash of the audited records file) the right
  call, or should the audit be bound after all?

## Later changes that touch D-02

### 4. PR #39 — Nova — forged-kind echo check (review of Dee's PR #38)

- **Finding it fixes:** a forged handoff — a plain dict with
  `kind == HANDOFF_KIND`, or a JSON round-trip of a real one —
  must not be echoed as verified.
- **Merge commit:** `7c0a462` (branch `3c8be03`; the branch also
  touched bridge-tree fixtures, which are out of scope for this
  packet — only the handoff files are listed here).
- **Files changed (D-02-relevant):**
  `lab/om_lab/analyze_width.py`,
  `lab/tests/test_nova_analysis_handoff.py`.
- **Repair:** only an in-process handoff carrying the
  `_nova_issued` marker is treated as verified; a serialized or
  hand-built dict is not.
- **Tests that pin it** (all in
  `tests/test_nova_analysis_handoff.py`):
  `test_forged_kind_dict_is_not_echoed_as_verified`,
  `test_json_round_tripped_handoff_is_not_echoed`,
  `test_handoff_marker_is_not_a_serialised_key`.
- **Question Dee must answer:** is the in-process marker the
  right trust boundary — can no serialized or hand-built dict
  ever be mistaken for a verified handoff?

### 5. PR #40 — Nova — manifest restriction and exposure test (Gate E item 12 / A-11)

- **Finding it fixes:** a reproducibility manifest offered with
  the handoff must be the frozen record's own manifest, and the
  official handoff must expose no held-out outcomes.
- **Merge commit:** `d0ea184` (branch `5f1a3f7`).
- **Files changed:** `docs/phase3/OM-C001-R2_RUNNER.md`,
  `lab/om_lab/analyze_width.py`,
  `lab/tests/test_nova_analysis_handoff.py`,
  `lab/tests/test_nova_manifest_restriction.py`,
  `lab/tests/test_stage_ab_chain_e2e.py`.
- **Repair:** `validate_reproducibility_manifest_against_stage_a`
  — the manifest must live inside the freeze directory, belong
  to the same freeze, and match the frozen source, fitted-model
  and environment hashes; symlink escapes are refused.
- **Tests that pin it:** all eight in
  `tests/test_nova_manifest_restriction.py`
  (`test_valid_manifest_inside_freeze_dir_passes`,
  `test_manifest_outside_freeze_dir_refused`,
  `test_tampered_source_hash_refused`,
  `test_tampered_fitted_model_hash_refused`,
  `test_tampered_environment_refused`,
  `test_symlink_escape_refused`,
  `test_manifest_from_different_freeze_refused`,
  `test_cli_refuses_mismatched_manifest_with_handoff`), plus
  `tests/test_stage_ab_chain_e2e.py::test_official_handoff_exposes_no_held_out_outcomes`.
- **Question Dee must answer:** does the restriction hold on
  every vector (outside directory, tampered source / model /
  environment hashes, symlink escape, different freeze) — and
  does the official handoff expose no held-out outcomes, i.e.
  no per-instance identity or outcome value in any output?

### 6. PR #41 — Nova — INCONCLUSIVE cap on legacy-manifest analysis (Gate E item 12 / A-10)

- **Finding it fixes:** the boundary of D-02 — a confirmatory
  population offered on a legacy manifest (not an in-process
  handoff) must be capped at INCONCLUSIVE, never PASS or FAIL.
- **Merge commit:** `85d3393` (branch `29002e2`).
- **Files changed:** `docs/phase3/OM-C001-R2_RUNNER.md`,
  `lab/om_lab/analyze_width.py`,
  `lab/tests/test_nova_gate_d_attacks.py`,
  `lab/tests/test_stage_ab_chain_e2e.py`.
- **Repair:** the cap in `analyze_records`
  (`LEGACY_MANIFEST_CAP_REASON`); gates still run and report.
- **Tests that pin it:**
  `tests/test_nova_gate_d_attacks.py::test_official_path_caps_legacy_manifest_at_inconclusive`,
  `::test_legacy_manifest_with_forged_handoff_field_still_capped`,
  `::test_env_vars_do_not_switch_the_cap_off`,
  `::test_cli_legacy_manifest_with_pass_numbers_is_capped`,
  `tests/test_stage_ab_chain_e2e.py::test_non_inconclusive_verdict_only_through_verified_handoff`.
- **Question Dee must answer:** is the cap the right boundary —
  a confirmatory population without an in-process handoff can
  never PASS or FAIL — and do the break-it tests (forged handoff
  fields, bypass environment variables, a CLI run whose numbers
  alone would PASS) all still cap?

### 7. PR #52 — Nova — CLI handoff evidence (Gate E item 12)

- **Finding it fixes:** the forged / mismatched / unauthorized
  rejections were library-only — nothing proved the official
  command itself refuses.
- **Merge commit:** `5605358` (branch `eb069bf`).
- **Files changed:** `docs/phase4/GATE_E_CHECKLIST.md`,
  `lab/tests/test_nova_analysis_handoff.py`.
- **Repair:** three CLI tests through the official
  `analyze_width` command (`aw.main()` with `sys.argv`).
- **Tests that pin it** (all in
  `tests/test_nova_analysis_handoff.py`):
  `test_cli_forged_stage_b_refused`,
  `test_cli_mismatched_stage_b_refused`,
  `test_cli_unauthorised_stage_b_refused` (3 parameter cases),
  plus the pre-existing
  `test_cli_handoff_reaches_analysis_on_incomplete_fixture`,
  `test_cli_handoff_refused_on_tampered_stage_a`,
  `test_cli_handoff_with_outside_manifest_refused`.
- **Question Dee must answer:** do the forged, mismatched and
  unauthorized rejections actually happen through the official
  command — and is the forged-document gap correctly scoped
  (the CLI takes no `--handoff` argument and builds the handoff
  in-process, so a forged document cannot be offered to it)?

## Scope boundary (checked, not overlooked)

PRs #42–#51 and #53 do not touch D-02: canonical environment
(#42–#44), dispositions and ledger docs (#45, #49, #50),
preflight (#46) and the Stage A ancestry guard (#48) touch the
freeze upstream of the handoff but not the handoff itself,
review-queue docs (#47), amendment evidence docs and the A-3
response-recomputation test (#51), and I32 plus the A-9 rule
(#53). If Dee disagrees with that boundary — if preflight or
the ancestry guard belongs in this packet — say so and it will
be added.

## How to run it

From the repo root, with the venv at `~/workspace/om-venv`
(or the canonical environment from Gate E item 4):

```sh
cd lab
PYTHONPATH=<clone>/lab ~/workspace/om-venv/bin/python -m pytest \
  tests/test_nova_analysis_handoff.py \
  tests/test_stage_ab_chain_e2e.py \
  tests/test_nova_manifest_restriction.py \
  tests/test_nova_gate_d_attacks.py \
  tests/test_freeze_enforcement.py \
  -q -rs -rx --no-header -p no:cacheprovider
```

The chain tests run the authorized synthetic chain end to end
(about 25 s for the fixture). Nothing in these tests executes a
registered held-out instance: the chain uses synthetic cells,
and the handoff tests use a 16-train + 3-test synthetic subset.

## What Gate B and Gate D closure still need (Nov 28 rule)

- [ ] Dee's independent regression review of each repair above
  — her questions answered, in her own words. This packet
  writes no verdict.
- [ ] Dee's review of the later D-02 touches (§§4–7 above).
- [ ] The closure ledger records the four skipped and two
  xfailed tests as acceptable or repaired (Ace's condition).
  Current state: the dispositions are written in
  `docs/phase4/CLOSURE_LEDGER.md` §3 and
  `docs/phase4/SKIP_XFAIL_DISPOSITIONS.md` but are still
  PROPOSED (Nova), unsigned — Dee's cross-review and Lumi's
  ruling are still owed.
- [ ] Lumi's final acceptance and independent verification
  (per Ace's responsibility table).
- [ ] Nova's cross-review of any Dee-authored repair in this
  area (the Nov 28 rule is symmetric). Note: Dee's PR #38
  handoff-adjacent work was reviewed by Nova in PR #39 (§4
  above).
- [ ] Gate B closes when D-02 is resolved **and** the ledger
  item is closed. Gate D closes when the official analysis is
  bound to the verified two-stage freeze **and** Dee
  independently approves.
- [ ] Nothing is signed off in this packet.
