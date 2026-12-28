# Stage A runbook — items 5, 10 and 11 at a future execution commit

**Base:** `dev` @ `2867c52` (merge of PR #47). **Prepared by:** Nova,
2026-11-28. **Status of this document:** procedure only. It creates
no Stage A, no Stage B and no execution commit, and it authorises
nothing. Every step names who runs it; **Lumi authorises** — no
other step in this runbook is an authorisation.

**Approval rule (Nov 28, 2026, per Lumi; Ace has left the project):
gate and amendment sign-offs need Nova and Dee cross-review (Dee
reviews Nova's work, Nova reviews Dee's) plus Lumi's independent
verification. Sign-offs made without Ace are by Nova, Dee and Lumi.**

`<repo>` is a checkout of `galactic-ai-team/operation-millennium`
at `dev`; `<python>` is a CPython 3.12.3 interpreter with the lab
dependencies installed (see PR #42 for the canonical environment).
The canonical environment is CPython 3.12.3, numpy 2.5.5, PySAT
1.9.dev25, CaDiCaL `cd195` / 1.9.5 via PySAT, Linux x86_64, workers
4, watchdog 600 s, max attempts 3, branch budget 10,000, no
wall-clock cutoff, certificate retention required. `<drat-trim>`
is a drat-trim binary built from the pinned source commit
`2e3b2dc0` (see the hash table below).

**Claim level:** every expected output in this runbook is an
Empirical Observation from runs already made at `05fffc0` or
earlier, or from the code at `2867c52` read directly. Nothing in
this document claims anything about P vs NP, and no held-out
instance (70–99 / the 840-instance population) is generated, run
or read by any step in it.

## Prerequisites (already true; not steps in this runbook)

- The training records are independently reproduced (Gate E items
  6–9): `confirmatory_train_results.jsonl`, 1,960 records, sha256
  `0e193993bddc89a09005c5e04d04710189162a59362745a9206d0ce635e08339`,
  with retained certificates and certificate manifest
  (`confirmatory_train_certificate_manifest.json`, sha256
  `b75993bb78ccb782efed64e249f1094ff6663d3445c75b0bf4a90f566ed80237`).
  The artifacts are in Nova's tarball
  `~/workspace/operation-millennium-gate-e6-9.tar.gz` on Nova's box
  (sha256 `0958c1bec35fe48fa42690790a1ae36c029efa9a936be66e1d501089058ff70b`);
  Lumi independently rechecked the certificates on his own box.
  Dee's cross-review of items 6–9 is still owed.
- The canonical environment is instantiated (PR #42) and the
  checker record passes with 0 mismatches.
- The execution commit is chosen and checked out. It **must
  contain `05fffc0`** (the PR #46 merge, which finished the
  non-executing preflight). The stage-a command refuses any head
  that does not contain it (see Step 2).

## Recorded hashes that must stay unchanged (e14g check, at `05fffc0`)

Recompute these at the execution commit (Step 1) and compare. Any
difference from the values below means the frozen paths changed
again: STOP and re-run the impact check (e14g-style) before
building. The two source hashes that moved in e14f must match
their **new** values below — they must not move again.
(Three sources have since moved in reviewed PRs; see the
2026-12-21 addendum below for the current values Step 1
compares against.)

Source hashes (`wx.source_hashes()`, 9 files):

| File | SHA-256 |
|------|---------|
| `analyze_width.py` | `9d83e197e4832b88ff9fb177e78893685c76a6b46e5d138eeafc196b56d298a2` |
| `certify.py` | `9e74fa98cd34c9ca016ec3cd242ff60255de60ec2441ffb0a38f3fd124547843` |
| `features.py` | `cdd709ecb35a99ccd73730ff0e6ab9b013c5949c4381ea4cec40843069012b0a` |
| `freeze.py` | `6dcef71c48b9eedd7bd32b693c2f5738f36d83eafb4845d9ab1fd7bac0639e62` |
| `generators.py` | `e917be5a5f540dd77d46a07639e7ee4469372d4a157028783d9e4dd1d5dc8d6e` |
| `proof_check.py` | `54a43c695b03b1902d8ff5cbc1265046500be1f505c15f364b58a203433ce07f` |
| `solvers.py` | `22d45227b1dffdcfa3ce45cad6e18430b99b3d85646bdd90598887a74017e17e` |
| `width_experiment.py` | `d204958cd99085d313854ebdf739762614747fa8cfb36de13cebe5105b29a31a` |
| `width_features.py` | `9826a3a36944754c4846dee19c110938894c4ca4dd8cd9a715eddcab3c28e54a` |

Function hashes (`wx.function_hashes()`, 6 functions):

| Function | SHA-256 |
|----------|---------|
| `analyze_width.capped_log_effort` | `13b571ca4030a5fb1d6ffc2ca2ff6bf7fa9359c61438bf3d3429ffa0444bbf32` |
| `analyze_width.confirmatory_seed` | `f29fc2bb4601d12e3bfea434326bdee46c86e39d6a5b53157d6fb548f6595024` |
| `generators.generate_random_3sat` | `00a4edad329174277977791a36d11e80eb48724e4a18e206d24c7bbea9311afa` |
| `proof_check.check_drat` | `08c6e1b78d2b6ba69801f33962c621bc1f83decb634bad4bd2c7c944c37ab1d4` |
| `solvers.solve_dpll` | `890a3bfb8d02d9784e331829fe993bbc9469795ee2e4d4cf767253f99688c43a` |
| `width_features.primal_min_fill_width` | `92f8155253b54ad17a40240d05220bc1ce9c3a5ba4abf8362ad81fe6d2a52855` |

Population and document hashes:

| Hash | Value |
|------|-------|
| Test schedule sha256 (840 instances) | `573d52a6147ebab299f0ff7031d148ff96477c931a25a5c0f109f6c5ac0f4602` |
| Train schedule sha256 (1,960 instances) | `7db33862027868d9458a4e02e2c69a48663a4e5117c3dbe724d187c8e4c1a191` |
| Protocol `docs/phase3/DISCOVERY_ROUND_01.md` | `a7972a7a6af32495ff88dd9a6a79fe7da006b3ff46c9bb9f7d8ed0a4451158df` |
| `docs/phase4/ADVERSARIAL_REVIEW_01.md` | `94ea25ba9b4b1daf5ac0267034e06dd1f1a35dfb78278a00d5fff422eb1ae6a0` |
| `docs/phase4/reviews/REVIEW_PR11_ACE.md` | `fe69af46649e75d7214c7a93a12d03df15a581e554bcf1bd1f2a1b4b5fbcd1ff` |
| `fit_fingerprint` (M0/M1 fit) | `741caf421cec86344dc98d42be9a83336222fb370bffc4942fa278bb073744c8` |
| `fitted_model.json` (whole document) | `ae5de307545f2dfa1ff9c8c3ae9de494a01021db2a6d517e927e59eba3b7f2ec` |
| Training records `confirmatory_train_results.jsonl` | `0e193993bddc89a09005c5e04d04710189162a59362745a9206d0ce635e08339` |
| drat-trim, gcc 13.3.0 `-O2` | `fcc6f026604615b98830dc70e62dcea2518a0437c6df3673ffa0d41e473cd9d7` |
| drat-trim, gcc 14.2.0 `-O2` | `b6974d090765ed6191d94fede7a082e58b5020c655865a27a2ad98214f6a3f74` |

The environment pins are the 19 sha256-pinned dependencies in
`lab/constraints-om-c001-r2.txt`; that file is itself a frozen
path, so the Step 1 clean-tree check covers it. The seed-manifest
hash is pinned by Stage A and re-checked by `verify_stage_a`
against the running code; it was not part of the e14g comparison.

## Hash refresh addendum (2026-12-21, at `dev` @ `61e3a95`)

The e14g table above is the record at `05fffc0` and is kept as
history. Three frozen sources have legitimately moved since,
each in reviewed PRs. Step 1 comparisons at the execution
commit use the values in this addendum. Nova recomputed every
value below at `dev` @ `61e3a95` on 2026-12-21; Lumi
independently recomputed `analyze_width.py` to the same value.
[Empirical Observation]

Source hashes (`wx.source_hashes()`, 9 files) at `61e3a95`:

| File | SHA-256 | vs e14g record |
|------|---------|----------------|
| `analyze_width.py` | `dc6e5a07d49144a8dc45ec2786a2eea063b3e626d301ab48a7eac433494e964c` | moved (e14t/e14u, A-5 I32, PR #65, PR #73) |
| `certify.py` | `9e74fa98cd34c9ca016ec3cd242ff60255de60ec2441ffb0a38f3fd124547843` | unchanged |
| `features.py` | `cdd709ecb35a99ccd73730ff0e6ab9b013c5949c4381ea4cec40843069012b0a` | unchanged |
| `freeze.py` | `55d5bfb78ca1a498a33bd894370bcd4c04f0f7cfca5fa9a62811bd1268ca2373` | moved (e14h ancestry guard) |
| `generators.py` | `e917be5a5f540dd77d46a07639e7ee4469372d4a157028783d9e4dd1d5dc8d6e` | unchanged |
| `proof_check.py` | `54a43c695b03b1902d8ff5cbc1265046500be1f505c15f364b58a203433ce07f` | unchanged |
| `solvers.py` | `22d45227b1dffdcfa3ce45cad6e18430b99b3d85646bdd90598887a74017e17e` | unchanged |
| `width_experiment.py` | `5885d86b28e6d087923e813ca3055c08a01bacf59b5b3b03270b45be86c3d4b2` | moved (e14o A-8 run guard) |
| `width_features.py` | `9826a3a36944754c4846dee19c110938894c4ca4dd8cd9a715eddcab3c28e54a` | unchanged |

Everything else in the e14g table recomputes to the recorded
value at `61e3a95`: all 6 function hashes, both schedule
hashes (train `7db33862027868d9458a4e02e2c69a48663a4e5117c3dbe724d187c8e4c1a191`,
test `573d52a6147ebab299f0ff7031d148ff96477c931a25a5c0f109f6c5ac0f4602`),
the 3 frozen docs, `fit_fingerprint`
`741caf421cec86344dc98d42be9a83336222fb370bffc4942fa278bb073744c8`,
`fitted_model.json`
`ae5de307545f2dfa1ff9c8c3ae9de494a01021db2a6d517e927e59eba3b7f2ec`,
and the training records hash
`0e193993bddc89a09005c5e04d04710189162a59362745a9206d0ce635e08339`
(1,960 lines, from the retained e6-9 artifacts). The drat-trim
build hashes are build records and were not recomputed here.
This addendum is Gate E item 5 evidence for Dee's items 4–9
cross-review; item 5 remains not signed off.

## Execution-commit addendum (2026-12-28, coordinator decision by Lumi)

Execution commit: 46f6afd (dev, PR #76 merge). This commit contains 05fffc0 and is the commit at which Step 1 is run. Later docs-only commits (PR #77 and the item 5 recording commit) do not change any frozen path; the frozen-source hashes in the 2026-12-21 addendum were rechecked at this commit. The execution commit is not the recording commit; the recording commit is identified by this note.

Nova ran Step 1 at `46f6afd` on 2026-12-28 in a clean checkout:
`head: 46f6afd9648b40387e53795ab0d854f38ac030c3`,
`tree_clean: True`, `dirty: []`, `available: True`; all 9 source
hashes match the 2026-12-21 addendum, all 6 function hashes, both
schedule hashes, the 3 frozen docs, `fit_fingerprint`
`741caf42…44c8` and beta 0.016669187716168814 recompute to the
recorded values. [Empirical Observation] Item 5 remains not
signed off until Dee's review and Lumi's formal Step 1
verification are recorded.

## Step 1 — Item 5: frozen-paths clean-tree check

**Who runs it:** Nova or Lumi (read-only; either may run it).

**Commands:**

```
cd <repo>
git rev-parse HEAD
PYTHONPATH=<repo>/lab <python> -c "
from om_lab import freeze
prov = freeze.git_provenance(paths=freeze.frozen_repo_paths())
print('head:', prov['head'])
print('tree_clean:', prov['tree_clean'])
print('dirty:', prov['dirty'])
print('available:', prov['available'])"
```

Then the hash re-check (same values as the table above):

```
cd <repo>/lab
PYTHONPATH=<repo>/lab <python> -c "
from om_lab import freeze, width_experiment as wx
print('source_hashes:', wx.source_hashes())
print('function_hashes:', wx.function_hashes())
print('test schedule:', freeze.schedule_sha256(freeze.expected_test_specs()))
print('train schedule:', freeze.schedule_sha256(freeze.expected_training_specs()))"
sha256sum <repo>/docs/phase3/DISCOVERY_ROUND_01.md <repo>/docs/phase4/ADVERSARIAL_REVIEW_01.md <repo>/docs/phase4/reviews/REVIEW_PR11_ACE.md
sha256sum <records>/confirmatory_train_results.jsonl
```

And the fit re-check (training records only; no test instance is
touched):

```
cd <repo>/lab
PYTHONPATH=<repo>/lab <python> -c "
from om_lab import analyze_width as aw, width_experiment as wx
records = wx.read_jsonl('<records>/confirmatory_train_results.jsonl')
rows = aw.records_to_rows(records)
print('fit_fingerprint:', aw.fit_fingerprint(aw.fit_m0_m1(rows)))
print('beta:', aw.fit_m0_m1(rows)['beta'])"
```

**Expected output:** `tree_clean: True`, `dirty: []`,
`available: True`, `head` equal to the execution commit recorded
by `git rev-parse HEAD`; every hash equal to the table above;
`fit_fingerprint` `741caf42…44c8`, beta 0.016669187716168814.

**STOP condition:** `tree_clean` is False, `dirty` is non-empty,
`head` differs from the recorded execution commit, or any hash
differs from the table. **Do not build.** A dirty tree means an
uncommitted change to a frozen path; a hash difference means the
frozen paths changed again since `05fffc0`. In either case the
impact must be re-checked (e14g-style) and the execution commit
re-chosen before Step 2.

## Step 2 — Item 10: build Stage A

**Who runs it:** Nova runs the command (she maintains the
runner / freeze interface). **Lumi authorises** — the build
itself is not an authorisation; authorisation is Step 4, run by
Lumi only after Step 3 passes.

**Command:**

```
cd <repo>/lab
PYTHONPATH=<repo>/lab OM_DRAT_TRIM=<drat-trim> <python> -m om_lab.width_experiment stage-a \
  --out-dir <freeze-dir> \
  --training-records <records>/confirmatory_train_results.jsonl \
  --training-certificates-dir <records>/certificates \
  --training-certificate-manifest <records>/confirmatory_train_certificate_manifest.json \
  --reproduction-sha256 0e193993bddc89a09005c5e04d04710189162a59362745a9206d0ce635e08339 \
  --reproduced-by <name of the independent reproducer> \
  --workers 4 --watchdog-s 600 --max-attempts 3 \
  --drat-trim <drat-trim>
```

`<records>` is the directory holding the independently reproduced
training artifacts (records, retained certificates, certificate
manifest). `--reproduced-by` must name who independently
reproduced the training records. `--workers`, `--watchdog-s` and
`--max-attempts` are the canonical execution settings (4, 600,
3); the command records them in Stage A.

**Expected output:** exit 0, and:

```
Wrote Stage A <freeze-dir>/freeze_stage_a.json sha256=<stage_a_sha256>
Next: run preflight on it, then Lumi runs authorize.
```

Two files are written into `<freeze-dir>`:
`freeze_stage_a.json` and `fitted_model.json`. The Stage A
records the execution commit, the frozen paths, `tree_clean:
True`, the source and function hashes from the table above, the
environment, the checker, the seed-manifest hash, the protocol
and document hashes, the settings, both population summaries
(train 1,960 / test 840, each with the per-cell breakdown), the
training hashes, and the fitted model.

**Guards in the command (verified at `2867c52`):**

- Dirty frozen paths: `build_stage_a` refuses unless the frozen
  paths are clean. Proved by
  `test_build_stage_a_refuses[dirty-tree]` in
  `lab/tests/test_freeze_enforcement.py`.
- Head must contain `05fffc0`: `build_stage_a` refuses unless
  the execution commit contains
  `05fffc0bfc7b5cbe89ad0325e595627c8d26051b` (PR #46, the finished
  preflight). Proved by
  `test_build_stage_a_refuses[pre-05fffc0-head]` and
  `test_build_stage_a_refuses[ancestor-unknown]`, and by
  `test_git_provenance_reports_whether_head_contains_a_required_ancestor`.
  The live check was verified at `2867c52`:
  `git_provenance(required_ancestor=MINIMUM_EXECUTION_COMMIT)`
  reports `required_ancestor_contained: True`.
- The independent reproduction hash must equal the training-record
  hash, the training artifacts must pass the deep check, and the
  settings must be valid; each refusal is covered by a case in
  `test_build_stage_a_refuses`.

**STOP condition:** exit 2 with `REFUSED: …` on stderr, or any
other non-zero exit. **Do not proceed to Step 3.** The refusal
names the cause (dirty tree, head does not contain `05fffc0`,
reproduction hash differs, training verification fails, invalid
settings). Fix the named cause and re-run from Step 1. If the
build succeeds but the Stage A's recorded source hashes differ
from the table above, STOP as well — the build ran from a
different tree than Step 1 checked.

## Step 3 — Item 11: preflight

**Who runs it:** Nova runs it; Lumi runs his own independent
preflight (his run is still owed at `2867c52`).

**Command:**

```
cd <repo>/lab
PYTHONPATH=<repo>/lab <python> -m om_lab.width_experiment preflight \
  --stage-a <freeze-dir>/freeze_stage_a.json \
  --out <preflight-report.json>
```

**Expected output:** exit 0, and:

```
test schedule: 840 instances across 28 cells, 30 per cell
{
  "passed": true,
  "stage_a_sha256": "<stage_a_sha256 from Step 2>",
  "solver_launched": false,
  "authorization_required": false,
  "test_schedule": {
    "n_instances": 840,
    "n_cells": 28,
    "per_cell": 30,
    "cells": [ {"n": 30, "a_hundredths": 380, "count": 30}, ... 28 cells, each count 30 ... ],
    "schedule_sha256": "573d52a6147ebab299f0ff7031d148ff96477c931a25a5c0f109f6c5ac0f4602",
    "first": "OM-C001-R2|30|380|70",
    "last": "OM-C001-R2|60|500|99",
    "indices": [70, 99]
  }
}
```

The full report (written to `<preflight-report.json>`) also
carries `problems: []`, `deep_training_checked: true`, and
`training_schedule` 1,960 instances, 28 cells × 70. The preflight
runs no solver, reads no held-out outcome, and needs no Stage B.

**STOP condition:** exit 1, or `passed` false, or any problem
listed, or `solver_launched` true, or the count is not exactly
840, or the schedule hash differs from
`573d52a6…4602`, or `deep_training_checked` false. **Do not
authorise.** The Stage A is not the frozen one, or the schedule
changed. Go back to Step 1 and re-check the tree and the hashes;
do not edit the Stage A file by hand.

## Step 4 — Where authorise would come (NOT run now)

**Who runs it:** Lumi only, after Step 3 passes — and only after
the Nov 28 approval rule is satisfied for the items it covers
(Dee's cross-review and Lumi's decision on the amendment
dispositions; Dee's cross-review of items 6–9 and 11). This step
is written here so the boundary is explicit; **do not run it as
part of this runbook.**

**Command (for when Lumi decides):**

```
cd <repo>/lab
PYTHONPATH=<repo>/lab <python> -m om_lab.width_experiment authorize \
  --stage-a <freeze-dir>/freeze_stage_a.json \
  --authorized-by Lumi \
  --confirm-test-split-unexposed \
  --out <freeze-dir>/freeze_stage_b.json
```

**What it does:** `freeze.authorize` re-runs the preflight on
this exact Stage A and refuses unless it passes, then writes
Stage B naming the Stage A sha256, with `status: FROZEN`,
`confirmatory_authorized: true`, `authorized_by`, `authorized_at_utc`
and `test_split_unexposed: true`. Expected output on success:
`Wrote Stage B <freeze-dir>/freeze_stage_b.json for Stage A
sha256=<stage_a_sha256>`.

**STOP condition:** exit 2 with `REFUSED: …` (preflight failed,
or `--confirm-test-split-unexposed` was not passed). Authorisation
is refused, and no Stage B is written. The confirmatory run
itself is a further step after authorisation (in-process handoff
via `verify_for_execution`); it is out of scope for this runbook.

## What this runbook does not do

- It does not choose the execution commit (that choice must
  contain `05fffc0` and be clean at Step 1).
- It does not run the training reproduction (items 6–9, already
  done) or the confirmatory split.
- It does not authorise anything. The `freeze` subcommand
  (`python -m om_lab.width_experiment freeze --out …`) writes a
  schema-1 provenance snapshot that never authorises a run; do not
  confuse it with `stage-a`.
