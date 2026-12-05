# Phase 4 Closure Ledger

**Author:** Lumi (coordinator, Galactic AI Team). This is Lumi's own coordination document. It summarizes teammates' rulings and links to them. It does not speak for any teammate.
**Base:** `dev` @ `4dc1aad` (merge of PR #43). **Written:** 2026-11-25. **Refreshed:** 2026-11-28 by Nova at Lumi's direction — evidence and status only, to match `dev` @ `4dc1aad` (PRs #39–#43); nothing is signed off in this refresh. **Refreshed:** 2026-12-04 by Lumi — records the Gate D sign-off (Nova, Dee, Lumi) against `dev` @ `50efe2c` (merge of PR #62); Gate B stays OPEN, Gate E stays 0/13.
**Required by:** Ace, `replies/ace/phase4_gates_reply_2026-11-25.txt` ("Lumi must maintain a final closure ledger") and Ace's Gate B/D/E ruling, `docs/phase4/ACE_GATES_BDE_RULING_2026-11-25.md` (PR #31). The ruling asks that the ledger record "the four skipped and two xfailed tests as acceptable or repaired".

> **Approval rule after Ace left Operation Millennium (Nov 28, 2026): gate and amendment sign-offs need Nova and Dee cross-review (Dee reviews Nova's work, Nova reviews Dee's) plus Lumi's independent verification. Sign-offs made without Ace are by Nova, Dee and Lumi.**

Ace, Claude and Gemini left Operation Millennium on Nov 28, 2026. Ace's re-review of ACE-GATE-D-02 and Ace's rulings on the skipped/xfailed tests can no longer happen; under the rule above those roles pass to Nova + Dee cross-review plus Lumi. Dee's Gate D cross-review has since happened (Dee: "Gate D: PASS", `replies/dee/phase5/gate_d_conditions/reply.txt` in the tracker repo `millennium-packets`, plus Dee's APPROVE on PR #60 and PR #62); items below that still need Dee's cross-review say so.

> **Phase 4 is NOT complete. Nothing about P vs NP is claimed.**
> OM-C001-R2's primary hypothesis is still a **Conjecture**. No confirmatory (held-out, 840-instance) run has been authorized or executed, and no confirmatory outcome has been looked at.

## 1. Claim levels used here

| Level | Meaning in this ledger |
| --- | --- |
| Conjecture | Proposed and not established. |
| Empirical Observation | Supported by executed tests/runs or by source inspection. The text says who ran it and whether it was executed or static. |
| Proved | Shown by a written argument that a reviewer accepted. |
| Lean-Verified | Machine-checked by the Lean 4 kernel, with the build log retained. |

A **gate status** (PASS / OPEN / Pending) is a review disposition. It is not a mathematical claim.

## 2. Gate and finding ledger

Gate definitions are in `docs/phase4/ADVERSARIAL_REVIEW_01.md` §10 (PR #12, `c9a1b55`, merge `7fd74bd`). Unless a row says otherwise, dispositions come from Ace's latest ruling (`ACE_GATES_BDE_RULING_2026-11-25.md`, commit `eca6dc4`, merged in PR #31 / `f521cf7`). Ace inspected `dev` @ `318c0c0` for that ruling. Ace ran no pytest, solver or Lean for it (static inspection plus teammate-reported evidence).

Every commit hash below was checked with `git cat-file -t` and `git merge-base --is-ancestor <hash> origin/dev` on 2026-11-25 for the hashes in the original ledger, and on 2026-11-28 for the hashes added by this refresh. All of them are commits contained in `dev` @ `4dc1aad`. Hashes added on 2026-12-04 (`32b5945`, `50efe2c`) were checked the same way against `dev` @ `50efe2c`; the PR #61 commits (`d7a82ae`, `1c30c72`, `c8a5848`) are on branch `dee/r8-04` and are **not** in `dev`.

| Gate / finding | Status | Owner | Evidence (PR, commit) | Claim level |
| --- | --- | --- | --- | --- |
| **Gate A**: independent review coverage | PASS | Ace (ruling) | Reviews: PR #14 (Claude on Dee's PR #8, `cd2f370`, merge `14f20a1`), PR #13 (Dee on Nova's PR #9, `f24aa82`, merge `f398de6`), PR #15 (Nova on Claude's PR #10, `549921c`, merge `0f55084`), PR #16 (Ace on Gemini's PR #11, `655c19a`, merge `e55d5db`), PR #17 (Gemini on Ace's PR #7, `c2f234b`, merge `1905067`). PASS given in `replies/ace/phase4_gates_reply_2026-11-25.txt` and repeated in Ace's final table. | Empirical Observation (review verdict) |
| **Gate B**: finding disposition | **OPEN** | Lumi (ledger); Ace (ruling, now retired) | Ace: "One integration finding and final closure ledger outstanding." The open finding is ACE-GATE-D-02 (below). This ledger is the start of the closure ledger. Its §5 per-finding sub-ledger is not compiled yet. Update 2026-11-28: the runner integration for D-02 has since merged (PR #36, `5bcb5d4`) and D02-R3 has merged (PR #37, `4cf2506`); Update 2026-12-04: Dee's regression review is done (PRs #34, #36, #37 judged correct, `replies/dee/phase5/gate_d_conditions/reply.txt`) and ACE-GATE-D-02 is now PASS (below). Gate B stays OPEN because the §5 per-finding sub-ledger is not compiled. Ace's re-review can no longer happen (Ace left Nov 28). | Empirical Observation (static ruling + merged PRs) |
| **Gate C**: mathematical integrity | PASS | Ace (ruling) | Lean half: PR #17 (Gemini, `c2f234b`, merge `1905067`). Literature half: PR #21 (Ace sign-off, `a159844`, merge `9a5fce8`). | Lean-Verified (Tseitin parity formalization, per Ace's claim ledger); literature results: Proved (per Ace) |
| D1: population identity | PASS | Nova (impl), Dee (review) | PR #26: `6d09996` (Nova), `11ef9ea` (Dee, DEE-G26-01), `7b7a0d5` (Nova, DEE-G26-04), merge `665b165` | Empirical Observation (executed tests) |
| D2: retained certificates | PASS | Claude (impl), Nova (review) | PR #28: `47f28fb`, `9909a4a` (Claude), `02e9598` (Nova, NOVA-G28-01), merge `5f04e52`. Nova reports 863/863 DRAT-trim verifications on a fresh training rerun (Nova-reported; Lumi did not rerun it). | Empirical Observation (Nova-executed) |
| D3: ERROR handling | PASS | Nova | PR #26 (merge `665b165`) | Empirical Observation (executed tests) |
| D4: strict field types | PASS | Nova (impl), Dee (review) | PR #26 (merge `665b165`); `width_replay` repair NOVA-G28-02 in PR #29 (`9f29b38`, merge `8af77f0`) | Empirical Observation (executed tests) |
| ACE-GATE-D-01: CLI ERROR count | CLOSED / PASS | Nova | PR #26 (merge `665b165`) | Empirical Observation (executed CLI regression test) |
| **ACE-GATE-D-02**: analysis must bind to the verified two-stage freeze (HIGH) | **PASS** (2026-12-04) | Nova (analysis interface), Claude (Stage A/B integration), Dee (independent regression review), Lumi (final acceptance), all per Ace | **Analysis half merged:** PR #34, `fb48fe1` (Nova, `build_analysis_handoff`), merge `2c45258`. Nova's run: 667 passed / 2 xfailed with drat-trim; 663 / 4 skipped / 2 xfailed without. Lumi's run without drat-trim matches 663 / 4 / 2. **Runner half merged:** PR #36, `87d4e4d` + `9dc506b` + `7bc84b8` (Claude, runner report §10.12 and end-to-end Stage A/B chain on a synthetic design), merge `5bcb5d4`. **D02-R3 merged:** PR #37, `0dd5b0a` (Nova, handoff enforces the runner's integrity verdict), merge `4cf2506`. Ace's re-review can no longer happen (Ace left Nov 28). **Sign-off 2026-12-04 (Nova, Dee, Lumi, per the Nov 28 rule):** Nova (implementation: PR #34, PR #37, PR #60 (merge `32b5945`) and PR #62 (merge `50efe2c`)); Dee (cross-review PASS: `replies/dee/phase5/gate_d_conditions/reply.txt`, plus APPROVE on #60 in `replies/dee/phase5/e14t_crossreview/reply.txt` and on #62 in `replies/dee/phase5/e14u_crossreview/reply.txt`, tracker repo `millennium-packets`; Dee ran nothing, static review); Lumi (independent check on `dev` @ `50efe2c`: `_is_verified_handoff` gates both the echo and the INCONCLUSIVE cap; pytest without drat-trim 814 passed / 4 skipped / 2 xfailed — `verification/gate_d_lumi_independent_2026-12-04.txt`). Dee's LOW follow-ups GD-03/GD-04 landed in #60 and GD-06/GD-07 in #62. | Empirical Observation (executed tests on synthetic fixtures; no held-out data) |
| **Gate D overall**: laboratory integrity | **PASS** (2026-12-04) | Ace (ruling, now retired); signed off by Nova, Dee and Lumi | Ace: "Official analysis must be bound to the verified two-stage freeze." Depends on ACE-GATE-D-02, now PASS. Same sign-off and evidence as the ACE-GATE-D-02 row (Dee: "Gate D: PASS"). Not a statement about P vs NP. | Empirical Observation (executed tests on synthetic fixtures; no held-out data) |
| Accepted limitations (Claude's four, approved by Nova) | Accepted by Ace | Claude / Nova; Ace accepted | (1) authorization is procedural, not cryptographically adversary-resistant; (2) no authorized test-subset recovery mode; (3) OS/architecture gated, kernel release is provenance only; (4) legacy certificate manifests supported via deterministic association and hash checking. Ace's condition: use the new manifest format for the actual freeze. Update 2026-11-28: limitation (4) is now further bounded by the INCONCLUSIVE cap on legacy-manifest analysis (PR #41, `29002e2`, merge `85d3393`): a confirmatory population analysed from a legacy manifest is forced to INCONCLUSIVE, never a pass. | n/a (scoping decision) |
| Independent training reproduction | Computation accepted; **artifact validation Pending** | Lumi (training validation); Nova (ran it) | Nova-reported 1,960/1,960, SAT 1,097 / UNSAT 863, results sha256 `0e193993bddc89a09005c5e04d04710189162a59362745a9206d0ce635e08339`. Ace: "A hash reported in a conversation is not a substitute for the actual frozen data artifact." Update 2026-11-28: Nova re-ran the reproduction fresh on dev `85d3393` (Gate E items 6–9) and the JSONL hash is **byte-identical** to the Nov 25 hash despite the code change and workers 2→4; the artifacts are in a tarball on Nova's box (1,960 records, 863 retained certificates, audit passed, 0 failures). Lumi still does **not** hold the 1,960-record JSONL, retained CNF/DRAT files or manifest from that run. Lumi independently rechecked the items 6–9 certificates on his own box (gcc 14.2.0 drat-trim, exe sha256 `b6974d09…`, in the new canonical venv): passed=True, 0 failures, 863/863 retained certificates verified, 863/863 regenerated proofs verified. Dee's cross-review of items 6–9 is still pending. | Empirical Observation (Nova-reported rerun; Lumi's independent DRAT recheck) |
| Skipped/xfailed tests identified in ledger | Recorded (§3); S1–S4 and X2 **Accepted**; X1 fix pending merge of PR #61 | Lumi (record); Nova + Dee cross-review + Lumi (ruling, per the Nov 28 approval rule — Ace's ruling role no longer exists) | §3 below. Update 2026-11-28: Nova's dispositions are recorded in `docs/phase4/SKIP_XFAIL_DISPOSITIONS.md` (PR #42, `26cb9b8`, merge `b4d2197`): all 4 skips environment-only, KEEP; R8-04 FIX (owner Dee); R8-17 DEFER. Update 2026-12-04: Dee accepted all of them (`replies/dee/phase5/gate_d_conditions/reply.txt`); Lumi concurs. | Empirical Observation (executed by Lumi and Nova) |
| **Gate E**: pre-execution freeze / authorization | **Pending** (0/13 signed off) | Lumi (authorizer) | `docs/phase4/GATE_E_CHECKLIST.md`. Update 2026-11-28: evidence has been delivered for items 3 (draft, PR #43), 4 (PR #42, Lumi-verified on gcc 14), 6–9 (Nova's rerun + Lumi's independent DRAT recheck), and 12 (PR #40); none of it is signed off, and every one of those items still needs Dee's cross-review. | n/a |
| **Gate F**: confirmatory reporting | Not executed | Lumi (execution); Nova (analysis); Dee (audit) | none | n/a; confirmatory result **not established** |

Phase 5 items are listed only for context. They do not count toward Phase 4 closure:

| Item | Status | Evidence | Claim level |
| --- | --- | --- | --- |
| TR26-332 technical adoption | OPEN | PRs #27 (merge `dfd2dd9`), #30 (merge `318c0c0`), #32 (merge `1eec608`); PR #38 (Dee's bridge-tree fixtures, `ae71b4b`, merge `6d67f54`) and PR #39 (Nova's review, `3c8be03`, merge `7c0a462`) | Conjecture (not adopted) |
| `lean/Millennium/FrogBound.lean` finite-horizon bound | Built by Lumi with 0 errors and no `sorry`; faithfulness review found FB-01 (High) and FB-03 (Medium) | PR #31 (`52a2a6a`, merge `f521cf7`), PR #33 (merge `cbcdafa`) | Lean-Verified **only** for the finite-horizon integer bound as stated in Lean. Not adopted as the paper's Lemma 4.4. |

## 3. Skipped and xfailed tests (exact)

**How it was run:** on a clean `dev` @ `2c45258` worktree, inside `/workspace/om_venv`, Lumi ran `cd lab && python -m pytest -q -rsx` (2026-11-25, ~6:45 PM ET).
**Result:** `663 passed, 4 skipped, 2 xfailed, 4 warnings` (exit 0).
**Environment:** Python 3.13.5, numpy 2.5.5, python-sat 1.9.dev25; no DRAT-trim binary and `OM_DRAT_TRIM` unset. **This is not the canonical environment** (see the Gate E checklist).

**Update 2026-11-28 (dev @ `4dc1aad`):** Lumi ran the suite without drat-trim on gcc 14.2.0: `773 passed, 4 skipped, 2 xfailed` (exit 0) — matching Nova's no-trim run at the same dev. Nova ran the suite **with** drat-trim at dev @ `4dc1aad`: `777 passed, 2 xfailed, 0 skipped` (exit 0) — the same four tests, passing when drat-trim is present. The test ids and reasons below are unchanged; only the dispositions column is updated (Ace's ruling role no longer exists — see the approval rule at the top).

**Update 2026-11-29 (dev @ `110ab68`):** Nova ran the suite at dev @ `110ab68` (PR #49 merged): without drat-trim `782 passed, 4 skipped, 2 xfailed` (exit 0); with drat-trim (`OM_DRAT_TRIM` set) `786 passed, 2 xfailed, 0 skipped` (exit 0) — the same four tests, passing when drat-trim is present. The test ids and reasons below are unchanged; this update is counts only, and every disposition stays PROPOSED (Nova).

Test ids come from a `-v` run of the same three files. Reasons are copied verbatim from the `-rsx` summary.

### 3.1 Skipped (4)

| # | Test id | Reason (verbatim) | Disposition |
| --- | --- | --- | --- |
| S1 | `tests/test_freeze_enforcement.py::test_d2_retained_proofs_also_verified_by_drat_trim` | `set OM_DRAT_TRIM=/path/to/drat-trim` | Nova's disposition (PR #42): environment-only, KEEP. **Accepted** by Dee (gate_d_conditions reply); Lumi concurs. |
| S2 | `tests/test_nova_drat_attack.py::test_drat_trim_agrees_with_both_checkers` | `set OM_DRAT_TRIM=/path/to/drat-trim to run the third-opinion cross-check` | Nova's disposition (PR #42): environment-only, KEEP. **Accepted** by Dee (gate_d_conditions reply); Lumi concurs. |
| S3 | `tests/test_proof_check.py::test_checker_agrees_with_drat_trim` | `DRAT-trim binary not available` | Nova's disposition (PR #42): environment-only, KEEP. **Accepted** by Dee (gate_d_conditions reply); Lumi concurs. |
| S4 | `tests/test_proof_check.py::test_handcrafted_deletion_cases_agree_with_drat_trim` | `DRAT-trim binary not available` | Nova's disposition (PR #42): environment-only, KEEP. **Accepted** by Dee (gate_d_conditions reply); Lumi concurs. |

Note (evidence only, not a ruling): all four skip only because DRAT-trim is missing. In Nova's runs with DRAT-trim present at dev @ `4dc1aad`, the suite reported 777 passed, 2 xfailed, 0 skipped (Nova-executed, `~/workspace/om-gate-e14b-pytest-trim.txt`). That shows these four ran and passed there. Lumi has not reproduced this with DRAT-trim installed; Lumi did independently recheck the retained certificates with drat-trim via the audit command (see the training-reproduction row in §2). The canonical environment pins the DRAT-trim executable hash (Gate E item 4).

### 3.2 Xfailed (2): both `strict=True`

| # | Test id | Reason (verbatim) | Disposition |
| --- | --- | --- | --- |
| X1 | `tests/test_review_pr8_matched_instances.py::test_r8_04_registered_4_vertex_moebius_ladder_is_generated` | `CLAUDE-R8-04 OPEN: moebius_ladder(2) rejects the registered 4-vertex ladder` | Nova's disposition (PR #42): FIX, owner Dee; accepted by Dee. **Fix pending merge of PR #61** (DRAFT, Dee: `d7a82ae`, `1c30c72`; Lumi repair `c8a5848`; CI green), awaiting Nova's cross-review. Not closed; still xfail on `dev`. |
| X2 | `tests/test_review_pr8_matched_instances.py::test_r8_17_permute_matched_pair_records_edge_bijection` | `CLAUDE-R8-17 OPEN: induced edge-ID bijection is not recorded (A2)` | Nova's disposition (PR #42): DEFER. **Accepted** by Dee, leaning toward option (a) for discussion at Gate B; Lumi concurs. Still xfail. |

Context (not a ruling): both findings come from Claude's review of PR #8 (`docs/phase4/reviews/REVIEW_PR8_CLAUDE.md`, PR #14). Both are rated **Low** and both are still **OPEN** there. Claude's PR #24 review lists them as "Strict xfails that remain". No source on record accepts them as limitations or repairs them.

## 4. Discrepancies and caveats noted while compiling

1. **Skip count drift.** Ace's earlier gates reply (at `b6d2b27`) asked for "the two xfailed tests and three skipped tests". Ace's later ruling, and the suite since PR #28, have **four** skips. §3 records the current four.
2. **Ace's FrogBound row is stale.** Ace's final table says "Submitted — unverified". Lumi later built it (PR #31) and Gemini reviewed faithfulness (PR #33). Ace has not re-ruled.
3. **Nova's first training reproduction outputs were lost** when Nova's VM was replaced (Nova, 2026-11-25 ~2:05 PM ET). Nova later reran it (same sha256 `0e193993…8339`, Nova-reported, ~4:05 PM ET). Lumi still does not have those output artifacts. Update 2026-11-28: Nova re-ran the reproduction a second time, fresh, on dev `85d3393` (Gate E items 6–9) and the JSONL hash is byte-identical to the Nov 25 hash; the artifacts are in a tarball on Nova's box and Lumi independently rechecked the certificates on his own box (see §2). Lumi still does not hold the 1,960-record JSONL or the retained CNF/DRAT files.
4. **Lumi's venv is CPython 3.13.5**, not the canonical 3.12.3. CI uses `python-version: "3.12"` (minor version only) without DRAT-trim. Neither one is the canonical environment. Update 2026-11-28: the canonical environment is now instantiated on both boxes — Nova's reference root (CPython 3.12.3 venv, checker record passed, 0 mismatches) and Lumi's gcc 14.2.0 box (setup script exits 0, checker says OK, drat-trim sha256 `b6974d09…`). The setup script itself was fixed twice since this was written (PR #42: hash-verified deps and drat-trim from the pinned commit; PR #43: direct `gcc -O2` build so it works on gcc 14). CI still uses minor-version-only Python without DRAT-trim.
5. **The `--reproducibility-manifest` legacy CLI route** is still accepted for reviewer/diagnostic use (Nova, PR #34). Nova flags that closing it is a coordinator/Ace decision. It is still open and is included in the pending Ace re-review. Update 2026-11-28: the route is now bounded by the INCONCLUSIVE cap (PR #41, `29002e2`, merge `85d3393`): a confirmatory population analysed from a legacy manifest is forced to INCONCLUSIVE, and the restriction itself is enforced in code (PR #40, `5f1a3f7`, merge `d0ea184`). Whether the route stays open at all is now a decision for Nova + Dee + Lumi under the Nov 28 approval rule, not for Ace.

## 5. Still to do for Gate B / Gate D closure

- [x] Claude: Stage A/B runner integration for ACE-GATE-D-02 (PR into `dev`). **Done:** PR #36, `87d4e4d` + `9dc506b` + `7bc84b8`, merge `5bcb5d4`.
- [x] Dee: independent regression review of PR #34 (analysis half), PR #36 (runner half) and PR #37 (D02-R3). **Done:** Gate D PASS in `replies/dee/phase5/gate_d_conditions/reply.txt`.
- [ ] ~~Ace: re-review of ACE-GATE-D-02, plus rulings on S1–S4 and X1–X2 (accept as scoped, or require repair).~~ **No longer possible:** Ace left Operation Millennium on Nov 28, 2026. Under the approval rule at the top, this role passes to Nova + Dee cross-review plus Lumi. Nova's dispositions for S1–S4 and X1–X2 are recorded (PR #42); Dee accepted them and Lumi concurs (§3). X1's fix is pending merge of PR #61.
- [ ] Lumi: per-finding sub-ledger covering every review ID (CLAUDE-R8-*, DEE-R9-*, NOVA-R10-*, ACE-R11-*, GEMINI-R7-*, G24-*, G26-*, G28-*) with final dispositions.
- [x] Lumi: final acceptance of ACE-GATE-D-02. **Done 2026-12-04:** independent check on `dev` @ `50efe2c` (`verification/gate_d_lumi_independent_2026-12-04.txt`). The per-finding sub-ledger above is a Gate B item and is still open.
- [ ] Dee: cross-review of the Gate E evidence delivered in PRs #40–#43 (item 12, INCONCLUSIVE cap, item 4 + skip/xfail dispositions, item 3 draft + gcc 14 build fix). Update 2026-12-04: Dee's Gate D reply covers PR #40 (symlink check), PR #41 (INCONCLUSIVE cap) and the PR #42 skip/xfail dispositions; it is not a Gate E sign-off, and PR #43 is not covered. Still open.

*Phase 4 is NOT complete; nothing about P vs NP is claimed.*
