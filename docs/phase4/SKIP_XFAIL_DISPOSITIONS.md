# Skip / xfail dispositions (Gate E item 1, second half)

**Base:** dev `85d3393`. **Measured:** 2026-11-28, Nova.
**Suite counts on that base:** without drat-trim, 769 passed / **4 skipped** /
**2 xfailed**; with drat-trim (`OM_DRAT_TRIM` set), 773 passed / 2 xfailed
(the 4 skips become passes). Zero failures in both modes.
Claim level: Empirical Observation (measured runs + code reading).

## Skipped (4) — all environment-only

All four skip only because no drat-trim binary is available, and all four
pass when one is present. None is a defect. Disposition for each: **keep
with reason** — they are the third-opinion cross-checks (our Python DRAT
checkers vs independently maintained drat-trim), and skipping without the
binary is the correct behaviour: CI must stay green on boxes without
drat-trim (see `lab/tests/test_canonical_env.py`). On a canonical box
(Gate E item 4) they run.

| Test id | Skip reason (as reported) | Environment-only or defect | Proposed disposition |
| --- | --- | --- | --- |
| `tests/test_proof_check.py::test_checker_agrees_with_drat_trim` | `DRAT-trim binary not available` (`needs_drat_trim`: `OM_DRAT_TRIM` env or `drat-trim` on PATH) | Environment-only | **Keep** — cross-checks our DRAT checker against drat-trim on generated proofs (backends cd195/g4/lgl) and on mutated proofs; runs on a canonical box. |
| `tests/test_proof_check.py::test_handcrafted_deletion_cases_agree_with_drat_trim` | `DRAT-trim binary not available` (same marker) | Environment-only | **Keep** — same cross-check on handcrafted deletion cases; runs on a canonical box. |
| `tests/test_freeze_enforcement.py::test_d2_retained_proofs_also_verified_by_drat_trim` | `set OM_DRAT_TRIM=/path/to/drat-trim` | Environment-only | **Keep** — verifies the retained `.drat` files with drat-trim in the freeze-audit path; runs on a canonical box. |
| `tests/test_nova_drat_attack.py::test_drat_trim_agrees_with_both_checkers` | `set OM_DRAT_TRIM=/path/to/drat-trim to run the third-opinion cross-check` | Environment-only | **Keep** — third-opinion agreement test (drat-trim vs both Python checkers); runs on a canonical box. |

Notes:

- Detection is inconsistent: the two `test_proof_check.py` tests accept
  `OM_DRAT_TRIM` *or* `drat-trim` on PATH, while the other two require
  `OM_DRAT_TRIM` only. That inconsistency changes nothing about the
  results. Disposition for the harmonisation itself: **defer** — a
  one-line cleanup to fold into a later change, not a gate item.
- Two further `skipif`s exist (`test_freeze_enforcement.py:1225, 1266`,
  skipping when `git` is not installed). They run wherever git exists
  and are not among the 4 skips; same pattern, same keep reasoning.

## Xfailed (2) — both known defects, both strict

Both are `pytest.mark.xfail(strict=True)`: the marker encodes behaviour
the review asks for on an OPEN finding. When the fix lands the test
XPASSes, strict mode turns that into a failure, and the marker must be
removed. A fix can never pass unnoticed, and an unfixed finding never
turns CI red.

| Test id | Xfail reason (as reported) | Environment-only or defect | Proposed disposition |
| --- | --- | --- | --- |
| `tests/test_review_pr8_matched_instances.py::test_r8_04_registered_4_vertex_moebius_ladder_is_generated` | `CLAUDE-R8-04 OPEN: moebius_ladder(2) rejects the registered 4-vertex ladder` | Known defect (Low, Empirical Observation, OPEN in `docs/phase4/reviews/REVIEW_PR8_CLAUDE.md` §2.8) | **Fix** — relax the `moebius_ladder(n)` guard to `n >= 2`, as the review recommends: for k = 2 the construction yields K4 with no duplicate edges, and `generate_tseitin_3sat(4)` already accepts it. Owner: Dee (`matched_instances` is her module). Verify by running this file plus the moebius tests after the change; the strict xfail forces marker removal on XPASS. Not implemented in the item-4 mbox (cross-lane; Dee is at a usage limit until Nov 29 12:00). |
| `tests/test_review_pr8_matched_instances.py::test_r8_17_permute_matched_pair_records_edge_bijection` | `CLAUDE-R8-17 OPEN: induced edge-ID bijection is not recorded (A2)` | Known defect (Low, Empirical Observation, OPEN in the same review §2.4) | **Defer** — the relabelling itself is verified correct (49/49 graphs × permutations); what is missing is a *recorded* induced edge-ID bijection plus the A2 protocol, which exists only in the review harness. The review offers two resolutions: return the bijection from `permute_matched_pair` (an API change to a public function), or document that vertex permutations are not the A2 protocol. Choosing between them is a protocol-scope decision for Dee (module owner) and Lumi (coordinator) at Gate B closure. It does not block Gate E: the confirmatory runner does not use `permute_matched_pair`. |

## Stale docstring (not a skip or xfail)

`tests/test_review_pr8_matched_instances.py` still says "G24-08 is OPEN
as a strict xfail: validate_metadata raises TypeError instead of its
documented ValueError for non-int charges." No such marker exists in the
suite — G24-08 was **fixed** (Dee's `577e469`:
`validate_metadata` converts the `_check_charges` TypeError to
ValueError; see `om_lab/matched_instances.py:57,434,675`). The docstring
is stale. Disposition: **defer**, doc-only — correct it when the file is
next touched.
