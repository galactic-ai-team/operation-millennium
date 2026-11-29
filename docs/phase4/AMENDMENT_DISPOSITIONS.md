# Proposed dispositions for the UNAPPROVED and Partial pre-test amendments

**Status: PROPOSED (Nova)** — every line in this document is a proposal
by Nova, 2026-11-28, and nothing in it is approved. **Base:**
`dev` @ `3323008` (merge of PR #44). Companion document:
`docs/phase4/PRE_TEST_AMENDMENTS.md` (draft, base `b4d2197`), which
records the 15 amendments and their approval status: 6 Approved, 6
Partial, 3 UNAPPROVED. This document proposes a disposition for each
of the 3 UNAPPROVED amendments (A-5, A-8, A-9) and the 6 Partial ones
(A-3, A-4, A-6, A-10, A-11, A-12).

**Approval rule (Nov 28, 2026, per Lumi; Ace has left the project):
gate and amendment sign-offs need Nova and Dee cross-review (Dee
reviews Nova's work, Nova reviews Dee's) plus Lumi's independent
verification. Sign-offs made without Ace are by Nova, Dee and Lumi.**
Nothing is approved until Dee cross-reviews these proposals and Lumi
decides each one. Dee is at a usage limit until Nov 29 12:00, so her
review is still owed for every entry below.

**Evidence added 2026-11-29:** each entry below now carries an
"Evidence at `183e964`" line (base `dev` @ `183e964`, merge of PR
#50), naming the exact code path and test id that show the amended
behavior is implemented, or NO TEST where none exists. One new test
was added in that mbox (A-3, response recomputation); the
dispositions themselves are unchanged and still PROPOSED (Nova).

**Update 2026-11-29 (base `dev` @ `5605358`, merge of PR #52):
Lumi decided A-5 (implement now, before any freeze) and A-9
(record as a procedural rule). This mbox implements both: A-5's
"Current state", "What remains" and evidence line are updated
below, as are A-9's. The dispositions themselves are unchanged
and still PROPOSED (Nova) until Dee's cross-review.**

**Update 2026-11-29 (base `dev` @ `003f36c`, merge of PR #54):
Lumi decided A-8 (adopt as written in
`docs/phase4/PRE_TEST_AMENDMENTS.md`). This mbox records it: the
rule is now `docs/RULES.md` §7, and the "do-not-replace" half has
a code guard (`width_experiment.run_split` refuses a confirmatory
test run into a directory that already holds a complete run
manifest for the same frozen population) with tests. A-8's
"Current state", "What remains" and evidence line are updated
below. The disposition itself is unchanged and still PROPOSED
(Nova) until Dee's cross-review. With A-8 decided, all three
UNAPPROVED amendments (A-5, A-8, A-9) now have Lumi decisions;
the six Partial dispositions still await decision/cross-review.**

**Update 2026-11-29 (base `dev` @ `e91813c`, merge of PR #55):
Lumi decided ADOPT as implemented for all six Partial amendments
(A-3, A-4, A-6, A-10, A-11, A-12), pending Dee's cross-review.
Their summary rows and "What remains" lines are updated below;
for A-6, the step Ace's re-review used to occupy is now Nova +
Dee + Lumi under the Nov 28 rule. The dispositions themselves are
unchanged and still PROPOSED (Nova) until Dee's cross-review.
With this, all nine amendments have Lumi decisions.**

**Claim levels.** The amendment facts quoted here are [Empirical
Observation] from repo inspection (the companion draft and git
history at the stated base). The dispositions themselves are
proposals, not claims: each is labelled PROPOSED (Nova). Nothing in
this document claims anything about P vs NP, and no held-out
instance (70–99 / the 840-instance population) was generated, run
or read to produce it.

**Disposition vocabulary.** *Adopt* — take the amendment into the
frozen protocol as stated. *Adopt-with-change* — take it with the
stated modification. *Reject* — do not take it; the "what changes
if rejected" line says exactly what the frozen protocol and the code
would look like without it. For the six Partial amendments the
proposal is to adopt the change as already implemented, because the
code is merged and the outstanding piece is review, not a decision
about the rule itself; rejecting any of them now would mean
un-implementing merged, reviewed code. Each entry therefore also
names what remains open.

## Summary

| ID | Amendment | Proposed disposition | What remains |
|----|-----------|----------------------|--------------|
| A-5 | Secondary reporting, explicit denominators (I32) | Adopt-with-change — report I32 as a secondary statistic, not a gate | Lumi decided 2026-11-29: implement now, before any freeze; implemented in this mbox; Dee cross-review pending |
| A-8 | Reproduction policy | Adopt | Lumi decided 2026-11-29: adopt as written; recorded in `docs/RULES.md` §7 with a run guard in this mbox; Dee cross-review pending |
| A-9 | Post-unblinding failures invalidate the disposition | Adopt | Lumi decided 2026-11-29: record as a procedural rule; recorded in `docs/RULES.md` §6 in this mbox; Dee cross-review pending |
| A-3 | Population identity, strict types, response recomputation | Adopt (as implemented) | Lumi decided 2026-11-29: ADOPT as implemented (pending Dee cross-review); Dee's independent review of PR #26; Lumi's confirmation that the review closes the Partial status |
| A-4 | Undefined bootstrap replicates yield INCONCLUSIVE | Adopt (as implemented) | Lumi decided 2026-11-29: ADOPT as implemented (pending Dee cross-review); assigned Dee review of PR #15; Lumi's confirmation that the review closes the Partial status |
| A-6 | Two-stage freeze + trusted analysis handoff | Adopt (as implemented) | Lumi decided 2026-11-29: ADOPT as implemented (pending Dee cross-review); Dee's regression review of PR #34/#36; Nova + Dee + Lumi final acceptance (Nov 28 rule, in place of Ace's re-review) |
| A-10 | INCONCLUSIVE cap on legacy-manifest analysis | Adopt (as implemented) | Lumi decided 2026-11-29: ADOPT as implemented (pending Dee cross-review); Dee cross-review of PR #41 |
| A-11 | Offered manifest must be the frozen record's own | Adopt (as implemented) | Lumi decided 2026-11-29: ADOPT as implemented (pending Dee cross-review); Dee cross-review of PR #40 |
| A-12 | Handoff enforces the runner's integrity verdicts | Adopt (as implemented) | Lumi decided 2026-11-29: ADOPT as implemented (pending Dee cross-review); Dee regression review of PR #37 |

## UNAPPROVED amendments

### A-5 — Secondary reporting with explicit denominators (A05)

- **What was proposed.** Report I20 = 1 − MAE2/MAE0, I30 = 1 −
  MAE3/MAE0 and I32 = 1 − MAE3/MAE2 with explicit denominators.
  I32 measures the incremental improvement of adding width to the
  degree-adjusted model; the primary outcome remains I10 =
  1 − MAE1/MAE0; an M3 improvement over M0 does not establish an
  improvement over M2. Proposed in
  `docs/phase4/ADVERSARIAL_REVIEW_01.md` §3 B5.5 and §5 A05.
- **Current state.** I20 and I30 already exist in substance:
  `lab/om_lab/analyze_width.py` reports `improvement_m2` =
  1 − MAE2/MAE0 and `improvement_m3` = 1 − MAE3/MAE0. I32 is now
  implemented too (this mbox, Lumi's decision 2026-11-29):
  `evaluate()` returns `improvement_m3_vs_m2` = 1 − MAE3/MAE2
  with `improvement_m3_vs_m2_numerator_mae_m3` (MAE3) and
  `improvement_m3_vs_m2_denominator_mae_m2` (MAE2) reported
  alongside it, and the four fields are copied into the analysis
  summary's `evaluation` (so they appear in
  `width_analysis.json`). The pilot numbers (M2 +0.167, M3 +0.127,
  hence I32 ≈ −0.048) appear only in the review, not in any
  analysis output.
- **Proposed disposition: ADOPT-WITH-CHANGE (PROPOSED, Nova).**
  Adopt I32 as a reported secondary statistic, computed from the
  fitted M2/M3 MAEs alongside `improvement_m2` and
  `improvement_m3`, with the same bootstrap treatment as the other
  improvements. I32 must not become a gate and must not feed the
  PASS/FAIL/INCONCLUSIVE disposition: it is an interpretation aid,
  not an outcome. The change from the proposal as written is only
  that scope: report it, do not gate on it.
- **Reasoning.** The preregistration §3.11 already requires
  comparing M2 and M3 "using the same held-out MAE statistic"
  without naming the denominators, so the only new content is I32
  itself. I32 is the one number that stops a reader from mistaking
  an M3-over-M0 improvement for evidence that width adds value
  over degree: on the pilot, M3 beats M0 (+0.127) while losing to
  M2 (I32 ≈ −0.048). That distinction is exactly what the
  secondary analysis is for, and it costs one derived field plus
  tests. The frozen fit is untouched — M0–M3 are already fit; I32
  is derived from their MAEs.
- **What changes if rejected.** Nothing in the code: I32 simply
  never appears, and the protocol keeps §3.11 as written. The
  cost is interpretive only — the M3-vs-M2 comparison stays
  implicit, and a reader of the secondary results could conclude
  width helps once degree is accounted for when the numbers say
  the opposite. No disposition, gate or fit changes either way.
- **What remains.** Dee cross-review. Lumi decided 2026-11-29:
  implement now, before any freeze; implemented in this mbox
  (`analyze_width.py` + 3 tests, see the evidence line). Nothing
  further is owed on A-5 except Dee's review.
- **Evidence at `5605358` (Empirical Observation):** code —
  `lab/om_lab/analyze_width.py::evaluate()` computes I32
  (`improvement_m3_vs_m2`, 1 − MAE3/MAE2) with its numerator and
  denominator as explicit fields and a reason field that is null
  when the value is defined; MAE2 == 0 reports null with the
  reason "mae_m2 is zero ... the ratio is undefined" and never
  divides. The four fields are copied into the summary's
  `evaluation` and printed by the CLI when defined. I32 is never
  read by `primary_disposition` (which reads only
  `evaluation["improvement"]`), so it cannot gate or feed the
  disposition; no fit is touched. No bootstrap CI for I32,
  matching `improvement_m2`/`improvement_m3`, which likewise have
  none — the bootstrap covers the primary improvement only.
  Tests — `tests/test_width_features.py::test_i32_hand_computed_m3_vs_m2_improvement`
  (MAE2 29/60, MAE3 1/15, I32 25/29 on a hand-computed fixture),
  `::test_i32_is_null_with_a_reason_when_mae_m2_is_zero`,
  `::test_primary_disposition_identical_with_i32_present_or_removed`
  (stripping the four I32 keys from the evaluation leaves the
  primary disposition identical).

### A-8 — Reproduction policy (A08)

- **What was proposed.** Independent reruns of exactly the same
  frozen test population are allowed solely to verify
  reproducibility; they are not additional independent samples;
  the first complete result must not be replaced with a more
  favorable rerun; both results are retained and discrepancies
  documented. Proposed in
  `docs/phase4/ADVERSARIAL_REVIEW_01.md` §5 A08.
- **Current state.** The rule is now recorded in `docs/RULES.md`
  §7 (this mbox, Lumi's decision 2026-11-29): independent reruns
  of exactly the same frozen test population are allowed solely to
  verify reproducibility, are not additional independent samples,
  and the first complete result must not be replaced with a more
  favorable rerun — both results are retained and discrepancies
  documented. The "retain both results / do-not-replace" half now
  has a code guard as well as the procedural rule:
  `width_experiment.run_split` refuses a confirmatory test run
  into a directory that already holds a complete run manifest for
  the same frozen population (same schedule hash), so a rerun for
  reproducibility must go to a fresh directory. A partial manifest
  (`complete: false`) does not block a rerun, and the training
  split is not guarded. The implemented half is unchanged: Stage A
  requires the independent-reproduction hash to equal the
  training-record hash (PR #28, runner report §10.1).
- **Proposed disposition: ADOPT (PROPOSED, Nova).**
- **Reasoning.** This closes a real loophole that no other
  amendment covers. Without it, the team could rerun the test
  population until a favorable outcome appears and report only
  that run — which would void the preregistration entirely, since
  the test population is a single fixed sample of 840 instances,
  not a renewable one. The rule costs nothing to state and its
  enforcement is procedural (retain both results, document
  discrepancies); it needs no code. It is consistent with A-7
  (only Lumi authorizes execution) and A-13 (the reproduction
  must be exactly the same 840 instances).
- **What changes if rejected.** No rule change: the preregistration
  stays silent on reruns. The Stage A training-reproduction hash
  requirement stays (that is A-6/PR #28 machinery, not A-8), so
  training reproduction is still pinned — but there would be no
  agreed rule binding the team to retain and document test reruns,
  and a rerun that disagrees with the first complete result would
  have no prescribed handling. The risk is selective reporting of
  the more favorable rerun.
- **What remains.** Dee cross-review. Lumi decided 2026-11-29:
  adopt as written; recorded in `docs/RULES.md` §7 with a run
  guard in this mbox. Nothing further is owed on A-8 except Dee's
  review.
- **Evidence at `183e964` (Empirical Observation):** implemented
  half — `freeze.build_stage_a` refuses when the
  independent-reproduction hash differs
  (`lab/om_lab/freeze.py:654–655`, "the independent reproduction
  hash differs from the training-record hash") and
  `freeze.verify_stage_a` refuses a Stage A whose reproduction
  hash does not match (`freeze.py:834–837`, "not independently
  reproduced"); pinned by
  `tests/test_freeze_enforcement.py::test_build_stage_a_refuses[not-reproduced]`
  and
  `tests/test_freeze_enforcement.py::test_stage_a_tampered_field_refused_even_when_re_signed[training-not-reproduced]`.
  Procedural half (retain both results, do-not-replace) has no code
  path and no test by design — it is a procedure to record, not
  behavior to pin.
- **Evidence at `003f36c` (Empirical Observation):** the
  procedural half now has a code guard —
  `width_experiment._refuse_if_first_complete_test_result_exists`
  (called from `run_split` before any solver work, after the
  dry-run return), raising `ConfirmatoryRunNotAuthorized`
  (CLI exit 2, "REFUSED") when the target directory already holds
  a complete `confirmatory_test_run_manifest.json` for the same
  schedule hash; pinned by 9 tests in
  `tests/test_nova_a8_rerun_guard.py` (no manifest, complete /
  partial / non-bool-True `complete`, different schedule,
  wrong population/split, unreadable and non-object manifests)
  and 2 tests in `tests/test_stage_ab_chain_e2e.py`
  (`test_rerun_test_split_into_same_dir_refused`,
  `test_cli_rerun_test_split_into_same_dir_refused` — the second
  proves the refusal through the official run command, and the
  first proves the first complete manifest and its results file
  are untouched). No guard on `combine`: combining the same
  inputs is deterministic, so overwriting a combined file with
  the same bytes is not replacing a result with a more favorable
  one.

### A-9 — Post-unblinding failures invalidate the disposition (A09)

- **What was proposed.** A material implementation or protocol
  failure discovered after unblinding invalidates the confirmatory
  disposition — record INCONCLUSIVE and publish the failure; a
  corrected experiment using the same exposed population must be
  identified as a post-unblinding reanalysis; a new confirmatory
  claim requires a new registered protocol and a fresh held-out
  population. Proposed in
  `docs/phase4/ADVERSARIAL_REVIEW_01.md` §5 A09.
- **Current state.** The rule is now recorded in `docs/RULES.md`
  §6 (this mbox, Lumi's decision 2026-11-29): a material failure
  found after unblinding invalidates the disposition (record
  INCONCLUSIVE, publish the failure), is never repaired and
  re-run on the same exposed population, and a new confirmatory
  claim needs a new registered protocol and a fresh held-out
  population. It is procedural only — no code guard enforces it,
  because no code can know a failure was discovered after
  unblinding. The A-10 INCONCLUSIVE cap is adjacent but is not
  this rule: it caps legacy-manifest analyses and does not cover
  post-unblinding failures.
- **Proposed disposition: ADOPT (PROPOSED, Nova).**
- **Reasoning.** This is the honest-failure rule, and it is the
  only amendment that says what happens when something is found
  wrong after the outcomes are known. Without it, a team that
  discovers a material bug after unblinding has no agreed
  procedure: the temptation is to fix it quietly and rerun on the
  same exposed population, which is no longer a confirmatory test
  of anything. The rule's cost falls exactly where it should — on
  the team that has to throw away a disposition and start over
  with a fresh population — and its INCONCLUSIVE recording uses
  machinery that already exists. It is the counterpart of A-8: A-8
  governs reruns that agree or disagree, A-9 governs failures
  found after the blind is broken.
- **What changes if rejected.** No rule change: the preregistration
  stays silent on post-unblinding failures. Any fix-and-rerun
  after unblinding would be ad hoc, with no agreed label for the
  reanalysis and no rule requiring a fresh population for a new
  confirmatory claim. The A-10 cap would not fill the gap — it
  only caps analyses offered on a legacy manifest.
- **What remains.** Dee cross-review. Lumi decided 2026-11-29:
  record as a procedural rule; recorded in `docs/RULES.md` §6 in
  this mbox. Nothing further is owed on A-9 except Dee's review.
- **Evidence at `5605358` (Empirical Observation):** the rule as
  written in `docs/RULES.md` §6 (new section "Post-unblinding
  rule (A-9)", PROPOSED (Nova), frozen preregistration
  untouched). No code guard: none fits naturally — the code
  cannot distinguish a failure discovered after unblinding from
  any other re-run, so a guard would be theater; the nearest code
  enforcement remains the A-10 cap
  (`analyze_width.analyze_records`,
  `LEGACY_MANIFEST_CAP_REASON`), which does not cover
  post-unblinding failures. Procedural only, as decided.

## Partial amendments

### A-3 — Population identity, strict types, response recomputation (A03)

- **What changed.** The confirmatory analyzer validates every raw
  record against the expected manifest (experiment id, population,
  split, cell, index, exact seed, instance id, formula hash,
  budget, schema version), requires the exact expected record set,
  rejects duplicates, unexpected entries and mixed populations;
  statuses are exactly SAT/UNSAT/UNKNOWN/ERROR; malformed types
  fail validation instead of being coerced; Y is recomputed from
  validated integer branch counts and the frozen budget; UNKNOWN
  must reflect genuine branch-budget exhaustion; ERROR rows are
  excluded as missing data and force INCONCLUSIVE. Implemented in
  PR #26 (commits `6d09996`, `11ef9ea`), PR #29 (`9f29b38`),
  PR #25 (`54c3caa`).
- **Current status.** Partial — Ace ruled D1 PASS and D4 PASS
  (`ACE_GATES_BDE_RULING_2026-11-25.md` §1); Lumi merged the
  implementing PRs; Dee's independent review of PR #26 is
  outstanding (commit `6d09996`'s own message says "Closes
  (pending Dee's independent review)").
- **Proposed disposition: ADOPT, as implemented (PROPOSED, Nova).**
- **Reasoning.** This is a strictness upgrade that prevents silent
  coercion (`bool("false")` is True in Python) and population
  mislabelling — the exact failure modes Ace's Gate D review
  closed with D1/D4 PASS. The code is merged and the training
  reproduction and audit evidence (1,960/1,960 records,
  863/863 certificates) were produced and validated under these
  strict rules.
- **What changes if rejected.** The analyzer would revert to
  trusting a caller-supplied population label and coercing record
  fields — reopening the failure modes D1/D4 PASS closed. The
  D1/D4 rulings would have to be revisited, and the training
  reproduction and audit evidence would need re-examination under
  the looser rules. In practice this is not a live option: the
  validation is load-bearing for the evidence already delivered.
- **What remains.** Dee's independent review of PR #26; Lumi's
  confirmation that the review closes the Partial status. Lumi
  decided 2026-11-29: ADOPT as implemented (pending Dee
  cross-review).
- **Evidence at `183e964` (Empirical Observation):** code —
  `analyze_width.validate_record_types`
  (`lab/om_lab/analyze_width.py:1955`, strict types, no coercion),
  `validate_population_identity` (`:2158`, exact expected record
  set), `analyze_records` (`:2282`, official path) and
  `records_to_rows` / `make_row` (`:2352` / `:258`; row `y` is
  `capped_log_effort(decisions, timed_out, budget)` at `:311`,
  never read from the record's `y` field). Tests —
  `tests/test_nova_gate_d_attacks.py::test_replace_all_test_ids_rejected`,
  `::test_swap_seeds_between_instances_rejected`,
  `::test_strict_record_types_reject_coercible_values`,
  `::test_string_false_rejected_on_the_official_path`,
  `::test_error_record_forces_official_inconclusive`, and
  `::test_supplied_y_is_ignored_and_recomputed_from_decisions`
  (added in this mbox: tampering every record's `y` to 0.0 leaves
  rows and summary identical).

### A-4 — Undefined bootstrap replicates yield INCONCLUSIVE (A04)

- **What changed.** Any undefined bootstrap replicate caused by
  zero resampled baseline MAE triggers INCONCLUSIVE, and the
  reason text distinguishes "bootstrap unavailable" from
  "interval includes zero"; the effort-only diagnostic cannot
  report PASS when its numerical prerequisites are undefined.
  Implemented in PR #15 (DEE-R9-02 fix, commit `549921c`).
- **Current status.** Partial — Lumi merge only; the assigned Dee
  review (`docs/phase4/reviews/REVIEW_PR10_NOVA.md` §5: "Dee
  remains the reviewer of these fixes") was not found in-repo.
- **Proposed disposition: ADOPT, as implemented (PROPOSED, Nova).**
- **Reasoning.** The preregistration §3.10 already listed
  "Bootstrap improvement cannot be computed reliably" as an
  INCONCLUSIVE trigger; the amendment only made the code able to
  produce it and fixed a reason text that mislabelled the outcome.
  Rejecting it would remove a code path that implements a
  registered trigger — the code would again say "interval includes
  zero" when the bootstrap was simply unavailable.
- **What changes if rejected.** The undefined-bootstrap code path
  is removed and the reason text reverts. The registered
  INCONCLUSIVE trigger stays in the preregistration but with no
  code path that can produce it, and a future undefined bootstrap
  would be misreported as an interval including zero.
- **What remains.** The assigned Dee review of PR #15; Lumi's
  confirmation that the review closes the Partial status. Lumi
  decided 2026-11-29: ADOPT as implemented (pending Dee
  cross-review).
- **Evidence at `183e964` (Empirical Observation):** code —
  `analyze_width.primary_disposition` reports "bootstrap
  unavailable" when the bootstrap is undefined
  (`lab/om_lab/analyze_width.py:1036`); test —
  `tests/test_width_features.py::test_DEE_R9_02_bootstrap_none_reason_is_unavailable`
  (:786, asserts INCONCLUSIVE with "bootstrap unavailable" and no
  "includes zero").

### A-6 — Two-stage freeze + trusted analysis handoff (A06)

- **What changed.** A two-stage freeze: Stage A
  (`freeze_stage_a.json` + `fitted_model.json`) pins the exact
  execution commit, clean frozen paths, source/function/checker/
  backend hashes, exact Python version and complete dependency
  inventory, execution settings, population schedules,
  training-record hash and fitted-model hash, plus protocol and
  amendment document hashes; Stage B (Lumi only) names the Stage
  A bytes, carries `status: FROZEN`, `confirmatory_authorized:
  true`, authorizer and timestamp, and confirmation the test split
  is unexposed; the official analysis accepts only a trusted
  handoff (`build_analysis_handoff`) derived from verified Stage A
  + Stage B, never a hand-written manifest. Implemented in PR #28
  (commits `47f28fb`, `9909a4a`), PR #34 (`fb48fe1`), PR #36
  (`7bc84b8`, `9dc506b`, `87d4e4d`).
- **Current status.** Partial — plan recorded (ACE-PLAN-01,
  `REVIEW_PR11_ACE.md` §6) + Lumi merges; final acceptance
  incomplete. `CLOSURE_LEDGER.md` §5 lists as still to do: Dee's
  independent regression review of PR #34 and Claude's
  integration, Ace's re-review, and Lumi's final acceptance. No
  later in-repo record of any of those was found. (Ace's re-review
  is no longer possible — Ace left Nov 28; under the Nov 28
  approval rule that step falls to Nova + Dee + Lumi.)
- **Proposed disposition: ADOPT, as implemented (PROPOSED, Nova).**
- **Reasoning.** The whole Gate E authorization structure depends
  on this design — items 10 and 12 are stated in its terms, and
  A-10/A-11/A-12 are refinements of it. The machinery is merged
  and exercised; the outstanding pieces are reviews and final
  acceptance, not a decision about the rule.
- **What changes if rejected.** The Stage A/B freeze design is
  abandoned and the analysis falls back to accepting hand-written
  manifests — the exact hole A-10, A-11 and A-12 were built to
  close. Gate E items 10 and 12 would have to be restated from
  scratch, and the training-reproduction hash binding in Stage A
  would go with it.
- **What remains.** Dee's regression review of PR #34/#36; Nova +
  Dee cross-review and Lumi's final acceptance under the Nov 28
  rule (the step Ace's re-review used to occupy). Lumi decided
  2026-11-29: ADOPT as implemented (pending Dee cross-review).
- **Evidence at `183e964` (Empirical Observation):** code —
  `freeze.build_stage_a` (`lab/om_lab/freeze.py:608`),
  `freeze.authorize` (`:975`),
  `analyze_width.build_analysis_handoff`
  (`lab/om_lab/analyze_width.py:1343`); tests —
  `tests/test_freeze_enforcement.py::test_two_stage_freeze_issues_an_authorisation_for_exactly_this_stage_a`
  (:110, asserts Stage B `status == 'FROZEN'`,
  `confirmatory_authorized is True` and the `stage_a_sha256`
  binding) and
  `tests/test_stage_ab_chain_e2e.py::test_authorised_synthetic_chain_reaches_the_primary_disposition`
  (:120, full synthetic Stage A → preflight → authorize → handoff
  → analysis chain).

### A-10 — INCONCLUSIVE cap on legacy-manifest confirmatory analysis

- **What changed.** When the official analysis (`analyze_records`)
  runs with only a legacy manifest — any manifest that is not an
  in-process `AnalysisHandoff` built by `build_analysis_handoff`
  from verified Stage A / Stage B artifacts — the primary
  disposition is capped at INCONCLUSIVE and the reason
  (`LEGACY_MANIFEST_CAP_REASON`) is recorded in the disposition
  reasons. The gates still run and report. No env var, flag or
  manifest field lifts the cap. Implemented in PR #41 (commit
  `29002e2`, merge `85d3393`), author Nova.
- **Current status.** Partial — Lumi merge only; Dee cross-review
  pending (recorded only in Nova's delivery note outside the repo).
- **Proposed disposition: ADOPT, as implemented (PROPOSED, Nova).**
- **Reasoning.** This is a safety net against the forged-manifest
  path: before the cap, any manifest offered via
  `--reproducibility-manifest` — including one carrying `kind:
  "OM-C001-R2/analysis-handoff"` — could reach PASS/FAIL without
  any verified Stage A/B behind it. The cap was demonstrated with
  break-it tests (forged handoff fields, bypass env vars, a CLI
  legacy run whose numbers alone would PASS).
- **What changes if rejected.** The cap is removed from
  `analyze_records` and a legacy-manifest analysis can again reach
  PASS/FAIL. The documented scope limitation matters here: the cap
  lives in `analyze_records`, not `analyze_rows`, so production
  entrypoints must call `analyze_records` for the cap to apply.
- **What remains.** Dee cross-review of PR #41. Lumi decided
  2026-11-29: ADOPT as implemented (pending Dee cross-review).
- **Evidence at `183e964` (Empirical Observation):** code — the cap
  in `analyze_width.analyze_records`
  (`LEGACY_MANIFEST_CAP_REASON`,
  `lab/om_lab/analyze_width.py:2274`, applied at `:2347`); tests —
  `tests/test_nova_gate_d_attacks.py::test_official_path_caps_legacy_manifest_at_inconclusive`
  (:189, PASS-numbers population capped at INCONCLUSIVE) plus the
  break-it tests
  `::test_legacy_manifest_with_forged_handoff_field_still_capped`
  (:219), `::test_env_vars_do_not_switch_the_cap_off` (:240) and
  `::test_cli_legacy_manifest_with_pass_numbers_is_capped` (:261).

### A-11 — Offered manifest must be the frozen record's own (Gate E item 12)

- **What changed.** `validate_reproducibility_manifest_against_stage_a`
  refuses an offered manifest unless it is the frozen record's own
  — the file must resolve inside the directory containing
  `freeze_stage_a.json` (a wrong path, or a symlink inside the
  directory pointing out, is outside the frozen record), and its
  `source_sha256`, `environment` and `fitted_model_sha256` must
  match Stage A. A tampered hash, or a valid manifest from a
  different freeze, refuses. The validated manifest is a
  cross-check only; the handoff's derived manifest remains the
  operative gate input. Implemented in PR #40 (commit `5f1a3f7`,
  merge `d0ea184`), author Nova.
- **Current status.** Partial — Lumi merge only; Dee cross-review
  pending (recorded only in Nova's delivery notes outside the
  repo).
- **Proposed disposition: ADOPT, as implemented (PROPOSED, Nova).**
- **Reasoning.** Without it, any manifest offered alongside the
  handoff would be accepted as a cross-check input, including a
  valid manifest from a different freeze or a tampered one — the
  cross-check would be unauthenticated. The check is narrow (path
  containment + three hash equalities) and was delivered with an
  end-to-end synthetic test through the official runner path.
- **What changes if rejected.** The cross-check input is
  unauthenticated again. The primary gate is unaffected — the
  handoff's derived manifest remains the operative input — but the
  cross-check loses its binding to the frozen record, so a
  mismatched manifest would be silently accepted as a cross-check
  instead of refused.
- **What remains.** Dee cross-review of PR #40. Lumi decided
  2026-11-29: ADOPT as implemented (pending Dee cross-review).
- **Evidence at `183e964` (Empirical Observation):** code —
  `analyze_width.validate_reproducibility_manifest_against_stage_a`
  (`lab/om_lab/analyze_width.py:1581`); tests —
  `tests/test_nova_manifest_restriction.py::test_valid_manifest_inside_freeze_dir_passes`
  (:133) and the refusals
  `::test_manifest_outside_freeze_dir_refused` (:145),
  `::test_tampered_source_hash_refused` (:156),
  `::test_tampered_fitted_model_hash_refused` (:167),
  `::test_tampered_environment_refused` (:177),
  `::test_symlink_escape_refused` (:189),
  `::test_manifest_from_different_freeze_refused` (:203) and
  `::test_cli_refuses_mismatched_manifest_with_handoff` (:223).

### A-12 — Handoff enforces the runner's integrity verdicts (D02-R3)

- **What changed.** `build_analysis_handoff` requires, in both the
  test-run manifest and the combine manifest,
  `integrity.passed is True` and
  `integrity.verification_gate_ready is True`; a missing verdict,
  or either value not exactly `True`, refuses. Implemented in
  PR #37 (commit `0dd5b0a`, merge `4cf2506`), author Nova.
- **Current status.** Partial — Lumi merge only; Dee regression
  review pending per `CLOSURE_LEDGER.md` §5; no in-repo Dee review
  was found.
- **Proposed disposition: ADOPT, as implemented (PROPOSED, Nova).**
- **Reasoning.** Before this change the handoff never read the
  runner's evidence verdicts, so a run the runner had already
  flagged as failed could still reach a disposition — reproduced
  on a synthetic design (a falsified SAT model, both manifests
  recording `complete: true` with `integrity.passed: false`, audit
  failing, and the handoff still accepting). The two fields are
  not redundant: `passed` means no failed evidence, while
  `verification_gate_ready` additionally requires every UNSAT
  certified, no INVALID verification and no ERROR record.
- **What changes if rejected.** The handoff's integrity
  requirement disappears. The audit result itself is deliberately
  NOT bound (the audit report records no hash of the records file
  it audited — binding it would be theater; follow-up documented
  in the runner report), so rejecting A-12 leaves no integrity
  gate on the handoff at all.
- **What remains.** Dee regression review of PR #37. Lumi decided
  2026-11-29: ADOPT as implemented (pending Dee cross-review).
- **Evidence at `183e964` (Empirical Observation):** code —
  `analyze_width.build_analysis_handoff` via `_require_integrity`
  (`lab/om_lab/analyze_width.py:1304`; refuses unless
  `integrity.passed is True` at `:1325` and
  `integrity.verification_gate_ready is True` at `:1334`); tests —
  `tests/test_nova_analysis_handoff.py::test_test_run_integrity_failure_refused`
  (:300), `::test_combine_integrity_failure_refused` (:319),
  `::test_verification_gate_not_ready_refused` (:338) and
  `::test_missing_integrity_verdict_refused` (:352).

## What item 3 needs after this document

1. **Dee cross-review** of each proposed disposition above (after
   the Nov 29 12:00 reset), recorded in-repo.
2. **Lumi's decision per amendment** — adopt, adopt-with-change
   (with the change stated), or reject — recorded in-repo. A
   rejection must be recorded with its reason, because the
   "what changes if rejected" lines above are written against
   the current code and protocol.
3. **After decisions:** update `PRE_TEST_AMENDMENTS.md` (each
   entry's status and approval link) and `GATE_E_CHECKLIST.md`
   item 3 (Status column) to record the decisions; the checklist
   item stays "Not done" until all nine are decided and the
   outstanding Dee reviews are in.
4. **A-5 implemented in this mbox (dev `5605358`):** Lumi decided
   2026-11-29 to implement I32 now, before any freeze. The
   implementation (code + tests in `analyze_width.py` /
   `test_width_features.py`) was delivered in the mbox on dev
   `5605358`; it is not a separate future change.
5. **Open items not decided here.** The companion draft's open
   items 1, 4, 5 and 8 (Lumi's approval of the preregistration
   itself; the `replies/` files not being in the repo; Nova's PR
   #28 review living outside the repo; the post-Ace approval rule
   not yet recorded in the repo) are separate from the nine
   dispositions and still need a coordinator decision.
