"""Tests for the named bridge fixtures (Gemini F1-F5 + own families).

The graph specs are checked field-by-field against the textual source.
Satisfiability is checked against the per-component parity criterion
(``Proved`` — the criterion itself is proved; applying it to a fixed
literal spec is mechanical).  Nothing here asserts a *measured*
refutation size.
"""

from __future__ import annotations

import sys
from pathlib import Path

import pytest

_LAB_DIR = Path(__file__).resolve().parent.parent
if str(_LAB_DIR) not in sys.path:
    sys.path.insert(0, str(_LAB_DIR))

from om_lab.bridge_tree import build_bridge_tree
from om_lab.tseitin_bridge_fixtures import (
    ALL_FIXTURES,
    gemini_F1_star_K1_5_root_leaf,
    gemini_F2_dipole_chain_3_shared_v,
    gemini_F2_scale_dipole_chain_8,
    gemini_F3_k3_6leaves_mixed_charge,
    gemini_F4_branching_K4_K3_B3_sing_B2,
    gemini_F5_disconnected_K1_3_K4sat_K5unsat,
)
from om_lab.tseitin_multigraph import (
    is_parity_satisfiable_multigraph,
    parity_obstruction_multigraph,
)


def test_all_fixtures_have_unique_names():
    names = [fn()[0] for fn in ALL_FIXTURES]
    assert len(set(names)) == len(names)


def test_gemini_F1_shape():
    name, g, charges = gemini_F1_star_K1_5_root_leaf()
    assert g.n_vertices == 6
    assert len(g.edges) == 5
    assert sum(charges) % 2 == 1
    bt = build_bridge_tree(g)
    assert bt.n_components() == 6
    assert bt.n_bridges() == 5
    assert not is_parity_satisfiable_multigraph(g, charges)


def test_gemini_F2_shape():
    name, g, charges = gemini_F2_dipole_chain_3_shared_v()
    assert g.n_vertices == 6
    assert len(g.edges) == 8
    bt = build_bridge_tree(g)
    assert bt.n_components() == 3
    assert bt.n_bridges() == 2
    assert not is_parity_satisfiable_multigraph(g, charges)


def test_gemini_F2_scale_shape():
    name, g, charges = gemini_F2_scale_dipole_chain_8()
    assert g.n_vertices == 16
    assert len(g.edges) == 23  # 16 dipole edges + 7 bridges
    bt = build_bridge_tree(g)
    assert bt.n_components() == 8
    assert bt.n_bridges() == 7
    assert not is_parity_satisfiable_multigraph(g, charges)


def test_gemini_F3_shape():
    name, g, charges = gemini_F3_k3_6leaves_mixed_charge()
    assert g.n_vertices == 9
    assert len(g.edges) == 9
    assert sum(charges) == 3
    bt = build_bridge_tree(g)
    assert bt.n_components() == 7  # K_3 + 6 singletons
    assert bt.n_bridges() == 6
    assert not is_parity_satisfiable_multigraph(g, charges)


def test_gemini_F4_shape():
    name, g, charges = gemini_F4_branching_K4_K3_B3_sing_B2()
    assert g.n_vertices == 12
    assert len(g.edges) == 18
    bt = build_bridge_tree(g)
    assert bt.n_components() == 5
    assert bt.n_bridges() == 4
    assert bt.is_connected() is True
    assert sum(charges) == 3
    assert not is_parity_satisfiable_multigraph(g, charges)


def test_gemini_F5_shape_and_disconnection():
    name, g, charges = gemini_F5_disconnected_K1_3_K4sat_K5unsat()
    assert g.n_vertices == 13
    assert len(g.edges) == 19
    bt = build_bridge_tree(g)
    # Only the K_{1,3} star edges are bridges (K4 and K5 have cycles,
    # so no bridges within them).
    assert bt.n_bridges() == 3  # only the K_{1,3} star edges
    assert bt.n_components() == 6  # star centre + 3 leaves, K4, K5
    assert bt.is_connected() is False
    # Overall UNSAT (two odd components); K4 is SAT.
    assert not is_parity_satisfiable_multigraph(g, charges)


def test_gemini_F5_per_component_labels():
    # The fixture's name claims K4 SAT and K5 UNSAT alongside the UNSAT
    # star; no earlier test checked the per-component labels, only the
    # whole-graph verdict. A connected component is UNSAT iff its total
    # charge is odd.
    name, g, charges = gemini_F5_disconnected_K1_3_K4sat_K5unsat()
    obs = parity_obstruction_multigraph(g, charges)
    by_vertices = {frozenset(c) for c in obs}
    assert by_vertices == {frozenset({0, 1, 2, 3}), frozenset({8, 9, 10, 11, 12})}
    # The K4 component {4,5,6,7} has even charge: SAT.
    assert frozenset({4, 5, 6, 7}) not in by_vertices
    # Same labels at the 2-edge-component level: the star splits into
    # its centre (odd) and three leaves (even); K4 and K5 stay whole.
    bt = build_bridge_tree(g)
    odd_2ec = {
        comp for comp in bt.components
        if sum(charges[v] for v in comp) % 2 == 1
    }
    assert odd_2ec == {frozenset({0}), frozenset({8, 9, 10, 11, 12})}


def test_gemini_F4_per_component_labels():
    # F4 is connected, so the parity obstruction is the whole graph;
    # the per-piece labels live at the 2-edge-component level. K3
    # {4,5,6}, B3 {7,8} and B2 {10,11} are odd; K4 and the singleton
    # {9} are even.
    name, g, charges = gemini_F4_branching_K4_K3_B3_sing_B2()
    bt = build_bridge_tree(g)
    odd_2ec = {
        comp for comp in bt.components
        if sum(charges[v] for v in comp) % 2 == 1
    }
    assert odd_2ec == {
        frozenset({4, 5, 6}),
        frozenset({7, 8}),
        frozenset({10, 11}),
    }


def test_own_parallel_pair_shape():
    from om_lab.tseitin_bridge_fixtures import own_parallel_pair
    name, g, charges = own_parallel_pair()
    assert g.n_vertices == 2
    assert len(g.edges) == 2
    bt = build_bridge_tree(g)
    assert bt.n_components() == 1
    assert bt.n_bridges() == 0
    assert not is_parity_satisfiable_multigraph(g, charges)


def test_own_long_path_shape():
    from om_lab.tseitin_bridge_fixtures import own_long_path_4
    name, g, charges = own_long_path_4()
    assert g.n_vertices == 5
    assert len(g.edges) == 4
    bt = build_bridge_tree(g)
    assert bt.n_components() == 5
    assert bt.n_bridges() == 4
    assert not is_parity_satisfiable_multigraph(g, charges)


def test_own_disconnected_three_stars():
    from om_lab.tseitin_bridge_fixtures import own_disconnected_three_stars
    name, g, charges = own_disconnected_three_stars()
    assert g.n_vertices == 9
    assert len(g.edges) == 6
    bt = build_bridge_tree(g)
    assert bt.n_components() == 9
    assert bt.n_bridges() == 6
    assert bt.is_connected() is False
    assert not is_parity_satisfiable_multigraph(g, charges)


def test_own_chain_of_K4s_2_shape():
    from om_lab.tseitin_bridge_fixtures import own_chain_of_K4s_2
    name, g, charges = own_chain_of_K4s_2()
    assert g.n_vertices == 8
    assert len(g.edges) == 13  # 6 + 6 + 1 bridge
    bt = build_bridge_tree(g)
    assert bt.n_components() == 2
    assert bt.n_bridges() == 1
    assert bt.is_connected() is True
    assert not is_parity_satisfiable_multigraph(g, charges)


def test_own_star_K1_5_shape():
    from om_lab.tseitin_bridge_fixtures import own_star_K1_5
    name, g, charges = own_star_K1_5()
    assert g.n_vertices == 6
    assert len(g.edges) == 5
    bt = build_bridge_tree(g)
    assert bt.n_components() == 6
    assert bt.n_bridges() == 5
    assert not is_parity_satisfiable_multigraph(g, charges)
