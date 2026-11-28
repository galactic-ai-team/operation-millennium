"""Tests for the measurement harness.

These exercise the measurement machinery, not the numbers.  Exact
refutation sizes are solver-dependent (**Empirical Observation**); the
tests only assert structural properties that must hold regardless of
solver heuristics:

* The measurement dict has the expected fields.
* For an obviously SAT instance, ``status == "SAT"``.
* For an obviously UNSAT instance, ``status == "UNSAT"``.
* The ``caveat`` field is present (so a downstream consumer cannot
  forget that DRAT is not regular resolution).
"""

from __future__ import annotations

import sys
from pathlib import Path

import pytest

_LAB_DIR = Path(__file__).resolve().parent.parent
if str(_LAB_DIR) not in sys.path:
    sys.path.insert(0, str(_LAB_DIR))

from om_lab.tseitin_bridge_fixtures import (
    gemini_F1_star_K1_5_root_leaf,
    gemini_F5_disconnected_K1_3_K4sat_K5unsat,
    own_parallel_pair,
    own_star_K1_3,
)
from om_lab.tseitin_bridge_measure import (
    measure_fixture,
    measure_refutation,
)


pytest.importorskip("pysat")


def test_measure_refutation_sat_trivial():
    # Empty CNF is trivially SAT.
    result = measure_refutation(0, [])
    assert result["status"] == "SAT"
    assert result["n_vars"] == 0


def test_measure_refutation_unsat_unit_conflict():
    # Two unit clauses (x), (-x): trivially UNSAT.
    result = measure_refutation(1, [(1,), (-1,)])
    assert result["status"] == "UNSAT"
    assert result["n_vars"] == 1
    # DRAT may or may not be available depending on the PySAT build.
    assert "drat_lines" in result


def test_measure_fixture_has_required_fields():
    name, g, charges = own_star_K1_3()
    m = measure_fixture(name, g, charges)
    for key in (
        "name", "n_vertices", "n_edges", "n_bridges", "n_components",
        "bridge_tree_is_tree", "whole", "per_component",
        "naive_sum_component_unsat_sizes",
        "naive_min_component_unsat_size",
        "naive_max_component_unsat_size",
        "candidate_stress_flag",
        "caveat",
    ):
        assert key in m, f"missing key: {key}"
    assert m["caveat"], "measurement must carry its own limitation note"


def test_measure_fixture_star_unsat():
    name, g, charges = own_star_K1_3()
    m = measure_fixture(name, g, charges)
    assert m["whole"]["status"] == "UNSAT"


def test_measure_fixture_parallel_pair_unsat():
    name, g, charges = own_parallel_pair()
    m = measure_fixture(name, g, charges)
    assert m["whole"]["status"] == "UNSAT"
    assert m["n_bridges"] == 0
    assert m["n_components"] == 1
    # The whole CNF is a single 2-edge component; the per-component
    # measurement (with no bridges to remove) equals the whole.
    assert m["per_component"][0]["n_internal_edges"] == 2


def test_measure_fixture_F1_shape():
    name, g, charges = gemini_F1_star_K1_5_root_leaf()
    m = measure_fixture(name, g, charges)
    assert m["n_vertices"] == 6
    assert m["n_edges"] == 5
    assert m["n_bridges"] == 5
    assert m["n_components"] == 6
    # All components are singletons; each internal CNF is empty.
    for comp in m["per_component"]:
        assert comp["degenerate_empty_cnf"] is True


def test_measure_fixture_F5_shape():
    name, g, charges = gemini_F5_disconnected_K1_3_K4sat_K5unsat()
    m = measure_fixture(name, g, charges)
    assert m["n_vertices"] == 13
    assert m["n_edges"] == 19
    assert m["n_bridges"] == 3  # K_{1,3} star edges
    assert m["n_components"] == 6  # K4, K5, star centre, and 3 star-leaves
    assert m["whole"]["status"] == "UNSAT"
