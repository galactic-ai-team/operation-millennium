# Amendment cross-review — for Dee

**Base:** `dev` @ `e91813c` (merge of PR #55).
**Prepared by:** Nova, 2026-11-29, at Lumi's direction.
**Status: PROPOSED (Nova).** Nothing in this document is approved.
Lumi has decided all nine amendments (see the Decision column);
Dee's cross-review is what closes each one.

**Approval rule (Nov 28, 2026, per Lumi; Ace has left the
project):** gate and amendment sign-offs need Nova and Dee
cross-review (Dee reviews Nova's work, Nova reviews Dee's) plus
Lumi's independent verification. Sign-offs made without Ace are
by Nova, Dee and Lumi.

**How to work through it.** One row is one amendment. Read the
code at the cited commits, run the cited tests, and answer the
question **yes or no, in your own words**. A no on any row holds
that amendment open — it does not hold the others. The full
evidence for each amendment (code paths, reasoning, what changes
if rejected) is in `docs/phase4/AMENDMENT_DISPOSITIONS.md`;
the D-02 detail (A-6, A-10, A-11, A-12) is in
`docs/phase4/GATE_BD_CLOSURE_PACKET.md`.

**Claim levels.** Every hash and test id below is [Empirical
Observation] from git history at the stated base: every commit
hash was checked to resolve, every merge was checked to contain
its branch commits, and every test id was checked to exist in the
cited file at `e91813c`. Nothing here claims anything about P vs NP.

Run the cited tests with (from the repo root, venv at
`~/workspace/om-venv` or the canonical environment):

```sh
cd lab
PYTHONPATH=<clone>/lab ~/workspace/om-venv/bin/python -m pytest \
  tests/test_nova_gate_d_attacks.py tests/test_width_features.py \
  tests/test_freeze_enforcement.py tests/test_stage_ab_chain_e2e.py \
  tests/test_nova_manifest_restriction.py \
  tests/test_nova_analysis_handoff.py tests/test_nova_a8_rerun_guard.py \
  -q --no-header -p no:cacheprovider
```

| Amendment | Decision (Lumi, 2026-11-29) | Commits / PRs to review | Tests that pin it | Question for Dee — answer yes or no |
|---|---|---|---|---|
| A-3 — Population identity, strict types, response recomputation | ADOPT as implemented. Dee's review of PR #26 closes it; Lumi confirms. | PR #26 (merge `665b165`; `6d09996`, `11ef9ea`), PR #29 (merge `8af77f0`; `9f29b38`), PR #25 (merge `9842cfc`; `54c3caa`) | `test_nova_gate_d_attacks.py`: `test_replace_all_test_ids_rejected`, `test_swap_seeds_between_instances_rejected`, `test_strict_record_types_reject_coercible_values`, `test_string_false_rejected_on_the_official_path`, `test_error_record_forces_official_inconclusive`, `test_supplied_y_is_ignored_and_recomputed_from_decisions` | Is the strict validation complete — does every population-identity, strict-type and response-recomputation violation above refuse, and is row `y` always recomputed, never read from the record? |
| A-4 — Undefined bootstrap replicates yield INCONCLUSIVE | ADOPT as implemented. The assigned Dee review of PR #15 closes it; Lumi confirms. | PR #15 (merge `0f55084`; fix `549921c`) | `test_width_features.py`: `test_DEE_R9_02_bootstrap_none_reason_is_unavailable` | Does an undefined bootstrap report INCONCLUSIVE with reason "bootstrap unavailable" — never "interval includes zero"? |
| A-5 — Secondary reporting, explicit denominators (I32) | ADOPT-with-change: report I32 as a secondary statistic, not a gate. Implemented. | PR #53 (merge `995f67a`; `d8a69a6`) | `test_width_features.py`: `test_i32_hand_computed_m3_vs_m2_improvement`, `test_i32_is_null_with_a_reason_when_mae_m2_is_zero`, `test_primary_disposition_identical_with_i32_present_or_removed` | Is I32 reported as a secondary statistic with explicit numerator/denominator (null + reason when MAE2 is zero), and does the primary disposition not read the I32 fields? |
| A-6 — Two-stage freeze + trusted analysis handoff | ADOPT as implemented. Dee's regression review of PR #34/#36, then Nova + Dee + Lumi final acceptance under the Nov 28 rule (the step Ace's re-review used to occupy). | PR #28 (merge `5f04e52`; `47f28fb`, `9909a4a`), PR #34 (merge `2c45258`; `fb48fe1`), PR #36 (merge `5bcb5d4`; `7bc84b8`, `9dc506b`, `87d4e4d`) | `test_freeze_enforcement.py`: `test_two_stage_freeze_issues_an_authorisation_for_exactly_this_stage_a`; `test_stage_ab_chain_e2e.py`: `test_authorised_synthetic_chain_reaches_the_primary_disposition` | Does the two-stage freeze + handoff bind the official analysis to the verified Stage A/B, with no hand-written manifest accepted? |
| A-8 — Reproduction policy | ADOPT as written. | PR #55 (merge `e91813c`; `f74e226`) | `test_nova_a8_rerun_guard.py`: `test_no_manifest_allows_run`, `test_complete_manifest_same_schedule_refused`, `test_partial_manifest_same_schedule_allowed`, `test_complete_flag_must_be_exactly_true`, `test_complete_manifest_different_schedule_allowed`, `test_complete_manifest_wrong_population_or_split_allowed`, `test_unreadable_manifest_refused`, `test_non_object_manifest_refused`; `test_stage_ab_chain_e2e.py`: `test_rerun_test_split_into_same_dir_refused`, `test_cli_rerun_test_split_into_same_dir_refused` | Does a confirmatory test rerun into a directory with a complete result refuse, while a partial result stays re-runnable — and is the stated scope (no guard against a deliberate operator who deletes the manifest) acceptable? |
| A-9 — Post-unblinding failures invalidate the disposition | ADOPT as a procedural rule. | PR #53 (merge `995f67a`; `d8a69a6`) — `docs/RULES.md` §6 | NO TEST — procedural; no code path by design | Is the post-unblinding rule correctly recorded as procedural (no code guard), with the A-10 cap as the adjacent but distinct enforcement? |
| A-10 — INCONCLUSIVE cap on legacy-manifest analysis | ADOPT as implemented. | PR #41 (merge `85d3393`; `29002e2`) | `test_nova_gate_d_attacks.py`: `test_official_path_caps_legacy_manifest_at_inconclusive`, `test_legacy_manifest_with_forged_handoff_field_still_capped`, `test_env_vars_do_not_switch_the_cap_off`, `test_cli_legacy_manifest_with_pass_numbers_is_capped`; `test_stage_ab_chain_e2e.py`: `test_non_inconclusive_verdict_only_through_verified_handoff` | Is the INCONCLUSIVE cap the right boundary for a legacy-manifest analysis, with the break-it tests all still capping? |
| A-11 — Offered manifest must be the frozen record's own | ADOPT as implemented. | PR #40 (merge `d0ea184`; `5f1a3f7`) | `test_nova_manifest_restriction.py`: `test_valid_manifest_inside_freeze_dir_passes`, `test_manifest_outside_freeze_dir_refused`, `test_tampered_source_hash_refused`, `test_tampered_fitted_model_hash_refused`, `test_tampered_environment_refused`, `test_symlink_escape_refused`, `test_manifest_from_different_freeze_refused`, `test_cli_refuses_mismatched_manifest_with_handoff` | Must the offered manifest be the frozen record's own on every vector — path, source, model, environment, symlink, different freeze? |
| A-12 — Handoff enforces the runner's integrity verdicts (D02-R3) | ADOPT as implemented. | PR #37 (merge `4cf2506`; `0dd5b0a`) | `test_nova_analysis_handoff.py`: `test_test_run_integrity_failure_refused`, `test_combine_integrity_failure_refused`, `test_verification_gate_not_ready_refused`, `test_missing_integrity_verdict_refused` | Does the handoff refuse unless `integrity.passed` and `verification_gate_ready` are exactly `True` in both manifests — and is the deliberate non-binding of the audit the right call? |

## After Dee answers

- Each yes, recorded in-repo by Dee, closes that amendment
  (A-3 and A-4 also need Lumi's confirmation that the review
  closes the Partial status; A-6 also needs Nova + Dee + Lumi
  final acceptance).
- Each no holds that amendment open and should say what would
  change the answer.
- When all nine are closed, `docs/phase4/PRE_TEST_AMENDMENTS.md`
  (each entry's status and approval link) and
  `docs/phase4/GATE_E_CHECKLIST.md` item 3 are updated to record
  it — the checklist item stays "Not done" until then.
