"""Tests for ``tseitin_multigraph``: XOR_k encoding and satisfiability."""

from __future__ import annotations

import itertools
import sys
from pathlib import Path

import pytest

_LAB_DIR = Path(__file__).resolve().parent.parent
if str(_LAB_DIR) not in sys.path:
    sys.path.insert(0, str(_LAB_DIR))

from om_lab.tseitin_multigraph import (
    MultiGraph,
    encode_tseitin_multigraph,
    is_parity_satisfiable_multigraph,
    parity_obstruction_multigraph,
    xor_k_clauses,
)


def _xor_truth_table(variables, clauses):
    """Yield assignments satisfying the clause set (brute force)."""
    for bits in itertools.product([False, True], repeat=len(variables)):
        a = dict(zip(variables, bits))
        if all(
            any((lit > 0) == a[abs(lit)] for lit in clause)
            for clause in clauses
        ):
            yield a


@pytest.mark.parametrize("k", [0, 1, 2, 3, 4])
@pytest.mark.parametrize("rhs", [0, 1])
def test_xor_k_matches_truth_table(k, rhs):
    variables = tuple(range(1, k + 1))
    clauses = xor_k_clauses(variables, rhs)
    expected = set()
    for bits in itertools.product([False, True], repeat=k):
        if sum(bits) % 2 == rhs:
            expected.add(bits)
    got = set()
    for a in _xor_truth_table(variables, clauses):
        got.add(tuple(a[v] for v in variables))
    assert got == expected, (k, rhs, got, expected)


def test_multigraph_rejects_self_loop():
    with pytest.raises(ValueError, match="self-loop"):
        MultiGraph(2, ((0, 0),))


def test_parallel_edge_pair_unsat_with_odd_charge():
    g = MultiGraph(2, ((0, 1), (0, 1)))
    n_vars, clauses, _ = encode_tseitin_multigraph(g, (1, 0))
    assert n_vars == 2
    assert not is_parity_satisfiable_multigraph(g, (1, 0))
    # Independent solver cross-check. The assertion must be OUTSIDE any
    # pytest.raises block: an earlier version wrapped it in
    # ``pytest.raises(AssertionError)``, which swallowed the assertion
    # itself -- the test passed even when the solver said SAT.
    pytest.importorskip("pysat")
    from pysat.solvers import Glucose4
    with Glucose4(bootstrap_with=[list(c) for c in clauses]) as s:
        assert s.solve() is False


def test_parallel_edge_pair_sat_with_even_charge():
    g = MultiGraph(2, ((0, 1), (0, 1)))
    assert is_parity_satisfiable_multigraph(g, (0, 0))
    assert is_parity_satisfiable_multigraph(g, (1, 1))


def test_star_K1_3_parity():
    g = MultiGraph(4, ((0, 1), (0, 2), (0, 3)))
    assert not is_parity_satisfiable_multigraph(g, (1, 0, 0, 0))
    assert is_parity_satisfiable_multigraph(g, (0, 0, 0, 0))


def test_disconnected_parity_obstruction():
    g = MultiGraph(
        6,
        ((0, 1), (2, 3), (2, 4), (2, 5)),
    )
    charges = (1, 0, 0, 0, 0, 0)  # first pair: odd; star: even
    obs = parity_obstruction_multigraph(g, charges)
    assert len(obs) == 1
    assert frozenset({0, 1}) in obs


def test_encode_returns_dense_edge_ids():
    g = MultiGraph(3, ((0, 1), (1, 2)))
    n_vars, clauses, edge_ids = encode_tseitin_multigraph(g, (0, 0, 0))
    assert n_vars == 2
    assert edge_ids == (1, 2)
    assert all(1 <= abs(lit) <= 2 for c in clauses for lit in c)


@pytest.mark.parametrize("rhs", [2, -1, True, 1.0, "1"])
def test_xor_k_rejects_invalid_rhs(rhs):
    # Validation runs before the k = 0 / k = 1 early returns: an
    # invalid rhs must raise even for the trivial cases.
    with pytest.raises(ValueError, match="rhs must be 0 or 1"):
        xor_k_clauses((), rhs)
    with pytest.raises(ValueError, match="rhs must be 0 or 1"):
        xor_k_clauses((1,), rhs)


@pytest.mark.parametrize("variables", [(0,), (-1,), (1.0,), (True,), (1, 1), (2, 2, 3, 3)])
def test_xor_k_rejects_invalid_variables(variables):
    with pytest.raises(ValueError):
        xor_k_clauses(variables, 0)


def test_endpoint_order_is_insignificant():
    # The docstring used to claim edges are stored with u < v; nothing
    # enforces that, and the encoding does not depend on it.
    g_swapped = MultiGraph(2, ((1, 0),))
    g_normal = MultiGraph(2, ((0, 1),))
    assert encode_tseitin_multigraph(g_swapped, (1, 0)) == encode_tseitin_multigraph(
        g_normal, (1, 0)
    )


@pytest.mark.parametrize("bad", [True, 1.0, "1", None])
def test_charges_reject_non_int(bad):
    # Phase 4 (CLAUDE-G24-04) rejects bool / non-int charges; the
    # multigraph encoder must do the same -- True == 1 must not pass.
    g = MultiGraph(2, ((0, 1),))
    with pytest.raises(TypeError):
        encode_tseitin_multigraph(g, (bad, 0))
    with pytest.raises(TypeError):
        is_parity_satisfiable_multigraph(g, (bad, 0))


def test_charges_reject_wrong_length():
    g = MultiGraph(2, ((0, 1),))
    with pytest.raises(ValueError, match="charges length"):
        encode_tseitin_multigraph(g, (0,))
    with pytest.raises(ValueError, match="charges length"):
        parity_obstruction_multigraph(g, (0, 0, 0))


def test_multigraph_rejects_non_int_endpoints():
    with pytest.raises(TypeError):
        MultiGraph(2, ((0.0, 1),))
    with pytest.raises(TypeError):
        MultiGraph(2, ((True, 1),))
    with pytest.raises(TypeError):
        MultiGraph(True, ((0, 1),))
