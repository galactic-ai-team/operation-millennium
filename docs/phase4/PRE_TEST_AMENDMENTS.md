# Pre-test protocol amendments to OM-C001-R2

**Status: DRAFT, status column refreshed 2026-12-17;
A-11 condition cleared 2026-12-18** — Gate E
item 3 evidence ("All pre-test amendments approved and recorded",
`docs/phase4/GATE_E_CHECKLIST.md` item 3). **Base:** `dev` @
`b4d2197` (merge of PR #42). **Written:** 2026-11-28, Nova.
**Refreshed:** 2026-12-17, Nova — the nine UNAPPROVED/Partial
statuses now record Lumi's 2026-11-29 decisions, Nova's approve
dispositions (2026-12-16) and Dee's agreement (2026-12-17) under
the Nov 28 rule (Nova + Dee cross-review, Lumi verifies
independently); amendment texts are unchanged from the draft.
**Not signed off:** Gate E item 3 sign-off still requires
Dee + Nova + Lumi under the Nov 28 rule. A-11 was recorded as
conditional on 2026-12-17; PR #73 (merge `c7de924`) cleared
that condition on 2026-12-18.
Nothing in this document claims anything about P vs NP,
and no held-out instance (70–99 / the 840-instance population) was
generated, run or read to produce it. Every entry below is
[Empirical Observation] from repo inspection (docs + git history) at
the stated base, unless it says otherwise.

## How to read this

**Baseline.** The registered protocol is the preregistration in
`docs/phase3/DISCOVERY_ROUND_01.md`, added in commit `92d215c`
(PR #6, merge `3901e30`, 2026-11-25). The file has exactly one
commit — it has never been edited since registration. Its status
line reads "Proposed preregistration; requires coordinator approval
and freeze." No in-repo record of Lumi approving the preregistration
itself was found (see Open item 1).

**Scope rule.** An amendment is a change to a registered rule
(design, analysis plan, freeze rules, registered claims) made after
registration and before the confirmatory test split runs. Pure code
refactors, test-only changes, doc typos, and code fixes that bring
an implementation into line with an unchanged registered rule are
NOT amendments; they are listed under "Explicitly excluded" so the
record shows they were considered.

**Approval vocabulary — read this before the table.** The repo does
not contain a single set-level approval of the amendments, and the
`replies/` files cited by the closure ledger and by commit messages
(`replies/ace/phase4_gates_reply_2026-11-25.txt`,
`replies/dee/phase4h_pr26_reply1_2026-11-25.txt`,
`replies/nova/phase4h_pr26_confirm_reply_2026-11-25.txt`) are not in
the repo, so anything approved only there cannot be verified from
the repo. Each entry therefore states exactly what its approval
record is, using these statuses:

- **Approved** — a ruling or plan document in the repo records the
  change as approved, and the implementing PR was merged by Lumi.
- **Partial** — part of the approval record exists (an Ace ruling,
  a plan record, or a Lumi merge) but a named review or final
  acceptance is still outstanding in-repo. The entry says which.
- **UNAPPROVED** — no approval record was found in the repo at all.
  The entry is marked UNAPPROVED rather than guessing an approver.

A Lumi merge is recorded as coordinator acceptance of the code. It
is not presented here as a formal amendment approval on its own:
where a merge is the only record, the status says so ("Lumi merge
only"). Ace proposed most of the A01–A09 amendments in
`docs/phase4/ADVERSARIAL_REVIEW_01.md` (commit `c9a1b55`, PR #12)
and in `docs/phase4/reviews/REVIEW_PR11_ACE.md` (commit `655c19a`,
PR #16); those documents themselves say the amendments "must be
dated and approved explicitly" (ADVERSARIAL_REVIEW_01 §5) and are
"subject to coordinator confirmation" (REVIEW_PR11_ACE §6), so
authorship by Ace is not recorded here as approval.

**Approvals from here on** (per Lumi, 2026-11-28; Ace has left the
project): Nova + Dee cross-review + Lumi. That rule itself is not
yet recorded in the repo — see Open item 8.

## Summary

| ID | Amendment | Approval status |
|----|-----------|-----------------|
| A-1 | Execution settings pinned (A01) | Approved |
| A-2 | Verification semantics (A02) | Approved |
| A-3 | Population identity, strict types, response recomputation (A03) | Approved — as implemented (PR #26 `665b165`, PR #29 `8af77f0`, PR #25 `9842cfc`); Lumi ADOPT-as-implemented 2026-11-29; Nova approve 2026-12-16, Dee agreed at disposition level 2026-12-17 |
| A-4 | Undefined bootstrap replicates yield INCONCLUSIVE (A04) | Approved — as implemented (PR #15 `0f55084`); Lumi ADOPT-as-implemented 2026-11-29; Nova approve 2026-12-16, Dee agreed 2026-12-17 |
| A-5 | Secondary reporting with explicit denominators (A05) | Approved — as implemented (PR #53 `995f67a`): I32 reported as a secondary statistic, not a gate; Lumi decided 2026-11-29; Nova approve 2026-12-16, Dee agreed 2026-12-17 |
| A-6 | Two-stage freeze + trusted analysis handoff (A06) | Approved — as implemented (PR #28 `5f04e52`, PR #34 `2c45258`, PR #36 `5bcb5d4`); Lumi ADOPT-as-implemented 2026-11-29; Nova approve 2026-12-16, Dee agreed 2026-12-17 |
| A-7 | Only Lumi authorizes; no inspection before lock (A07) | Approved |
| A-8 | Reproduction policy (A08) | Approved — as written; RULES.md §7 + run guard (PR #55 `e91813c`); Lumi decided 2026-11-29; Nova approve 2026-12-16, Dee agreed 2026-12-17 |
| A-9 | Post-unblinding failures invalidate the disposition (A09) | Approved — as a procedural rule; RULES.md §6 (PR #53 `995f67a`); Lumi decided 2026-11-29; Nova approve 2026-12-16, Dee agreed 2026-12-17 |
| A-10 | INCONCLUSIVE cap on legacy-manifest analysis | Approved — as implemented (PR #41 `85d3393`); Lumi ADOPT-as-implemented 2026-11-29; Nova approve 2026-12-16, Dee agreed 2026-12-17 |
| A-11 | Offered manifest must be the frozen record's own (item 12) | Approved — as implemented (PR #40 `d0ea184`); Lumi ADOPT-as-implemented 2026-11-29; Nova approve 2026-12-16, Dee agreed 2026-12-17 conditional on the PR #40 Low fix; condition cleared by PR #73 (merge `c7de924`) 2026-12-18 |
| A-12 | Handoff enforces the runner's integrity verdicts (D02-R3) | Approved — as implemented (PR #37 `4cf2506`); Lumi ADOPT-as-implemented 2026-11-29; Nova approve 2026-12-16, Dee agreed 2026-12-17 |
| A-13 | Population completeness: exact 840 IDs, subset refusal (ACE-PLAN-02) | Approved |
| A-14 | Reproduction gate split into two cases (ACE-PLAN-04) | Approved |
| A-15 | Retained-certificate verification: audit the retained files (ACE-PLAN-05) | Approved |

All fifteen amendments now record an approved status. The nine
formerly UNAPPROVED/Partial amendments (A-3, A-4, A-5, A-6, A-8,
A-9, A-10, A-11, A-12) carry Lumi's 2026-11-29 decisions, Nova's
approve dispositions of 2026-12-16 and Dee's agreement of
2026-12-17 under the Nov 28 rule (Nova + Dee cross-review, Lumi
verifies independently); A-3 was agreed by Dee at disposition
level; A-11 was agreed conditional on the PR #40 Low fix, and
PR #73 (merge `c7de924`, 2026-12-18) cleared that condition.
This refresh records those dispositions; Gate E item 3 sign-off
itself remains under the Nov 28 rule (Dee + Nova + Lumi).

## Amendments

### A-1 — Execution settings pinned (A01)

- **What changed.** Before: the preregistration (§3.5/§3.6) pinned
  Python, generator/solver/deps/feature/analysis hashes but did not
  pin the operational configuration. After: the execution
  configuration is pinned — population confirmatory, workers 4,
  watchdog 600 s, max attempts 3 (incl. initial), branch budget
  10000, no wall-clock cutoff, certification on, reference solver
  PySAT cd195, certificate checking and retention on, fault
  injection prohibited, generator ordering and primary DPLL
  branching unchanged; `--keep-certificates` for both splits;
  watchdog/worker/infrastructure failures are ERROR (not UNKNOWN)
  when attempts are exhausted; no arbitrary resource escalation.
- **Commit / PR.** Proposed in
  `docs/phase4/ADVERSARIAL_REVIEW_01.md` §3 B3, commit `c9a1b55`
  (PR #12, merge `7fd74bd`). Implemented in the runner, commit
  `7cbe990` (PR #10, merge `d115ced`), and enforced by the freeze
  (Stage A `settings`, PR #28). The environment clause was
  realised in PR #42, commit `26cb9b8` (merge `b4d2197`):
  `lab/env/setup_canonical_env.sh`,
  `lab/constraints-om-c001-r2.txt` (sha256 for all 19 pins),
  `lab/env/check_canonical_env.py`.
- **Approved by.** Ace proposed it (B3) and Ace's later ruling
  adopted the canonical-environment table
  (`docs/phase4/ACE_GATES_BDE_RULING_2026-11-25.md` §2, commit
  `eca6dc4`, PR #31, merge `f521cf7`). Lumi merged PR #10, PR #28
  and PR #42.
- **Approval link.**
  `docs/phase4/ACE_GATES_BDE_RULING_2026-11-25.md` §2 ("Canonical
  environment decision"); merge commits `d115ced`, `5f04e52`,
  `b4d2197`.
- **Status: Approved.**

### A-2 — Verification semantics (A02)

- **What changed.** Before: prereg §4.1 only proposed replacement
  semantics and warned that `verified=True` for UNSAT was not
  independent verification. After: formula-status evidence,
  solver-implementation correctness and measurement reproducibility
  are three separate audit concepts; a retained UNSAT claim needs a
  reference UNSAT result with a VALID DRAT certificate summary
  naming the checker (name, version, source SHA-256), a proof hash
  and primary/reference agreement; `UNSAT_KNOWN_BY_CONSTRUCTION`
  is rejected for random 3-SAT; the integrity report regenerates
  each formula and re-verifies every SAT model; a valid DRAT
  certificate is not a Lean proof.
- **Commit / PR.** Proposed in ADVERSARIAL_REVIEW_01 §3 B2,
  commit `c9a1b55`. Implemented in PR #10 (commit `7cbe990`,
  merge `d115ced`) and hardened in PR #28 (commit `47f28fb`,
  merge `5f04e52`; runner report
  `docs/phase3/OM-C001-R2_RUNNER.md` §10.5/§10.6).
- **Approved by.** Ace (B2 ruling; Gate D2 PASS in Ace's ruling
  `eca6dc4`). Nova reviewed PR #28 — the review file is OUTSIDE
  the repo (`~/workspace/operation-millennium-pr28-review-nova.md`).
  Lumi merged PR #10 and PR #28.
- **Approval link.**
  `docs/phase4/ACE_GATES_BDE_RULING_2026-11-25.md` §1 (Gate D
  table, D2 PASS); `docs/phase4/CLOSURE_LEDGER.md` §2 (D2 row);
  merge commits `d115ced`, `5f04e52`.
- **Status: Approved.**

### A-3 — Population identity, strict types, response recomputation (A03)

- **What changed.** Before: prereg §3.5 required checking the seed
  manifest for collisions and §4 required preserving status and
  retaining UNKNOWN rows, but the analysis trusted a
  caller-supplied population label and permissively coerced record
  fields (`bool("false")` is True in Python). After: the
  confirmatory analyzer validates every raw record against the
  expected manifest (experiment id, population, split, cell, index,
  exact seed, instance id, formula hash, budget, schema version),
  requires the exact expected record set, rejects duplicates and
  unexpected entries and mixed populations; statuses are exactly
  SAT/UNSAT/UNKNOWN/ERROR; malformed types fail validation instead
  of being coerced; Y is recomputed from validated integer branch
  counts and the frozen budget; UNKNOWN must reflect genuine
  branch-budget exhaustion; ERROR rows are excluded as missing data
  and force INCONCLUSIVE.
- **Commit / PR.** Proposed in ADVERSARIAL_REVIEW_01 §3 B5.1–B5.3,
  commit `c9a1b55`. Implemented in PR #26: commit `6d09996`
  (Nova: population identity, strict record types, CLI ERROR count,
  DRAFT rejection, frozen-fit check) and commit `11ef9ea` (Dee:
  reject NaN/inf and float-overflowing ints), merge `665b165`;
  follow-up in PR #29, commit `9f29b38` (NOVA-G28-02:
  `width_replay` is an int, not a bool), merge `8af77f0`; ERROR-row
  handling in PR #25, commit `54c3caa`, merge `9842cfc`.
- **Approved by.** Ace ruled D1 PASS and D4 PASS
  (`ACE_GATES_BDE_RULING_2026-11-25.md` §1, commit `eca6dc4`).
  Dee's independent review of PR #26 was still pending at merge —
  commit `6d09996`'s own message says "Closes (pending Dee's
  independent review)". No in-repo Dee review of PR #26 was found
  after `665b165`. Lumi merged PR #26 and PR #29. Lumi decided
  ADOPT as implemented 2026-11-29
  (`docs/phase4/AMENDMENT_DISPOSITIONS.md`). Nova dispositioned
  approve 2026-12-16; Dee agreed at disposition level 2026-12-17
  (Nov 28 rule).
- **Approval link.**
  `docs/phase4/ACE_GATES_BDE_RULING_2026-11-25.md` §1 (D1, D4
  PASS); `docs/phase4/CLOSURE_LEDGER.md` §2 (D1, D3, D4 rows);
  merge commits `665b165`, `8af77f0`, `9842cfc`.
- **Status: Approved — as implemented (PR #26, PR #29, PR #25);
  Lumi ADOPT-as-implemented 2026-11-29; Nova approve 2026-12-16,
  Dee agreed at disposition level 2026-12-17.**

### A-4 — Undefined bootstrap replicates yield INCONCLUSIVE (A04)

- **What changed.** Before: prereg §3.10 listed "Bootstrap
  improvement cannot be computed reliably" as an INCONCLUSIVE
  trigger, but no code path could produce it, and the code's reason
  text said "interval includes zero" even when the bootstrap was
  simply unavailable (`None`). After: any undefined bootstrap
  replicate caused by zero resampled baseline MAE triggers
  INCONCLUSIVE, and the reason text distinguishes "bootstrap
  unavailable" from "interval includes zero"; the effort-only
  diagnostic cannot report PASS when its numerical prerequisites
  are undefined.
- **Commit / PR.** Proposed in ADVERSARIAL_REVIEW_01 §3 B5.6,
  commit `c9a1b55`. Implemented in PR #15 (DEE-R9-02 fix, commit
  `549921c`, merge `0f55084`).
- **Approved by.** No separate approval record found in the repo.
  The fix was delivered by Nova in PR #15;
  `docs/phase4/reviews/REVIEW_PR10_NOVA.md` §5 says "Dee remains
  the reviewer of these fixes" — no in-repo Dee review of PR #15
  was found. Lumi merged PR #15. Lumi decided ADOPT as implemented
  2026-11-29. Nova dispositioned approve 2026-12-16; Dee agreed
  2026-12-17 (Nov 28 rule).
- **Approval link.** Merge commit `0f55084` (Lumi's merge only);
  reviewer assignment in `docs/phase4/reviews/REVIEW_PR10_NOVA.md`
  §5.
- **Status: Approved — as implemented (PR #15); Lumi
  ADOPT-as-implemented 2026-11-29; Nova approve 2026-12-16, Dee
  agreed 2026-12-17.**

### A-5 — Secondary reporting with explicit denominators (A05)

- **What changed.** As proposed: report I20 = 1 − MAE2/MAE0,
  I30 = 1 − MAE3/MAE0 and I32 = 1 − MAE3/MAE2 with explicit
  denominators; I32 measures the incremental improvement of adding
  width to the degree-adjusted model; the primary outcome remains
  I10 = 1 − MAE1/MAE0; an M3 improvement over M0 does not establish
  an improvement over M2. Before: prereg §3.11 required comparing
  M2 and M3 "using the same held-out MAE statistic" without naming
  the denominators.
- **Commit / PR.** Proposed in ADVERSARIAL_REVIEW_01 §3 B5.5 and
  §5 A05, commit `c9a1b55`. **Implementation status:** implemented in PR #53
  (merge `995f67a`) per Lumi's 2026-11-29 decision (implement now,
  before any freeze): `lab/om_lab/analyze_width.py` reports
  I32 = 1 − MAE3/MAE2 as a secondary statistic with explicit
  numerator/denominator fields, null + reason when MAE2 is zero,
  and `primary_disposition` does not read the I32 fields (report
  it, do not gate on it). The M2/M3-vs-M0 reporting
  (`improvement_m2` = 1 − MAE2/MAE0, `improvement_m3` =
  1 − MAE3/MAE0) was already present. (At the draft base `b4d2197`
  I32 was indeed absent, and the pilot numbers M2 +0.167, M3 +0.127
  then appeared only in ADVERSARIAL_REVIEW_01 §3 B5.5 and §9.)
- **Approved by.** Lumi decided 2026-11-29: implement now, before
  any freeze, as a secondary statistic, not a gate
  (`docs/phase4/AMENDMENT_DISPOSITIONS.md`). Nova dispositioned
  approve 2026-12-16; Dee agreed 2026-12-17 (Nov 28 rule).
- **Approval link.** `docs/phase4/AMENDMENT_DISPOSITIONS.md`
  (Lumi decision 2026-11-29); merge commit `995f67a`. Evidence of
  proposal: `docs/phase4/ADVERSARIAL_REVIEW_01.md` §3 B5.5, §5 A05.
- **Status: Approved — as implemented (PR #53): I32 reported as a
  secondary statistic, not a gate; Lumi decided 2026-11-29; Nova
  approve 2026-12-16, Dee agreed 2026-12-17.**

### A-6 — Two-stage freeze + trusted analysis handoff (A06)

- **What changed.** Before: prereg §3.5/§8 required a freeze
  (commit, manifests, hashes; "Explicit status FROZEN" was only in
  Ace's B4 ruling, not the prereg) and the analysis accepted a
  single hand-written manifest with `confirmatory_authorized: true`.
  After: a two-stage freeze — Stage A (`freeze_stage_a.json` +
  `fitted_model.json`) pins the exact execution commit, clean frozen
  paths, source/function/checker/backend hashes, exact Python
  version and complete dependency inventory, execution settings,
  population schedules, training-record hash (equal to an
  independent reproduction) and fitted-model hash, plus protocol and
  amendment document hashes; Stage B (Lumi only) names the Stage A
  bytes, carries `status: FROZEN`, `confirmatory_authorized: true`,
  authorizer and timestamp, and confirmation the test split is
  unexposed; the official analysis accepts only a trusted handoff
  (`build_analysis_handoff`) derived from verified Stage A + Stage
  B, never a hand-written manifest; the handoff binds the combined
  input to the frozen training records and authorized test-run output
  hashes. Sub-parts: (a) D02-R3 — the handoff also enforces the
  runner's integrity verdicts (see A-12); (b) item-12 manifest
  restriction — see A-11.
- **Commit / PR.** Proposed in ADVERSARIAL_REVIEW_01 §3 B4 and §5
  A06 (commit `c9a1b55`), and as ACE-PLAN-01 in
  `docs/phase4/reviews/REVIEW_PR11_ACE.md` §6 (commit `655c19a`,
  PR #16, merge `e55d5db`; "Independent approval: Nova and Lumi").
  Implemented in PR #28, commits `47f28fb` and `9909a4a` (merge
  `5f04e52`; runner report `docs/phase3/OM-C001-R2_RUNNER.md`
  §10.1/§10.2/§10.11); handoff in PR #34, commit `fb48fe1`
  (merge `2c45258`); runner-side integration in PR #36, commits
  `7bc84b8`, `9dc506b`, `87d4e4d` (merge `5bcb5d4`; runner report
  §10.12).
- **Approved by.** Ace proposed the plan (REVIEW_PR11_ACE §6) and
  ruled D1–D4 PASS for the repairs (`eca6dc4`), but ACE-GATE-D-02
  itself was still OPEN in that ruling. Nova reviewed PR #28
  (review file OUTSIDE the repo:
  `~/workspace/operation-millennium-pr28-review-nova.md`). Lumi
  merged PR #28, #34 and #36. Final acceptance is incomplete:
  `docs/phase4/CLOSURE_LEDGER.md` §5 (base `2c45258`) lists as
  still to do: Dee's independent regression review of PR #34 and
  Claude's integration, Ace's re-review, and Lumi's final
  acceptance. No later in-repo record of any of those was found
  at the draft base. Lumi decided ADOPT as implemented 2026-11-29,
  with Nova + Dee + Lumi final acceptance in place of Ace's
  re-review. Nova dispositioned approve 2026-12-16; Dee agreed
  2026-12-17 (Nov 28 rule).
- **Approval link.** `docs/phase4/reviews/REVIEW_PR11_ACE.md` §6
  (ACE-PLAN-01); `docs/phase4/ACE_GATES_BDE_RULING_2026-11-25.md`
  §1 (ACE-GATE-D-02 OPEN); `docs/phase4/CLOSURE_LEDGER.md` §2
  (ACE-GATE-D-02 row) and §5; merge commits `5f04e52`,
  `2c45258`, `5bcb5d4`.
- **Status: Approved — as implemented (PR #28, PR #34, PR #36);
  Lumi ADOPT-as-implemented 2026-11-29; Nova approve 2026-12-16,
  Dee agreed 2026-12-17.**

### A-7 — Only Lumi authorizes; no inspection before lock (A07)

- **What changed.** Before: prereg §3.5 ("Lumi must retain
  confirmatory outcomes until the model, metrics, and acceptance
  criteria are frozen") and §8 ("Lumi should own the confirmatory
  execution boundary") already assigned execution to Lumi. After:
  the rule is made explicit — only Lumi authorizes and initiates
  confirmatory execution; no teammate may inspect the confirmatory
  outcomes before the complete raw dataset is locked; no teammate
  should independently execute the held-out population before
  Lumi's initial authorized run; the subsequent independent
  reproduction is a reproducibility check, not a new sample.
- **Commit / PR.** Proposed in ADVERSARIAL_REVIEW_01 §5 A07 and
  §7–§8 (commit `c9a1b55`); restated in Ace's ruling
  (`ACE_GATES_BDE_RULING_2026-11-25.md` §2, "Confirmatory run
  ownership", commit `eca6dc4`). Enforced by the Stage B
  authorization machinery (PR #28, PR #34, PR #36 — see A-6).
- **Approved by.** Ace proposed and ruled; Lumi merged the
  enforcing PRs. Note: largely a restatement of prereg §8; the new
  content is the lock-before-inspection rule and the
  no-independent-execution rule.
- **Approval link.** `docs/phase4/ADVERSARIAL_REVIEW_01.md` §5 A07,
  §7–§8; `docs/phase4/ACE_GATES_BDE_RULING_2026-11-25.md` §2.
- **Status: Approved.**

### A-8 — Reproduction policy (A08)

- **What changed.** Before: the prereg did not address reruns of
  the test population at all. After: independent reruns of exactly
  the same frozen test population are allowed solely to verify
  reproducibility; they are not additional independent samples; the
  first complete result must not be replaced with a more favorable
  rerun; both results are retained and discrepancies documented.
- **Commit / PR.** Proposed in ADVERSARIAL_REVIEW_01 §5 A08,
  commit `c9a1b55`. Implemented in PR #55 (merge `e91813c`) per
  Lumi's 2026-11-29 decision (adopt as written): recorded as
  `docs/RULES.md` §7, with a code guard in `run_split` refusing a
  confirmatory test run into a directory holding a complete
  manifest for the same frozen population. (Stage A already
  required the independent-reproduction hash to equal the
  training-record hash, PR #28, runner report §10.1; at the draft
  base `b4d2197` no code implementing the do-not-replace rule had
  been found.)
- **Approved by.** Lumi decided 2026-11-29: adopt as written
  (`docs/phase4/AMENDMENT_DISPOSITIONS.md`). Nova dispositioned
  approve 2026-12-16; Dee agreed 2026-12-17 (Nov 28 rule).
- **Approval link.** `docs/phase4/AMENDMENT_DISPOSITIONS.md`
  (Lumi decision 2026-11-29); `docs/RULES.md` §7; merge commit
  `e91813c`. Evidence of proposal:
  `docs/phase4/ADVERSARIAL_REVIEW_01.md` §5 A08.
- **Status: Approved — as written; RULES.md §7 + run guard
  (PR #55); Lumi decided 2026-11-29; Nova approve 2026-12-16, Dee
  agreed 2026-12-17.**

### A-9 — Post-unblinding failures invalidate the disposition (A09)

- **What changed.** Before: the prereg had no rule for failures
  discovered after unblinding. After: a material implementation or
  protocol failure discovered after unblinding invalidates the
  confirmatory disposition — record INCONCLUSIVE and publish the
  failure; a corrected experiment using the same exposed population
  must be identified as a post-unblinding reanalysis; a new
  confirmatory claim requires a new registered protocol and a fresh
  held-out population.
- **Commit / PR.** Proposed in ADVERSARIAL_REVIEW_01 §5 A09,
  commit `c9a1b55`. Implemented as a procedural rule in PR #53
  (merge `995f67a`) per Lumi's 2026-11-29 decision: recorded as
  `docs/RULES.md` §6, deliberately with no code guard, since no
  code can know a failure was discovered after unblinding. (The
  INCONCLUSIVE cap in A-10 is adjacent — it caps legacy-manifest
  analyses — but it is not the A09 rule: it does not cover
  post-unblinding failures.)
- **Approved by.** Lumi decided 2026-11-29: record as a
  procedural rule (`docs/phase4/AMENDMENT_DISPOSITIONS.md`). Nova
  dispositioned approve 2026-12-16; Dee agreed 2026-12-17 (Nov 28
  rule).
- **Approval link.** `docs/phase4/AMENDMENT_DISPOSITIONS.md`
  (Lumi decision 2026-11-29); `docs/RULES.md` §6; merge commit
  `995f67a`. Evidence of proposal:
  `docs/phase4/ADVERSARIAL_REVIEW_01.md` §5 A09.
- **Status: Approved — as a procedural rule; RULES.md §6 (PR #53);
  Lumi decided 2026-11-29; Nova approve 2026-12-16, Dee agreed
  2026-12-17.**

### A-10 — INCONCLUSIVE cap on legacy-manifest confirmatory analysis

- **What changed.** Before: the official analysis
  (`analyze_records`) could reach PASS/FAIL on a legacy
  single-manifest input (any manifest offered via
  `--reproducibility-manifest`, including a forged one carrying
  `kind: "OM-C001-R2/analysis-handoff"`). After: when the official
  analysis runs with only a legacy manifest — any manifest that is
  not an in-process `AnalysisHandoff` built by
  `build_analysis_handoff` from verified Stage A / Stage B
  artifacts — the primary disposition is capped at INCONCLUSIVE and
  the reason (`LEGACY_MANIFEST_CAP_REASON`) is recorded in the
  disposition reasons (reaching `width_analysis.json`,
  `primary_result.json` and stdout). The gates still run and report,
  so a capped output shows what the numbers would have said. No env
  var, flag or manifest field lifts the cap. The cap lives in
  `analyze_records`, not `analyze_rows` (documented scope
  limitation: production entrypoints must call `analyze_records`).
- **Commit / PR.** Commit `29002e2` (PR #41, merge `85d3393`),
  author Nova, 2026-11-28. Proposed by Nova as a follow-up in the
  runner report `docs/phase3/OM-C001-R2_RUNNER.md` §10.11 ("the
  full `--reproducibility-manifest` restriction ... remains a
  separate follow-up").
- **Approved by.** Lumi merged PR #41 (merge commit `85d3393`).
  Dee cross-review was pending at delivery — recorded only in
  Nova's delivery note OUTSIDE the repo
  (`~/workspace/operation-millennium-gate-e12-cap-note.md`); no
  in-repo Dee review was found. Lumi decided ADOPT as implemented
  2026-11-29. Nova dispositioned approve 2026-12-16; Dee agreed
  2026-12-17 (Nov 28 rule).
- **Approval link.** Merge commit `85d3393`; runner report
  `docs/phase3/OM-C001-R2_RUNNER.md` §10.11 (proposal + rule
  statement).
- **Status: Approved — as implemented (PR #41); Lumi
  ADOPT-as-implemented 2026-11-29; Nova approve 2026-12-16, Dee
  agreed 2026-12-17.**

### A-11 — Offered manifest must be the frozen record's own (Gate E item 12)

- **What changed.** Before: when a manifest was offered alongside
  the official Stage A/B handoff, any manifest was accepted as a
  cross-check input. After:
  `validate_reproducibility_manifest_against_stage_a` refuses it
  unless it is the frozen record's own manifest — the file must
  resolve inside the directory containing `freeze_stage_a.json` (a
  wrong path, or a symlink inside the directory pointing out, is
  outside the frozen record), and its `source_sha256`,
  `environment` and `fitted_model_sha256` must match Stage A. A
  tampered hash, or a valid manifest from a different freeze,
  refuses. The validated manifest is a cross-check only; the
  handoff's derived manifest remains the operative gate input. The
  legacy manifest-only path is unchanged.
- **Commit / PR.** Commit `5f1a3f7` (PR #40, merge `d0ea184`),
  author Nova, 2026-11-28. Also adds the Gate E item-12 end-to-end
  synthetic test (official command through the real runner path;
  no held-out outcome value appears in any log/summary).
- **Approved by.** Lumi merged PR #40 (merge commit `d0ea184`).
  Dee cross-review was pending at delivery — recorded only in
  Nova's delivery notes OUTSIDE the repo; no in-repo Dee review
  was found. Lumi decided ADOPT as implemented 2026-11-29. Nova
  dispositioned approve 2026-12-16; Dee agreed 2026-12-17
  conditional on the PR #40 Low fix. That fix landed in PR #73
  (Nova's commits `f442581` + `8acd931`, merge `c7de924`,
  2026-12-18), clearing the condition (Nov 28 rule).
- **Approval link.** Merge commit `d0ea184`; rule statement in
  `docs/phase3/OM-C001-R2_RUNNER.md` §10.11.
- **Status: Approved — as implemented (PR #40): Lumi
  ADOPT-as-implemented 2026-11-29; Nova approve 2026-12-16; Dee
  agreed 2026-12-17 conditional on the PR #40 Low fix, condition
  cleared by PR #73 (merge `c7de924`) 2026-12-18.**

### A-12 — Handoff enforces the runner's integrity verdicts (D02-R3)

- **What changed.** Before: `build_analysis_handoff` never read the
  runner's evidence verdicts, so a run the runner had already
  flagged as failed could still reach a disposition (reproduced on
  a synthetic design: a falsified SAT model, both manifests
  recording `complete: true` with `integrity.passed: false`, audit
  failing — and the handoff still accepted). After:
  `build_analysis_handoff` requires, in both the test-run manifest
  and the combine manifest, `integrity.passed is True` and
  `integrity.verification_gate_ready is True`; a missing verdict,
  or either value not exactly `True`, refuses. (The two fields are
  not redundant: `passed` means no failed evidence, while
  `verification_gate_ready` additionally requires every UNSAT
  certified, no INVALID verification and no ERROR record.) The
  audit result itself is deliberately NOT bound (the audit report
  records no hash of the records file it audited — binding it
  would be theater; follow-up documented in the runner report).
- **Commit / PR.** Commit `0dd5b0a` (PR #37, merge `4cf2506`),
  author Nova, 2026-11-28.
- **Approved by.** Lumi merged PR #37 (merge commit `4cf2506`).
  Dee regression review was pending per CLOSURE_LEDGER §5; no
  in-repo Dee review was found. Lumi decided ADOPT as implemented
  2026-11-29. Nova dispositioned approve 2026-12-16; Dee agreed
  2026-12-17 (Nov 28 rule).
- **Approval link.** Merge commit `4cf2506`; rule statement in
  `docs/phase3/OM-C001-R2_RUNNER.md` §10.11.
- **Status: Approved — as implemented (PR #37); Lumi
  ADOPT-as-implemented 2026-11-29; Nova approve 2026-12-16, Dee
  agreed 2026-12-17.**

### A-13 — Population completeness: exact 840 IDs, subset refusal, partial marking (ACE-PLAN-02)

- **What changed.** Before: a dry run displaying a count of 840
  did not enforce that count, and a count alone did not establish
  that the correct 840 instances were selected. After: the
  authorized first confirmatory test execution must schedule
  exactly the canonical manifest's 840 test instance identifiers
  (all 28 cells, exactly 30 test instances per cell, no training
  indices, no duplicates, no unexpected instances, correct seeds
  and clause counts); the test split is never a subset
  (`--indices`, `--n-values`, `--a-values`,
  `--diagnostic-subset` refused for it, in dry runs too); partial
  outputs are marked (`DIAGNOSTIC_SUBSET`, `complete: false`,
  `partial: true`) and never labeled complete; a recovery subset
  cannot become a new independent confirmatory sample.
- **Commit / PR.** Proposed as ACE-PLAN-02 in
  `docs/phase4/reviews/REVIEW_PR11_ACE.md` §6 (commit `655c19a`;
  "Independent approval: Nova"). Implemented in PR #28, commit
  `47f28fb` (merge `5f04e52`; runner report
  `docs/phase3/OM-C001-R2_RUNNER.md` §10.2/§10.3/§10.4).
- **Approved by.** Ace proposed the plan; Nova reviewed PR #28
  (review file OUTSIDE the repo:
  `~/workspace/operation-millennium-pr28-review-nova.md`); Lumi
  merged PR #28.
- **Approval link.** `docs/phase4/reviews/REVIEW_PR11_ACE.md` §6
  (ACE-PLAN-02); `docs/phase3/OM-C001-R2_RUNNER.md` §10.2–§10.4;
  merge commit `5f04e52`.
- **Status: Approved.**

### A-14 — Reproduction gate split into two cases: propagation counts (ACE-PLAN-04)

- **What changed.** Before: ADVERSARIAL_REVIEW_01 §7 step 7
  required the independent reproduction to match "branch and
  propagation counts". After: Case A (identical frozen
  implementation) requires agreement on status, branch-attempt
  count, budget-exhaustion classification and capped log response
  (propagation differences are an implementation-reproduction
  diagnostic to investigate, not a pass/fail criterion); Case B
  (independently implemented reference tracer) requires
  correctness and branch-count agreement under the same specified
  branching and budget semantics, but not identical propagation
  counters unless the tracer deliberately reproduces the same
  unit-propagation scheduling and counting convention. The frozen
  DPLL's propagation-count semantics are documented from the frozen
  source (runner report §10.8) and pinned by test; a
  propagation-only discrepancy does not affect the primary
  estimand.
- **Commit / PR.** Proposed as ACE-PLAN-04 in
  `docs/phase4/reviews/REVIEW_PR11_ACE.md` §6 (commit `655c19a`;
  "Independent approval: Nova and Lumi"). Implemented in PR #28,
  commit `47f28fb` (merge `5f04e52`; runner report
  `docs/phase3/OM-C001-R2_RUNNER.md` §10.8).
- **Approved by.** Ace proposed the plan; Nova reviewed PR #28
  (review file OUTSIDE the repo); Lumi merged PR #28.
- **Approval link.** `docs/phase4/reviews/REVIEW_PR11_ACE.md` §6
  (ACE-PLAN-04); `docs/phase3/OM-C001-R2_RUNNER.md` §10.8; merge
  commit `5f04e52`.
- **Status: Approved.**

### A-15 — Retained-certificate verification: audit the retained files, not a regenerated proof (ACE-PLAN-05)

- **What changed.** Before: the audit regenerated proofs as its
  evidence, so a substituted or corrupted retained proof file was
  undetectable if the solver could regenerate another valid proof.
  After: the official audit reads the exact retained CNF and proof,
  verifies their hashes and manifest association, and checks the
  stored proof against that CNF; regeneration is an additional
  reproducibility check only; two independently generated valid
  proofs need not be byte-identical; a substituted retained proof
  must be detected.
- **Commit / PR.** Proposed as ACE-PLAN-05 in
  `docs/phase4/reviews/REVIEW_PR11_ACE.md` §7 (commit `655c19a`;
  "Independent approval: Nova"). Implemented in PR #28, commit
  `47f28fb` (merge `5f04e52`; runner report
  `docs/phase3/OM-C001-R2_RUNNER.md` §10.6; also Gate D2).
- **Approved by.** Ace proposed the plan; Nova reviewed PR #28
  (review file OUTSIDE the repo); Lumi merged PR #28. Ace's ruling
  also records D2 PASS (`eca6dc4`).
- **Approval link.** `docs/phase4/reviews/REVIEW_PR11_ACE.md` §7
  (ACE-PLAN-05); `docs/phase3/OM-C001-R2_RUNNER.md` §10.6; merge
  commit `5f04e52`.
- **Status: Approved.**

## Clarifications and specifications (not amendments)

These rulings pin detail the preregistration left open, or restate
it, without changing any registered confirmatory rule. They are
listed so the record shows they were considered and set aside.

- **C-1 — Meaning of width estimates (A1).**
  ADVERSARIAL_REVIEW_01 §2 A1: "width estimate" means
  `primal_min_fill_width` per prereg §3.3; an upper bound on
  treewidth, not exact treewidth, not resolution width, not an
  invariant of arbitrary numerical relabelling. Restates prereg
  §3.3. No rule changed.
- **C-2 — Matched permutation protocol (A2).**
  ADVERSARIAL_REVIEW_01 §2 A2: for the exploratory matched-pair
  suite (§5.4), a shared variable bijection π and clause
  permutation ρ applied identically to both members, literal order
  preserved, PRNG streams `random.Random(2*seed)` /
  `random.Random(2*seed+1)` for seeds 100–119; a vertex permutation
  must induce a documented edge-ID bijection. Pins
  previously-unspecified detail for the exploratory suite; the
  confirmatory protocol is unaffected. Note: the A2 protocol exists
  only in the review harness (`lab/om_lab/review_pr8.py`), not in
  `matched_instances.py` — see open finding CLAUDE-R8-17
  (`docs/phase4/reviews/REVIEW_PR8_CLAUDE.md` §2.4/§2.8; still OPEN,
  Low; disposition DEFER per
  `docs/phase4/SKIP_XFAIL_DISPOSITIONS.md`).
- **C-3 — Equality of unsigned graphs (A3).**
  ADVERSARIAL_REVIEW_01 §2 A3: exact labeled equality of primal
  and unsigned-incidence signatures within each matched pair, plus
  identical variable/clause counts, clause-length multiset, and
  per-variable positive/negative occurrence counts. Exploratory
  suite only.
- **C-4 — Disconnected-graph charge semantics (A5).**
  ADVERSARIAL_REVIEW_01 §2 A5: a Tseitin system is satisfiable iff
  every component has even total charge (Proved, elementary parity
  argument). A mathematical result about the exploratory matched
  family, not a protocol change.
- **C-5 — Solver-effort stability reporting (A6).**
  ADVERSARIAL_REVIEW_01 §2 A6: reproducibility (same CNF/solver/
  budget/config → identical status, branch count, propagation count,
  budget classification) is an infrastructure requirement;
  robustness to permutations is exploratory — report
  median/min/max/IQR, budget-hit fraction and capped effort ratio
  R, with R ≤ 2 "Low" and R > 2 "High" observed permutation
  sensitivity (a research-design convention, not a universal
  boundary). Note: the R threshold and the propagation-count
  requirement here are superseded for the confirmatory reproduction
  gate by A-14 (ACE-PLAN-04).
- **C-6 — Pilot disposition is INCONCLUSIVE (B5.4).**
  ADVERSARIAL_REVIEW_01 §3 B5.4: the pilot cannot decide OM-C001-R2;
  its official confirmatory disposition is INCONCLUSIVE because it
  is not the registered confirmatory population. Clarification only
  — the pilot was never the confirmatory population, and §3.10
  already made non-confirmatory data INCONCLUSIVE.

## Explicitly excluded (look-alikes, not amendments)

- **N-1 — Bootstrap CI correction (DEE-R9-17).** The analysis code
  computed row-weighted MAEs and sampled `len(cell)` rows per cell,
  violating prereg §3.10 ("Retain equal cell weights", fixed 30
  per cell). The fix made the code match the unchanged registered
  rule; the rule never changed. Pilot CI corrected from
  [−0.151,+0.051] to [−0.084,−0.002] (M1 −0.042, M2 +0.167, M3
  +0.127 unchanged). Pilot only and illustrative: for the
  confirmatory population the integrity gates enforce exactly 30
  test rows per cell, so row-weighting and equal-cell weighting
  coincide there. Evidence: `docs/phase4/reviews/REVIEW_PR9_DEE.md`
  §2 DEE-R9-17; PR #15 (commit `549921c`, merge `0f55084`),
  follow-up in PR #25 (commit `54c3caa`, merge `9842cfc`), test in
  PR #26 (commit `7b7a0d5`, merge `665b165`); corrected numbers in
  `docs/phase4/reviews/REVIEW_PR10_NOVA.md` §5.
- **N-2 — Min-fill is not a relabelling invariant / not exact
  treewidth.** Already stated in prereg §3.3; restated by A1 (C-1).
  The R8-18 disagreement (Dee's duplicate implementation vs Nova's
  canonical one) was a code bug fixed by delegation (B6, PR #24),
  not a protocol change.
- **N-3 — T12 literature replacement.** ADVERSARIAL_REVIEW_01 §4
  replaces the T12 theorem entry in
  `docs/phase3/WIDTH_TSEITIN_LITERATURE.md` with the exact
  Galesi–Talebanfard–Toran characterization (ECCC TR18-170, Cor. 8
  and 16). Literature-table correction only; the review itself and
  `docs/phase4/reviews/GATEC_LIT_SIGNOFF_ACE.md` ("No OM-C001-R2
  protocol changes are authorized") state it does not change
  OM-C001-R2. Implemented in PR #20 (merge `dd9872b`) and signed
  off in PR #21 (commit `a159844`, merge `9a5fce8`).
- **N-4 — Reproducibility gate implementation (DEE-R9-18).** Prereg
  §3.10 already listed "reproducibility gates fail" as an
  INCONCLUSIVE trigger and §3.5 already required pinning the
  hashes; the code simply had no gate. PR #15 added
  `reproducibility_gates` + `--reproducibility-manifest`. Code
  implementing a registered rule, not a rule change.
- **N-5 — ACE-PLAN-06 (procedural vs adversarial authorization).**
  Scope limitation documented in the runner report §10.9 and
  accepted by Ace ("Accepted limitations" in `eca6dc4`): the
  authorization boundary stops accidental unblinding through
  supported paths; it does not stop deliberate circumvention, and
  Stage B is a JSON file, not a signature. No rule changed.
- **N-6 — Claude's four accepted limitations.** Authorization is
  procedural; no authorized test-subset recovery mode; OS/arch
  gated, kernel release provenance-only; legacy certificate
  manifests supported via deterministic association and hash
  checking (with Ace's condition to use the new manifest format
  for the actual freeze). Scope decisions accepted by Ace in
  `eca6dc4`, recorded in `docs/phase4/CLOSURE_LEDGER.md` §2. No
  rule changed.
- **N-7 — R8-04 (Möbius ladder n=2) and R8-17 (edge-ID bijection).**
  Open Low findings in the exploratory matched-instances suite
  (`docs/phase4/reviews/REVIEW_PR8_CLAUDE.md` §2.8; still OPEN
  strict xfails). Fixing the generator to accept the registered
  4-vertex ladder (§5.4) would implement the registration, not
  amend it. Dispositions (FIX for R8-04, DEFER for R8-17) are in
  `docs/phase4/SKIP_XFAIL_DISPOSITIONS.md` (PR #42, merge
  `b4d2197`).
- **N-8 — G24-08 fix** (`validate_metadata` converts the
  `_check_charges` TypeError to ValueError; commit `943ae91`, PR
  #24, merge `b6d2b27`; approved via Claude's approval path in
  `docs/phase4/reviews/REVIEW_PR24_CLAUDE.md`). Code bug fix, not
  a protocol change.
- **N-9 — Phase 5 work.** TR26-332 audits and FrogBound Lean
  (PRs #27, #30, #31, #32, #33) and bridge-tree fixtures (PR #38,
  reviewed in PR #39) are separate tracks; none changes OM-C001-R2.
- **N-10 — PR #23 / PR #24 R8 repairs** (Dee: R8-05/06/07/14/18
  etc.; commits `03b626d`, `577e469`, merge `b6d2b27`).
  Matched-instances implementation fixes; reviewed by Claude in
  `docs/phase4/reviews/REVIEW_PR24_CLAUDE.md`. No confirmatory
  rule changed.
- **N-11 — PR #18/#19/#20/#21/#22 literature repairs**
  (Gemini/Ace lit map fixes and sign-off). Docs only; no protocol
  change.

## Open items (for Dee cross-review and Lumi)

1. **Was the preregistration itself approved by Lumi?**
   `DISCOVERY_ROUND_01.md` says "Proposed preregistration;
   requires coordinator approval and freeze" and §8 asks Lumi to
   approve it. No in-repo record of Lumi approving the prereg doc
   was found. Ace's §1 ruling treats it as the baseline, but that
   is Ace's ruling, not Lumi's approval.
2. **Were A01–A09 ever approved as a set?** Gate E item 3 was "Not
   done" in `docs/phase4/GATE_E_CHECKLIST.md` (base `2c45258`,
   never updated in-repo after that). No in-repo document records
   a set-level approval of A01–A09 by Lumi. The only coordinator
   approvals on record are Lumi's merges of the implementing PRs.
   A-5, A-8 and A-9 have no approval record at all.
   Update 2026-12-17: the nine UNAPPROVED/Partial amendments now
   carry per-amendment approvals — Lumi's 2026-11-29 decisions
   plus Nova (2026-12-16) and Dee (2026-12-17) agreement under
   the Nov 28 rule; see the refreshed statuses above. No set-level
   approval was created; the approvals are per-amendment.
3. **Dee's independent reviews are outstanding in-repo.** PR #26
   (pending per commit `6d09996`'s message), PR #34/#36/#37
   (pending per `CLOSURE_LEDGER.md` §5), PR #15's PR #9 repairs
   ("Dee remains the reviewer", REVIEW_PR10_NOVA.md §5), PR
   #40/#41 (pending per Nova's delivery notes, outside the repo).
   No in-repo Dee review of any of these was found.
   Update 2026-12-17: Dee agreed with all nine amendment
   dispositions (A-3 at disposition level; A-11 subject to the
   PR #40 Low fix) and cross-reviewed PRs #40–#43 (all APPROVE).
   Update 2026-12-18: PR #73 (merge `c7de924`) landed the
   PR #40 Low fix, clearing Dee's A-11 condition.
4. **The `replies/` files cited as approval evidence are not in
   the repo.** `CLOSURE_LEDGER.md` and `GATE_E_CHECKLIST.md` cite
   `replies/ace/phase4_gates_reply_2026-11-25.txt` and
   `replies/ace/phase5/gates_lean_reply_2026-11-25.txt`; commit
   messages cite `replies/dee/phase4h_pr26_reply1_2026-11-25.txt`
   and `replies/nova/phase4h_pr26_confirm_reply_2026-11-25.txt`.
   There is no `replies/` directory in the repo, so anything
   approved only in those files cannot be verified from the repo.
5. **Nova's PR #28 review is outside the repo.**
   `~/workspace/operation-millennium-pr28-review-nova.md` is the
   only record of Nova's review of PR #28 (findings NOVA-G28-01/
   02/03); it is not committed in the repo. The approval links for
   A-2, A-6, A-13, A-14 and A-15 depend on it in part. Options:
   commit the review file to the repo, or accept the merge +
   ruling records as sufficient.
6. **A-5 (I32): still owed or dropped?** The I32 denominator
   convention was proposed but never implemented. No in-repo
   decision to drop it or to implement it was found. The team
   needs an explicit decision before the freeze.
   Resolved: implemented in PR #53 (merge `995f67a`) per Lumi's
   2026-11-29 decision; Nova approve 2026-12-16, Dee agreed
   2026-12-17.
7. **A-8 / A-9: adopt before freeze or leave as proposals?** Both
   are Ace proposals with no approval and (A-9) no implementation.
   If the freeze requires "all pre-test amendments approved", the
   team needs an explicit adopt-or-reject decision for each.
   Resolved: both adopted per Lumi's 2026-11-29 decisions — A-8 as
   written (`docs/RULES.md` §7 + run guard, PR #55, merge
   `e91813c`), A-9 as a procedural rule (`docs/RULES.md` §6,
   PR #53, merge `995f67a`); Nova approve 2026-12-16, Dee agreed
   2026-12-17.
8. **The post-Ace approval rule is not recorded in the repo.**
   Per Lumi (2026-11-28), approvals from here on are Nova + Dee
   cross-review + Lumi. That rule should be written into
   `docs/RULES.md` or the closure ledger so future entries have a
   stated standard.
9. **Gate E checklist and closure ledger are stale.** Both are
   based at dev `2c45258` (PR #34 merge) and were never updated
   for PRs #35–#42. Their "Not done / Pending" statuses do not
   reflect the item-4, item-12 and cap deliveries. Updating them
   is outside this draft's scope but is needed before Gate E can
   close.

## Coverage

Every merged PR #1–#42 on dev to `b4d2197` was checked: #1–#4
pre-registration; #5 exploratory; #6 the baseline; #7–#8 Phase 3
deliverables; #9 implements the prereg (pilot, not confirmatory);
#10 implements A-1/A-2; #11 literature; #12 proposes A-1–A-9 and
C-1–C-6; #13 review tooling; #14 findings incl. R8-04/R8-17;
#15 implements A-4 and the N-1/N-4 fixes; #16 proposes ACE-PLAN-01–06;
#17 Lean review; #18–#22 literature; #23/#24 R8 repairs; #25
ERROR-row disposition (part of A-3) + N-1 follow-up; #26 implements
A-3; #27/#30–#33 Phase 5; #28 implements A-1/A-2/A-6/A-13/A-14/A-15;
#29 part of A-3; #34 part of A-6; #35 closure ledger (base
`2c45258`, not updated after); #36 part of A-6; #37 is A-12; #38/#39
Phase 5; #40 is A-11; #41 is A-10; #42 completes A-1's environment
clause. Research notes for this draft are in
`~/workspace/om-gate-e14-item3-research.md` (outside the repo).
