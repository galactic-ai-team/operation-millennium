"""Measure refutation sizes for the Phase 5 bridge-tree fixtures.

For each fixture, run a SAT solver on the whole-graph CNF and on each
2-edge component's *internal* CNF (bridges removed), and report the
refutation sizes.  Flag instances where the whole-graph refutation is
substantially larger than what the sum of component refutations would
suggest -- these are **candidate stress cases** for TR26-332 Sec. 8's
bookkeeping, not counterexamples.

Two caveats stated up front and repeated in the report:

1. **Solver proofs are not regular resolution proofs.**  A DRAT proof
   from Glucose4 (or any CDCL solver) allows RAT extensions; regularity
   is a strictly weaker constraint on the resolution DAG.  The DRAT
   line count is a proxy for refutation size, not an instance of
   Thm 8.2's construction.
2. **The per-component baseline is not 8.2's per-component strategy.**
   8.2 refutes each 2-edge component *conditioned on its boundary
   bridge values*, which the bridge tree determines.  Removing the
   bridges (as this script does to obtain a per-component CNF) is a
   different problem: the internal CNF is SAT iff the charge on that
   component is even, whereas 8.2's per-component refutation is
   forced UNSAT by the boundary condition.  So the whole / sum ratio
   reported below is a *naive* baseline, not the sum of 8.2's
   per-component refutation sizes.
3. **An empty solver proof is reported as ``drat_lines == 0``.**
   When the solver finds UNSAT by unit propagation at decision level
   0 (no decisions, no learned lemmas -- as in every star fixture,
   whose leaves force all edge variables), Glucose4's ``get_proof()``
   returns ``[]``.  ``drat_lines == 0`` therefore means "the solver
   recorded no proof lines", not "a zero-line refutation exists", and
   it is not comparable to a component's positive line count.  The
   ``proof_empty`` field flags exactly this case.  For fixtures whose
   2-edge components are all singletons the naive baseline is vacuous
   in any case (every component degenerate, sum 0, min ``None``), so
   no flag can fire for them.

Claim levels
------------
- Everything the script prints is **Empirical Observation**.
- Statements about *what* the script measures are **Proved** (from
  the source).
"""

from __future__ import annotations

import json
import sys
from typing import Sequence

from .bridge_tree import build_bridge_tree
from .tseitin_bridge_fixtures import ALL_FIXTURES
from .tseitin_multigraph import (
    MultiGraph,
    encode_tseitin_multigraph,
    xor_k_clauses,
)

__all__ = [
    "measure_refutation",
    "measure_fixture",
    "measure_all",
    "main",
]


def measure_refutation(
    n_vars: int, clauses: Sequence[Sequence[int]]
) -> dict:
    """Run PySAT Glucose4 and return refutation statistics.

    The return dict has fields:

    * ``status`` -- ``"SAT"`` / ``"UNSAT"`` / ``None`` (solver failure).
    * ``drat_lines`` -- number of proof items from ``get_proof()`` when
      the instance is UNSAT and proof output is available, else ``None``.
      ``0`` means the solver's proof list was empty (UNSAT found by
      unit propagation at decision level 0; see module caveat 3).
    * ``proof_empty`` -- ``True`` exactly when the instance is UNSAT,
      proof output was available, and the proof list was empty.
    * ``n_decisions`` / ``n_conflicts`` / ``n_propagations`` --
      solver statistics, else ``None``.
    * ``n_vars`` / ``n_clauses`` -- the CNF shape.
    * ``proof_mode_available`` -- whether PySAT constructed with proof.

    **Empirical Observation** for everything the solver reports.
    """
    try:
        from pysat.solvers import Glucose4
    except ImportError as exc:  # pragma: no cover
        return {
            "status": None,
            "drat_lines": None,
            "proof_empty": False,
            "n_decisions": None,
            "n_conflicts": None,
            "n_propagations": None,
            "n_vars": n_vars,
            "n_clauses": len(clauses),
            "proof_mode_available": False,
            "solver_error": f"pysat not importable: {exc}",
        }

    bootstrap = [list(c) for c in clauses]
    solver = None
    proof_ok = False
    try:
        try:
            solver = Glucose4(bootstrap_with=bootstrap, with_proof=True)
            proof_ok = True
        except TypeError:
            solver = Glucose4(bootstrap_with=bootstrap)
        sat = solver.solve()
    except Exception as exc:  # pragma: no cover
        if solver is not None:
            solver.delete()
        return {
            "status": None,
            "drat_lines": None,
            "proof_empty": False,
            "n_decisions": None,
            "n_conflicts": None,
            "n_propagations": None,
            "n_vars": n_vars,
            "n_clauses": len(clauses),
            "proof_mode_available": proof_ok,
            "solver_error": f"{type(exc).__name__}: {exc}",
        }

    try:
        stats = solver.accum_stats()
    except Exception:
        stats = {}

    result = {
        "status": "SAT" if sat else "UNSAT",
        "drat_lines": None,
        "proof_empty": False,
        "n_decisions": stats.get("decisions"),
        "n_conflicts": stats.get("conflicts"),
        "n_propagations": stats.get("propagations"),
        "n_vars": n_vars,
        "n_clauses": len(clauses),
        "proof_mode_available": proof_ok,
    }
    if not sat and proof_ok:
        try:
            proof = solver.get_proof()
            if proof is not None:
                result["drat_lines"] = len(proof)
                # An empty proof list is not a zero-line refutation:
                # the solver found UNSAT by unit propagation before
                # learning anything (module caveat 3).
                result["proof_empty"] = len(proof) == 0
        except Exception:
            pass
    solver.delete()
    return result


def _component_internal_cnf(
    graph: MultiGraph,
    charges: Sequence[int],
    component: frozenset[int],
    bridge_indices: frozenset[int],
) -> tuple[int, tuple[tuple[int, ...], ...]]:
    """Internal-only CNF of one 2-edge component (bridges removed).

    Returns ``(n_internal_edges, clauses)``, with the internal edges
    renumbered 1..n.  This is the *naive* per-component baseline, not
    8.2's per-component refutation (see module docstring).
    """
    internal_edges = [
        ei
        for ei in range(len(graph.edges))
        if ei not in bridge_indices and graph.edges[ei][0] in component
    ]
    incidence: list[list[int]] = [[] for _ in range(graph.n_vertices)]
    for new_i, ei in enumerate(internal_edges):
        u, v = graph.edges[ei]
        incidence[u].append(new_i)
        incidence[v].append(new_i)
    clauses: list[tuple[int, ...]] = []
    for v in sorted(component):
        variables = tuple(e + 1 for e in incidence[v])
        clauses.extend(xor_k_clauses(variables, charges[v]))
    return len(internal_edges), tuple(clauses)


def measure_fixture(
    name: str, graph: MultiGraph, charges: Sequence[int]
) -> dict:
    """Measure one fixture, whole + per 2-edge component."""
    n_vars, clauses, _ = encode_tseitin_multigraph(graph, charges)
    whole = measure_refutation(n_vars, clauses)
    bt = build_bridge_tree(graph)

    per_comp = []
    for ci, component in enumerate(bt.components):
        n_int, comp_clauses = _component_internal_cnf(
            graph, charges, component, bt.bridges
        )
        internal_charge_sum = sum(charges[v] for v in component) % 2
        degenerate = n_int == 0
        refut = (
            None
            if degenerate
            else measure_refutation(n_int, comp_clauses)
        )
        per_comp.append(
            {
                "component_index": ci,
                "vertices": sorted(component),
                "n_internal_edges": n_int,
                "internal_charge_sum": internal_charge_sum,
                "degenerate_empty_cnf": degenerate,
                "refutation": refut,
            }
        )

    # Naive aggregate: sum/min/max of DRAT line counts among non-degenerate
    # UNSAT components.  Whole = the whole-graph DRAT line count.  Flag if
    # whole >> min (candidate stress on 8.2's bookkeeping).
    def _size(refut):
        if not refut:
            return None
        if refut.get("drat_lines") is not None:
            return refut["drat_lines"]
        return refut.get("n_conflicts")

    unsat_comps = [
        c for c in per_comp
        if c["refutation"]
        and c["refutation"]["status"] == "UNSAT"
        and not c["degenerate_empty_cnf"]
    ]
    sizes = [_size(c["refutation"]) for c in unsat_comps]
    sizes = [s for s in sizes if s is not None]
    sum_sizes = sum(sizes) if sizes else 0
    min_size = min(sizes) if sizes else None
    max_size = max(sizes) if sizes else None

    flag = None
    whole_size = _size(whole)
    if whole_size is not None and min_size is not None:
        if whole_size > 3 * max(1, min_size):
            flag = "candidate_stress_whole_gt_min"
    if whole_size is not None and sum_sizes and whole_size > 3 * sum_sizes:
        flag = (flag or "") + "+whole_gt_sum"
        flag = flag.lstrip("+") if flag.startswith("+") else flag

    return {
        "name": name,
        "n_vertices": graph.n_vertices,
        "n_edges": len(graph.edges),
        "n_bridges": bt.n_bridges(),
        "n_components": bt.n_components(),
        "bridge_tree_is_tree": bt.is_connected(),
        "whole": whole,
        "per_component": per_comp,
        "naive_sum_component_unsat_sizes": sum_sizes,
        "naive_min_component_unsat_size": min_size,
        "naive_max_component_unsat_size": max_size,
        "candidate_stress_flag": flag,
        "caveat": (
            "Baseline only: per-component refutations here have their "
            "bridges removed and are not 8.2's boundary-conditioned "
            "per-component refutations.  DRAT is not regular resolution."
        ),
    }


def measure_all() -> list[dict]:
    """Run every fixture in ``ALL_FIXTURES`` through ``measure_fixture``."""
    return [
        measure_fixture(*fixture_fn())
        for fixture_fn in ALL_FIXTURES
    ]


def main(argv: Sequence[str] | None = None) -> int:
    """Entry point: ``python -m om_lab.tseitin_bridge_measure``."""
    argv = sys.argv[1:] if argv is None else argv
    out_path = None
    i = 0
    while i < len(argv):
        if argv[i] == "--out" and i + 1 < len(argv):
            out_path = argv[i + 1]
            i += 2
        else:
            i += 1
    results = measure_all()
    text = json.dumps(results, indent=2)
    if out_path:
        with open(out_path, "w", encoding="utf-8") as fh:
            fh.write(text)
        print(f"wrote {len(results)} measurements to {out_path}")
    else:
        print(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
