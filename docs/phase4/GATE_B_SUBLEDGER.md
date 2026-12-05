# Gate B per-finding sub-ledger (skeleton)

**Base:** `dev` @ f1fd9d0. **Compiled:** 2026-12-05 by Lumi, mechanically: every review ID matching the CLOSURE_LEDGER §5 families was grepped from tracked files in `docs/`, `lab/`, `tests/`. "Source row" columns are copied (truncated to 160 chars) from the summary table of the defining review doc; they are the **original** review-time values and may be stale. **No disposition below is final.** The Disposition, Evidence and Claim-level columns are TBD until filled by the owner and cross-reviewed, per the Nov 28 approval rule (Nova + Dee cross-review, Lumi verifies independently; Ace has left the project).

Owner split: the author side of the reviewed code dispositions; the other teammate cross-reviews. Dee: CLAUDE-R8-* (Dee's PR #8), NOVA-R10-*, GEMINI-R7-*, DEE-G26-*. Nova: DEE-R9-* (Nova's PR #9), ACE-R11-*, CLAUDE-G24-*/G24-*, NOVA-G28-*.

Allowed dispositions: CLOSED-FIXED (cite PR + merge commit), CLOSED-ACCEPTED-LIMITATION (cite where accepted), CLOSED-WITHDRAWN/NOT-A-BUG (with reason), DEFERRED (with reason and owner), OPEN. Claim levels: Conjecture, Empirical Observation, Proved, Lean-Verified.

Totals: 112 IDs.


## CLAUDE-R8-*  (owner: Dee; cross-review: Nova; source: docs/phase4/reviews/REVIEW_PR8_CLAUDE.md)

| ID | Source row (original) | Files mentioning it | Disposition | Evidence | Claim level | Cross-review |
| --- | --- | --- | --- | --- | --- | --- |
| CLAUDE-R8-00 | Target pinned: `c8e61a7`; files identical at `f398de6 / Info / Empirical Observation (git diff executed) / PASS / executed | REVIEW_PR8_CLAUDE.md | TBD | TBD | TBD | TBD |
| CLAUDE-R8-01 | All 2^\ / V\ / charge vectors on 13 cubic graphs ≤ 10 vertices, 3 edge maps: oracle, decoded CNF, PySAT, DPLL and Dee's label agree; all witnesses and refutations check / — / Empirical Observation (exhaustive over the finite set) / PASS / executed | REVIEW_PR8_CLAUDE.md, test_review_pr8_matched_instances.py | TBD | TBD | TBD | TBD |
| CLAUDE-R8-02 | Seed suite on 11 larger graphs (12–32 vertices, incl. registered ladders and disconnected unions): 1,144 instances agree / — / Empirical Observation / PASS / executed | REVIEW_PR8_CLAUDE.md | TBD | TBD | TBD | TBD |
| CLAUDE-R8-03 | Dee's graph constructors equal independent definitions (Petersen = GP(5,2), girth 5) / — / Empirical Observation / PASS / executed | REVIEW_PR8_CLAUDE.md | TBD | TBD | TBD | TBD |
| CLAUDE-R8-04 | moebius_ladder(n)` rejects n = 2, so the registered 4-vertex Möbius ladder (DISCOVERY_ROUND_01 §5.4) cannot be generated / Low / Empirical Observation / OPEN / executed | CLOSURE_LEDGER.md, REVIEW_PR8_CLAUDE.md, SKIP_XFAIL_DISPOSITIONS.md, test_review_pr8_matched_instances.py | TBD | TBD | TBD | TBD |
| CLAUDE-R8-05 | No clause or charge integrity check: instances whose clauses disagree with their graph/charges pass `validate_graph` + `validate_metadata`, and two get a **wron / High / Empirical Observation / OPEN / executed | REVIEW_PR24_CLAUDE.md, REVIEW_PR8_CLAUDE.md, matched_instances.py, review_pr8.py, test_matched_instances.py, test_review_pr8_matched_instances.py | TBD | TBD | TBD | TBD |
| CLAUDE-R8-06 | Edge-map integrity unchecked: swapped or duplicated `edge_ids` pass both validators, and Dee's own `validate_tseitin_assignment` then **rejects a genuine model* / Medium / Empirical Observation / OPEN / executed | REVIEW_PR8_CLAUDE.md, test_matched_instances.py | TBD | TBD | TBD | TBD |
| CLAUDE-R8-07 | encode_tseitin` accepts float or bool edge ids and unbounded ids; solvers later reject the instance. Cross-impact: my PR #10 certifier labelled such odd instanc / Medium / Empirical Observation / OPEN (certifier fix included, needs independent approval) / executed | REVIEW_PR8_CLAUDE.md, certify.py, matched_instances.py, test_matched_instances.py, test_proof_check.py | TBD | TBD | TBD | TBD |
| CLAUDE-R8-08 | components()` silently drops out-of-range edges; `validate_metadata` and `is_parity_satisfiable` never validate the graph, so the label flips on a hand-built in / Low / Empirical Observation / OPEN / executed | REVIEW_PR8_CLAUDE.md | TBD | TBD | TBD | TBD |
| CLAUDE-R8-09 | Metadata: `n_vertices`, `n_edges` and `family` are never checked; caller metadata silently overrides computed fields; the metadata dict is mutable inside the fr / Low / Empirical Observation / OPEN / executed | REVIEW_PR8_CLAUDE.md, matched_instances.py, test_matched_instances.py | TBD | TBD | TBD | TBD |
| CLAUDE-R8-10 | encode_tseitin(validate=False)` still validates; the flag has no effect / Info / Empirical Observation (M25 + code reading) / OPEN / executed | REVIEW_PR8_CLAUDE.md | TBD | TBD | TBD | TBD |
| CLAUDE-R8-11 | 18 malformed constructions are correctly rejected (§2.3 table) / — / Empirical Observation / PASS / executed | REVIEW_PR8_CLAUDE.md, test_review_pr8_matched_instances.py | TBD | TBD | TBD | TBD |
| CLAUDE-R8-12 | Disconnected even-total / odd-component and every A5 case are labelled correctly / — / Empirical Observation / PASS / executed | REVIEW_PR8_CLAUDE.md | TBD | TBD | TBD | TBD |
| CLAUDE-R8-13 | A3 primal and incidence signatures, counts, clause-length multiset and per-variable ± occurrences are exactly equal on 18,048 matched pairs / — / Empirical Observation / PASS / executed | REVIEW_PR8_CLAUDE.md, test_review_pr8_matched_instances.py | TBD | TBD | TBD | TBD |
| CLAUDE-R8-14 | generate_matched_tseitin_pair`'s pair assertions compare the graph with itself: a deliberately broken XOR3 encoder passes them; the A3 signatures catch it / Medium / Empirical Observation (mutation test) / OPEN / executed | REVIEW_PR8_CLAUDE.md, matched_instances.py | TBD | TBD | TBD | TBD |
| CLAUDE-R8-15 | Registered permutation suite (A2), 567 runs: statuses agree with the oracle, transformed witnesses hold, the recorded (π, ρ) witness isomorphism, DPLL reproduci / — / Empirical Observation / PASS / executed | REVIEW_PR8_CLAUDE.md, test_review_pr8_matched_instances.py | TBD | TBD | TBD | TBD |
| CLAUDE-R8-16 | A6 statistics on the registered ladders: R = 1.00 in all 27 cells; DPLL counts are r (even) and 2^(r+1) − 2 (odd). The pattern fails on other cubic graphs (repr / Info / Empirical Observation / N/A (exploratory result, not a defect) / executed | REVIEW_PR8_CLAUDE.md, review_pr8.py | TBD | TBD | TBD | TBD |
| CLAUDE-R8-17 | permute_matched_pair` is a correct relabelling (49/49) but does not record the induced edge-ID bijection that A2 requires; the A2 registered protocol is not in  / Low / Empirical Observation / OPEN / executed | CLOSURE_LEDGER.md, PRE_TEST_AMENDMENTS.md, REVIEW_PR8_CLAUDE.md, SKIP_XFAIL_DISPOSITIONS.md, test_review_pr8_matched_instances.py | TBD | TBD | TBD | TBD |
| CLAUDE-R8-18 | Duplicate production min-fill (rulings A1, B6): agrees on all 189 Tseitin-ladder labellings but disagrees with Nova's canonical `primal_min_fill_width` on 7/100 / Medium / Empirical Observation / OPEN / executed | REVIEW_PR8_CLAUDE.md, matched_instances.py, test_review_pr8_matched_instances.py | TBD | TBD | TBD | TBD |
| CLAUDE-R8-19 | Docs label "connected: satisfiable iff total charge even" Proved but cite only the summation argument (the *only if* direction) / Low / Empirical Observation (static reading) / OPEN / static | REVIEW_PR8_CLAUDE.md | TBD | TBD | TBD | TBD |
| CLAUDE-R8-20 | Both Python XOR3 encoders reproduce the Lean fixtures `xor3CNF_dimacs_true/false` exactly / Info / Empirical Observation (fixture text parsed from `Tseitin.lean`) / PASS / executed | REVIEW_PR8_CLAUDE.md, test_review_pr8_matched_instances.py | TBD | TBD | TBD | TBD |
| CLAUDE-R8-21 | DISCOVERY_ROUND_01 §6 and §6.1 path decompositions are valid on all registered sizes (ladder width ≤ 5; primal width ≤ 12 ≤ 17) / Info / Empirical Observation (finite check, not a proof review) / PASS / executed | REVIEW_PR8_CLAUDE.md | TBD | TBD | TBD | TBD |
| CLAUDE-R8-22 | STRUCTURAL_COUNTEREXAMPLES.md and Dee's tests do not cover invalid endpoints, missing clauses, edge-map integrity or non-integer ids, and test only one metadata / Low / Empirical Observation (static reading) / OPEN / static | REVIEW_PR8_CLAUDE.md | TBD | TBD | TBD | TBD |
| CLAUDE-R8-23 | solver_effort()` reports `verified` from an uncertified PySAT call; after PR #10 that is False for every UNSAT instance / Info / Empirical Observation / OPEN / executed | REVIEW_PR8_CLAUDE.md | TBD | TBD | TBD | TBD |
| CLAUDE-R8-24 | DISCOVERY_ROUND_01 §5.2 statements 1–6: proof read line by line, no gap found; consistent with the 18,048 pairs of R8-13 / — / Proved — elementary; independently reviewed here / PASS / static + executed | REVIEW_PR8_CLAUDE.md | TBD | TBD | TBD | TBD |

## NOVA-R10-*  (owner: Dee; cross-review: Nova; source: docs/phase4/reviews/REVIEW_PR10_NOVA.md)

| ID | Source row (original) | Files mentioning it | Disposition | Evidence | Claim level | Cross-review |
| --- | --- | --- | --- | --- | --- | --- |
| NOVA-R10-01 | Freeze guard does not meet B4 (unchecked fields authorise; B4 hash fields absent) / Medium / Empirical Observation / OPEN | OM-C001-R2_RUNNER.md, REVIEW_PR10_NOVA.md, freeze.py, test_freeze_enforcement.py, test_nova_runner_attacks.py, test_width_experiment.py, width_experiment.py | TBD | TBD | TBD | TBD |
| NOVA-R10-02 | Dry-run subset scheduling: authorised dry run with one index schedules 28, not 840 / Low / Empirical Observation / OPEN | OM-C001-R2_RUNNER.md, REVIEW_PR10_NOVA.md, freeze.py, test_freeze_enforcement.py, test_nova_runner_attacks.py, width_experiment.py | TBD | TBD | TBD | TBD |
| NOVA-R10-03 | Partial runs look complete (1-instance train run and partial combine report integrity passed, no partial marker) / Medium / Empirical Observation / OPEN | OM-C001-R2_RUNNER.md, REVIEW_PR10_NOVA.md, test_freeze_enforcement.py, test_nova_runner_attacks.py, width_experiment.py | TBD | TBD | TBD | TBD |
| NOVA-R10-04 | Fault-injection guard lives only in `run_split`; direct `run_specs`/`run_instance` applies faults to confirmatory specs / Medium / Empirical Observation / OPEN | OM-C001-R2_RUNNER.md, REVIEW_PR10_NOVA.md, test_freeze_enforcement.py, test_nova_runner_attacks.py, width_experiment.py | TBD | TBD | TBD | TBD |
| NOVA-R10-05 | Run/combine-time integrity trusts verification claims; a corrupted SAT model passes `integrity_report` (only `audit` re-verifies) / Medium / Empirical Observation / OPEN | OM-C001-R2_RUNNER.md, REVIEW_PR10_NOVA.md, test_freeze_enforcement.py, test_nova_runner_attacks.py, width_experiment.py | TBD | TBD | TBD | TBD |
| NOVA-R10-06 | integrity_report` raises `TypeError` on `decisions=None` instead of reporting a failure / Low / Empirical Observation / OPEN | OM-C001-R2_RUNNER.md, REVIEW_PR10_NOVA.md, test_nova_runner_attacks.py, width_experiment.py | TBD | TBD | TBD | TBD |
| NOVA-R10-07 | Audit recheck reports "regenerated certificate differs or is invalid" when no certificate was ever retained; proof-hash equality is stricter than validity / Low / Empirical Observation / OPEN | OM-C001-R2_RUNNER.md, REVIEW_PR10_NOVA.md, test_nova_runner_attacks.py, width_experiment.py | TBD | TBD | TBD | TBD |
| NOVA-R10-08 | read_jsonl` raises a raw `json.JSONDecodeError` on a malformed line / Info / Empirical Observation / OPEN | REVIEW_PR10_NOVA.md, test_freeze_enforcement.py, test_nova_runner_attacks.py, width_experiment.py | TBD | TBD | TBD | TBD |
| NOVA-R10-09 | records_to_rows` `bool()` coercion fabricates a certified SAT claim from `satisfiable="false"` (B5.2) / Medium / Empirical Observation / OPEN | REVIEW_PR10_NOVA.md, analyze_width.py, test_nova_gate_d_attacks.py, test_nova_runner_attacks.py | TBD | TBD | TBD | TBD |
| NOVA-R10-10 | records_to_rows` raises unhandled `KeyError` on explicit status with no `satisfiable` key / Low / Empirical Observation / OPEN | REVIEW_PR10_NOVA.md, test_nova_runner_attacks.py | TBD | TBD | TBD | TBD |
| NOVA-R10-11 | records_to_rows` silently coerces string numbers (`decisions="7"` → 7) / Info / Empirical Observation / OPEN | REVIEW_PR10_NOVA.md, test_nova_runner_attacks.py | TBD | TBD | TBD | TBD |
| NOVA-R10-12 | Population identity is never validated in the analysis path (B5.1); a fabricated confirmatory population gets PASS / High / Empirical Observation / OPEN | REVIEW_PR10_NOVA.md, analyze_width.py, test_nova_gate_d_attacks.py, test_nova_runner_attacks.py | TBD | TBD | TBD | TBD |
| NOVA-R10-13 | make_row` lone-UNSAT default `UNSAT_SOLVER_AGREEMENT_ONLY` overstates (no second solver ran) / Info / Empirical Observation / Fix proposed in this patch, awaiting Dee's review | REVIEW_PR10_NOVA.md, analyze_width.py, test_nova_runner_attacks.py | TBD | TBD | TBD | TBD |
| NOVA-R10-14 | Propagation count is implementation-defined; §3.6 pins the branch counter but not the UP interleaving / Medium / Empirical Observation / OPEN | REVIEW_PR10_NOVA.md, test_nova_dpll_tracer.py | TBD | TBD | TBD | TBD |
| NOVA-R10-15 | Retained certificate files are never re-read by audit, so a substituted `.drat` is undetectable / Info / Proved (code reading) / OPEN | OM-C001-R2_RUNNER.md, REVIEW_PR10_NOVA.md, test_freeze_enforcement.py, width_experiment.py | TBD | TBD | TBD | TBD |

## GEMINI-R7-*  (owner: Dee; cross-review: Nova; source: docs/phase4/reviews/REVIEW_PR7_GEMINI.md)

| ID | Source row (original) | Files mentioning it | Disposition | Evidence | Claim level | Cross-review |
| --- | --- | --- | --- | --- | --- | --- |
| GEMINI-R7-01 | Clean build, `#print axioms`, & `Sat.lean` inspection / **HIGH** / Empirical Observation` -> **`Lean-Verified`** (theorems) / **`Empirical Observation`** (CI log) / OPEN` -> **`PASS`** / Closed at `dev @ 1905067`. `Sat.lean` inspected; `lake build` passed (7354 jobs); all 12 PR #7 theorems + 6 test theorems audited with permitted axioms only and | RESPONSE_PR7_ACE.md, REVIEW_PR7_GEMINI.md | TBD | TBD | TBD | TBD |
| GEMINI-R7-02 | Repeated / non-injective variable IDs (`idx`) / **MEDIUM** / Proved` -> **`Lean-Verified`** (scoped limitation) / OPEN` -> **`PASS`** (Scoped Limitation) / Witness `k4_even_noninjective_idx_unsat` compiled and audited (`[propext, Quot.sound]`). Sound for one-way UNSAT; injectivity and positivity remain mandatory fo | RESPONSE_PR7_ACE.md, REVIEW_PR7_GEMINI.md | TBD | TBD | TBD | TBD |
| GEMINI-R7-03 | Self-loops & duplicate/tautological clauses in `xor3CNF / **LOW** / Proved` -> **`Lean-Verified`** (`selfLoop_odd_tseitin_unsat`) / **`Proved` + `Empirical Observation`** (`selfLoop_vertex0_tautologies`) / OPEN` -> **`PASS`** (Scoped Limitation) / selfLoop_odd_tseitin_unsat` audited (`[propext, Classical.choice, Quot.sound]`); `selfLoop_vertex0_tautologies` compiled cleanly (`decide`, no `#print axioms` l | RESPONSE_PR7_ACE.md, REVIEW_PR7_GEMINI.md | TBD | TBD | TBD | TBD |
| GEMINI-R7-04 | Global vs. componentwise charge docstring in `.lean / **LOW** / Proved` -> **`Lean-Verified`** (`disconnected_even_global_unsat`) / **`OPEN`** (Non-blocking hygiene) / Witness `disconnected_even_global_unsat` audited (`[propext, Classical.choice, Quot.sound]`). Gate C componentwise documentation requirement is satisfied via `T | RESPONSE_PR7_ACE.md, REVIEW_PR7_GEMINI.md | TBD | TBD | TBD | TBD |
| GEMINI-R7-05 | Variable index `0` polarity collision in `tseitinFixtureLiteral / **LOW** / Proved` -> **`Proved` + `Empirical Observation`** / OPEN` -> **`PASS`** (Scoped Limitation) / fixture_zero_index_collision` compiled cleanly in CI (no `#print axioms` line, so not promoted to `Lean-Verified`). Limitation already explicitly documented in  | RESPONSE_PR7_ACE.md, REVIEW_PR7_GEMINI.md | TBD | TBD | TBD | TBD |
| GEMINI-R7-06 | #print axioms` in library module & broad `import Mathlib / **LOW** / Empirical Observation` (unchanged) / **`OPEN`** (Non-blocking hygiene) / Confirmed in `lake_build_axioms.txt` (lines 504–515 emit 12 info messages on import). Non-blocking for mathematical integrity or Gate C. | RESPONSE_PR7_ACE.md, REVIEW_PR7_GEMINI.md | TBD | TBD | TBD | TBD |
| GEMINI-R7-07 | Full 8-axis soundness of all 12 exported PR #7 theorems / **INFO** / Proved` -> **`Lean-Verified`** / PASS` (Static) -> **`PASS` (`Lean-Verified`)** / All 12 exported theorems in `Millennium.Tseitin` + `Sat.lean` semantics verified by Lean 4.24.0 kernel with permitted standard axioms only and concrete `K4` odd | RESPONSE_PR7_ACE.md, REVIEW_PR7_GEMINI.md | TBD | TBD | TBD | TBD |
| GEMINI-R7-08 | Python `_xor3_clauses` fixture parity against repo package / **INFO** / Empirical Observation` (unchanged) / OPEN` -> **`PASS`** / Executed by Lumi against `om_lab.hard_instances._xor3_clauses`: both clause lists and all 16 truth-table cases passed. | RESPONSE_PR7_ACE.md, REVIEW_PR7_GEMINI.md | TBD | TBD | TBD | TBD |

## DEE-G26-*  (owner: Dee; cross-review: Nova; source: none (no single review doc))

| ID | Source row (original) | Files mentioning it | Disposition | Evidence | Claim level | Cross-review |
| --- | --- | --- | --- | --- | --- | --- |
| DEE-G26-01 | (no summary-table row found; see files) | CLOSURE_LEDGER.md, analyze_width.py, test_nova_gate_d_attacks.py | TBD | TBD | TBD | TBD |
| DEE-G26-04 | (no summary-table row found; see files) | CLOSURE_LEDGER.md, test_width_features.py | TBD | TBD | TBD | TBD |

## DEE-R9-*  (owner: Nova; cross-review: Dee; source: docs/phase4/reviews/REVIEW_PR9_DEE.md)

| ID | Source row (original) | Files mentioning it | Disposition | Evidence | Claim level | Cross-review |
| --- | --- | --- | --- | --- | --- | --- |
| DEE-R9-00 | Target commit `ed6d557` in dev’s history (Lumi `git` check) / Info / Proved (attested) / PASS / static | REVIEW_PR9_DEE.md | TBD | TBD | TBD | TBD |
| DEE-R9-01 | integrity_gates` reports only the first failure per check (breaks early) / Low / Proved (code reading) / OPEN / static | REVIEW_PR10_NOVA.md, REVIEW_PR9_DEE.md, test_width_synthetic.py | TBD | TBD | TBD | TBD |
| DEE-R9-02 | primary_disposition` says “interval includes zero” when bootstrap is `None` (unavailable) / Low / Proved (code reading) / OPEN / static | AMENDMENT_DISPOSITIONS.md, PRE_TEST_AMENDMENTS.md, REVIEW_PR10_NOVA.md, REVIEW_PR9_DEE.md, analyze_width.py | TBD | TBD | TBD | TBD |
| DEE-R9-03 | fit_degree_adjusted` hard-codes `rel_det > 1e-12` as M3 singularity threshold; undocumented / Low / Proved (code reading) / OPEN / static | REVIEW_PR10_NOVA.md, REVIEW_PR9_DEE.md, analyze_width.py | TBD | TBD | TBD | TBD |
| DEE-R9-04 | analyze_rows` does not filter `status == "ERROR"` rows; `TypeError` on `float(None)` if caller bypasses `records_to_rows / Medium / Proved (code reading) / OPEN / static | REVIEW_PR10_NOVA.md, REVIEW_PR9_DEE.md, analyze_width.py, test_nova_runner_attacks.py, test_width_features.py, test_width_synthetic.py | TBD | TBD | TBD | TBD |
| DEE-R9-05 | check_seed_manifest.phase1_seeds_below_10m` is `all(...) is False` — name inverted / Info / Proved (code reading) / FAIL (naming) / static | REVIEW_PR10_NOVA.md, REVIEW_PR9_DEE.md, analyze_width.py, test_width_synthetic.py | TBD | TBD | TBD | TBD |
| DEE-R9-06 | M0/M1/M2/M3 arithmetic matches module docstring formulas / — / Proved (code reading) / PASS / static | REVIEW_PR9_DEE.md | TBD | TBD | TBD | TBD |
| DEE-R9-07 | Primary decision rules match `DISCOVERY_ROUND_01_s3.10.md` on implemented clauses / — / Proved (code reading) / PASS-with-caveat (see R9-18) / static | REVIEW_PR9_DEE.md | TBD | TBD | TBD | TBD |
| DEE-R9-08 | Min-fill is a valid upper bound on treewidth (any elimination width ≥ exact min = treewidth) / — / Proved (standard) / PASS / static | REVIEW_PR9_DEE.md | TBD | TBD | TBD | TBD |
| DEE-R9-09 | Replay path is an independent code path from selection / — / Proved (code reading) / PASS / static | REVIEW_PR9_DEE.md, test_width_synthetic.py | TBD | TBD | TBD | TBD |
| DEE-R9-10 | Heuristic width ≥ exact min elimination width on fixed fixtures / — / Empirical Observation / OPEN / needs execution | REVIEW_PR9_DEE.md, test_width_synthetic.py | TBD | TBD | TBD | TBD |
| DEE-R9-11 | Heuristic ordering is a permutation and replays to its reported width / — / Empirical Observation / OPEN / needs execution | REVIEW_PR9_DEE.md, test_width_synthetic.py | TBD | TBD | TBD | TBD |
| DEE-R9-12 | Tie-breaking `(fill, variable_id)` matches prereg on a constructed tie fixture / — / Empirical Observation / OPEN / needs execution | REVIEW_PR9_DEE.md, test_width_synthetic.py | TBD | TBD | TBD | TBD |
| DEE-R9-13 | Synthetic regimes 1–10 from `ADVERSARIAL_REVIEW_01` §6.4 produce the analytically predicted disposition / — / Empirical Observation / OPEN / needs execution | REVIEW_PR9_DEE.md | TBD | TBD | TBD | TBD |
| DEE-R9-14 | No solver outcome, label, or test-set info leaks into `width_features.py / — / Proved (code reading) / PASS / static | REVIEW_PR9_DEE.md | TBD | TBD | TBD | TBD |
| DEE-R9-15 | Relabelling sensitivity documented as a limitation and probed via `width_reversed / — / Proved (code reading) / PASS / static | REVIEW_PR9_DEE.md, test_width_synthetic.py | TBD | TBD | TBD | TBD |
| DEE-R9-16 | Pilot output M1 = −0.042, CI [−0.151, +0.051], M2 = +0.167, M3 = +0.127 internally consistent with the code / — / Empirical Observation / OPEN / needs execution | REVIEW_PR9_DEE.md | TBD | TBD | TBD | TBD |
| DEE-R9-17 | Bootstrap and point MAE are row-weighted, not equal-cell-weighted; sample size is `len(cell)`, not fixed 30 / Medium / Proved (code reading) / OPEN / static + needs execution | PRE_TEST_AMENDMENTS.md, REVIEW_PR10_NOVA.md, REVIEW_PR9_DEE.md, analyze_width.py, test_width_features.py, test_width_synthetic.py | TBD | TBD | TBD | TBD |
| DEE-R9-18 | No reproducibility gate implemented, though §3.10 lists “reproducibility gates fail” as INCONCLUSIVE / Medium / Proved (code reading) / OPEN / static | PRE_TEST_AMENDMENTS.md, REVIEW_PR10_NOVA.md, REVIEW_PR9_DEE.md, analyze_width.py, test_nova_runner_attacks.py, test_width_features.py | TBD | TBD | TBD | TBD |
| DEE-R9-19 | effort_only_disposition` ignores integrity gates too, contrary to its docstring (“ignoring the verification gate”) / Info / Proved (code reading) / OPEN / static | REVIEW_PR10_NOVA.md, REVIEW_PR9_DEE.md, analyze_width.py | TBD | TBD | TBD | TBD |
| DEE-R9-20 | check_seed_manifest` uses two inconsistent “phase 1” thresholds (`10^7` vs `102126`) / Low / Proved (code reading) / OPEN / static | REVIEW_PR10_NOVA.md, REVIEW_PR9_DEE.md, analyze_width.py, test_width_synthetic.py | TBD | TBD | TBD | TBD |

## ACE-R11-*  (owner: Nova; cross-review: Dee; source: docs/phase4/reviews/REVIEW_PR11_ACE.md)

| ID | Source row (original) | Files mentioning it | Disposition | Evidence | Claim level | Cross-review |
| --- | --- | --- | --- | --- | --- | --- |
| ACE-R11-01 | T1 / INFO / Proved / PASS | REREVIEW_PR11_LIT_ACE.md, REVIEW_PR11_ACE.md | TBD | TBD | TBD | TBD |
| ACE-R11-02 | T2 / INFO / Proved / PASS | REREVIEW_PR11_LIT_ACE.md, REVIEW_PR11_ACE.md | TBD | TBD | TBD | TBD |
| ACE-R11-03 | T3 / MEDIUM / Proved / FAIL | REREVIEW_PR11_LIT_ACE.md, REVIEW_PR11_ACE.md | TBD | TBD | TBD | TBD |
| ACE-R11-04 | T4 / HIGH / Proved / FAIL | REREVIEW_PR11_LIT_ACE.md, REVIEW_PR11_ACE.md, test_ace_literature_counterexamples.py | TBD | TBD | TBD | TBD |
| ACE-R11-05 | T5 / MEDIUM / Proved / FAIL | REREVIEW_PR11_LIT_ACE.md, REVIEW_PR11_ACE.md | TBD | TBD | TBD | TBD |
| ACE-R11-06 | T6 / LOW / Proved / PASS | REREVIEW_PR11_LIT_ACE.md, REVIEW_PR11_ACE.md | TBD | TBD | TBD | TBD |
| ACE-R11-07 | T7 / MEDIUM / Proved, conditional / FAIL | REREVIEW_PR11_LIT_ACE.md, REVIEW_PR11_ACE.md | TBD | TBD | TBD | TBD |
| ACE-R11-08 | T8 / MEDIUM / Proved / FAIL | REREVIEW_PR11_LIT_ACE.md, REVIEW_PR11_ACE.md | TBD | TBD | TBD | TBD |
| ACE-R11-09 | T9 / INFO / Proved / PASS | REREVIEW_PR11_LIT_ACE.md, REVIEW_PR11_ACE.md | TBD | TBD | TBD | TBD |
| ACE-R11-10 | T10 / HIGH / Proved / FAIL | REREVIEW_PR11_LIT_ACE.md, REVIEW_PR11_ACE.md | TBD | TBD | TBD | TBD |
| ACE-R11-11 | T11 / HIGH / Proved / FAIL | GATEC_LIT_SIGNOFF_ACE.md, REREVIEW_PR11_LIT_ACE.md, REVIEW_PR11_ACE.md, WIDTH_TSEITIN_LITERATURE.md | TBD | TBD | TBD | TBD |
| ACE-R11-12 | T12 / HIGH / Proved / FAIL | REREVIEW_PR11_LIT_ACE.md, REVIEW_PR11_ACE.md | TBD | TBD | TBD | TBD |
| ACE-R11-13 | T13 / MEDIUM / Proved / FAIL | REREVIEW_PR11_LIT_ACE.md, REVIEW_PR11_ACE.md | TBD | TBD | TBD | TBD |
| ACE-R11-14 | T14 / MEDIUM / Proved / FAIL | REREVIEW_PR11_LIT_ACE.md, REVIEW_PR11_ACE.md | TBD | TBD | TBD | TBD |
| ACE-R11-15 | T15 / HIGH / Proved / FAIL | REREVIEW_PR11_LIT_ACE.md, REVIEW_PR11_ACE.md | TBD | TBD | TBD | TBD |
| ACE-R11-16 | T16 / INFO / Proved / PASS | REREVIEW_PR11_LIT_ACE.md, REVIEW_PR11_ACE.md | TBD | TBD | TBD | TBD |
| ACE-R11-17 | T17 / MEDIUM / Proved / FAIL | REREVIEW_PR11_LIT_ACE.md, REVIEW_PR11_ACE.md | TBD | TBD | TBD | TBD |
| ACE-R11-18 | T18 / HIGH / Proved / FAIL | GATEC_LIT_SIGNOFF_ACE.md, REREVIEW_PR11_LIT_ACE.md, REVIEW_PR11_ACE.md, WIDTH_TSEITIN_LITERATURE.md | TBD | TBD | TBD | TBD |
| ACE-R11-19 | T19 / HIGH / Proved / FAIL | GATEC_LIT_SIGNOFF_ACE.md, REREVIEW_PR11_LIT_ACE.md, REVIEW_PR11_ACE.md, WIDTH_TSEITIN_LITERATURE.md | TBD | TBD | TBD | TBD |
| ACE-R11-20 | Section 1 graph conventions / MEDIUM / Proved / FAIL | GATEC_LIT_SIGNOFF_ACE.md, REREVIEW_PR11_LIT_ACE.md, REVIEW_PR11_ACE.md, WIDTH_TSEITIN_LITERATURE.md | TBD | TBD | TBD | TBD |
| ACE-R11-21 | Section 4 subsumption audit / HIGH / Proved / Empirical Observation / FAIL | GATEC_LIT_SIGNOFF_ACE.md, REREVIEW_PR11_LIT_ACE.md, REVIEW_PR11_ACE.md, WIDTH_TSEITIN_LITERATURE.md | TBD | TBD | TBD | TBD |
| ACE-R11-22 | New November 2026 literature / HIGH / Empirical Observation / Conjecture / OPEN | GATEC_LIT_SIGNOFF_ACE.md, REREVIEW_PR11_LIT_ACE.md, REVIEW_PR11_ACE.md, TR26_332_PROOF_AUDIT.md, WIDTH_TSEITIN_LITERATURE.md | TBD | TBD | TBD | TBD |
| ACE-R11-23 | Prior citation markers / LOW / Empirical Observation / OPEN | GATEC_LIT_SIGNOFF_ACE.md, REREVIEW_PR11_LIT_ACE.md, REVIEW_PR11_ACE.md, WIDTH_TSEITIN_LITERATURE.md | TBD | TBD | TBD | TBD |

## CLAUDE-G24-*  (owner: Nova; cross-review: Dee; source: docs/phase4/reviews/REVIEW_PR24_CLAUDE.md)

| ID | Source row (original) | Files mentioning it | Disposition | Evidence | Claim level | Cross-review |
| --- | --- | --- | --- | --- | --- | --- |
| CLAUDE-G24-01 | Hand-built copy of a valid odd K4 instance with `n_vars=6.0`. `validate_metadata` returns `True`, because every comparison is by value. The label stays right an / Medium / Empirical Observation / OPEN, **required** | REVIEW_PR24_CLAUDE.md, matched_instances.py, review_pr8.py, test_proof_check.py | TBD | TBD | TBD | TBD |
| CLAUDE-G24-02 | Two docstrings overclaim. `generate_matched_tseitin_pair` says "A mutation to `xor3_clauses` therefore cannot silently pass"; `_check_matched_pair_cnf` says an  / Low / Empirical Observation (+ Proved, for the remark on `parity_flip` below) / OPEN, **required** (docstrings). Optional: a 16-assignment truth-table self-check of `xor3_clauses | REVIEW_PR24_CLAUDE.md, matched_instances.py, test_review_pr8_matched_instances.py | TBD | TBD | TBD | TBD |
| CLAUDE-G24-03 | MAX_DECLARED_VARS = 10**6` bounds allocation: `primal_graph` stays fast, under 0.01 s at 3·10^4 declared variables and about 1.6 s at 10^6. It does not bound mi / Low / Empirical Observation (one machine, two runs) / Non-blocking. Options: a cap relative to the edge count; documenting it as an allocation guard; or the canonical min-fill skipping isolated variables (Nova's fr | REVIEW_PR24_CLAUDE.md, matched_instances.py | TBD | TBD | TBD | TBD |
| CLAUDE-G24-04 | encode_tseitin` and `validate_metadata` accept float and bool charges (`1.0`, `True`). This is harmless in meaning: labels, solvers and the certifier all agree. / Info / Empirical Observation / Optional | REVIEW_PR24_CLAUDE.md, matched_instances.py, test_tseitin_multigraph.py, tseitin_multigraph.py | TBD | TBD | TBD | TBD |
| CLAUDE-G24-05 | validate_encoding` documents `ValueError`, but some unusual hand-built inputs raise `TypeError`: `edge_ids` containing `None`, or a clause that is not iterable. / Info / Empirical Observation / Optional | REVIEW_PR24_CLAUDE.md, matched_instances.py | TBD | TBD | TBD | TBD |
| CLAUDE-G24-06 | _check_matched_pair_cnf` checks the clause-length multiset, occurrence profile and primal signature, but not the A3 incidence signature. Members can differ only / Info / Empirical Observation / Optional | REVIEW_PR24_CLAUDE.md, matched_instances.py | TBD | TBD | TBD | TBD |
| CLAUDE-G24-07 | Two nits. An unrelated two-line explanatory comment was deleted from `test_disconnected_even_total_charge_can_be_component_odd_and_unsat`. The `TypeError` text  / Info / Empirical Observation (diff reading) / Optional | REVIEW_PR24_CLAUDE.md, matched_instances.py | TBD | TBD | TBD | TBD |
| CLAUDE-G24-08 | (no summary-table row found; see files) | REVIEW_PR24_CLAUDE.md, matched_instances.py | TBD | TBD | TBD | TBD |

## G24-*  (owner: Nova; cross-review: Dee; source: docs/phase4/reviews/REVIEW_PR24_CLAUDE.md)

| ID | Source row (original) | Files mentioning it | Disposition | Evidence | Claim level | Cross-review |
| --- | --- | --- | --- | --- | --- | --- |
| G24-01 | Fixed. Both validators reject a non-int `n_vars` with `ValueError`. | REVIEW_PR24_CLAUDE.md, matched_instances.py, test_review_pr8_matched_instances.py | TBD | TBD | TBD | TBD |
| G24-02 | Fixed. The docstrings now state the limit, naming `sign_swap`. Nit: they cite `test_r8_14_dee_pair_assertions_miss_a_broken_encoder_that_a3_catches`, which `1d0 | REVIEW_PR24_CLAUDE.md | TBD | TBD | TBD | TBD |
| G24-03 | Fixed. The cap is documented as an allocation guard. | REVIEW_PR24_CLAUDE.md | TBD | TBD | TBD | TBD |
| G24-04 | Fixed. `encode_tseitin` refuses float and bool charges, and the fuzz accepts nothing non-canonical. The exception type is a new issue, G24-08 below. | REVIEW_PR24_CLAUDE.md, review_pr8.py, test_review_pr8_matched_instances.py | TBD | TBD | TBD | TBD |
| G24-05 | Fixed for non-iterable clauses, which now give `ValueError`. Still open (Info): `None` inside `edge_ids` gives `TypeError` from both validators. Nit: the module | REVIEW_PR24_CLAUDE.md | TBD | TBD | TBD | TBD |
| G24-06 | Fixed. A per-clause variable-set check was added, and no legitimate or permuted pair is rejected. | REVIEW_PR24_CLAUDE.md, matched_instances.py | TBD | TBD | TBD | TBD |
| G24-07 | Fixed. The error messages are split by type, and this patch restores the deleted comment at Dee's request. | REVIEW_PR24_CLAUDE.md | TBD | TBD | TBD | TBD |
| G24-08 | (no summary-table row found; see files) | PRE_TEST_AMENDMENTS.md, REVIEW_PR24_CLAUDE.md, SKIP_XFAIL_DISPOSITIONS.md, test_review_pr8_matched_instances.py | TBD | TBD | TBD | TBD |

## NOVA-G28-*  (owner: Nova; cross-review: Dee; source: none (no single review doc))

| ID | Source row (original) | Files mentioning it | Disposition | Evidence | Claim level | Cross-review |
| --- | --- | --- | --- | --- | --- | --- |
| NOVA-G28-01 | (no summary-table row found; see files) | CLOSURE_LEDGER.md, PRE_TEST_AMENDMENTS.md, test_width_experiment.py, width_experiment.py | TBD | TBD | TBD | TBD |
| NOVA-G28-02 | (no summary-table row found; see files) | CLOSURE_LEDGER.md, PRE_TEST_AMENDMENTS.md, analyze_width.py, test_nova_gate_d_attacks.py | TBD | TBD | TBD | TBD |

*Phase 4 is NOT complete; nothing about P vs NP is claimed.*
