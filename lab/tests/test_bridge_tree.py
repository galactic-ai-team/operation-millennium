"""Tests for ``bridge_tree``."""

from __future__ import annotations

import sys
from pathlib import Path

_LAB_DIR = Path(__file__).resolve().parent.parent
if str(_LAB_DIR) not in sys.path:
    sys.path.insert(0, str(_LAB_DIR))

from om_lab.bridge_tree import (
    build_bridge_tree,
    find_bridges,
    two_edge_connected_components,
)
from om_lab.tseitin_multigraph import MultiGraph


def test_single_edge_is_bridge():
    g = MultiGraph(2, ((0, 1),))
    assert find_bridges(g) == {0}


def test_triangle_no_bridges():
    g = MultiGraph(3, ((0, 1), (1, 2), (2, 0)))
    assert find_bridges(g) == frozenset()


def test_star_all_bridges():
    g = MultiGraph(4, ((0, 1), (0, 2), (0, 3)))
    assert find_bridges(g) == {0, 1, 2}


def test_parallel_pair_no_bridges():
    """Two parallel edges form a 2-cycle; neither is a bridge."""
    g = MultiGraph(2, ((0, 1), (0, 1)))
    assert find_bridges(g) == frozenset()


def test_dipole_chain_2_bridges():
    """Gemini F2: 6 vertices, 3 parallel pairs, 2 bridges."""
    g = MultiGraph(
        6,
        (
            (0, 1), (0, 1),
            (2, 3), (2, 3),
            (4, 5), (4, 5),
            (1, 2),
            (2, 4),
        ),
    )
    bridges = find_bridges(g)
    assert bridges == {6, 7}
    comps = two_edge_connected_components(g)
    assert {frozenset(c) for c in comps} == {
        frozenset({0, 1}),
        frozenset({2, 3}),
        frozenset({4, 5}),
    }


def test_triangle_with_pendants_bridge_tree():
    """Gemini F3: 6 pendant bridges + K_3 core."""
    edges = [
        (0, 1), (1, 2), (2, 0),
        (0, 3), (0, 4), (0, 5), (0, 6), (0, 7), (0, 8),
    ]
    g = MultiGraph(9, tuple(edges))
    bridges = find_bridges(g)
    # Every pendant edge (0,3)..(0,8) is a bridge.  K_3 edges are not.
    assert bridges == {3, 4, 5, 6, 7, 8}
    bt = build_bridge_tree(g)
    assert bt.n_components() == 7
    assert bt.n_bridges() == 6
    assert bt.is_connected() is True


def test_bridge_tree_branching_K4_K3_B3_sing_B2():
    """Gemini F4."""
    edges = [
        (0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3),
        (4, 5), (4, 6), (5, 6),
        (7, 8), (7, 8), (7, 8),
        (10, 11), (10, 11),
        (0, 4), (1, 7), (2, 9), (9, 10),
    ]
    g = MultiGraph(12, tuple(edges))
    bridges = find_bridges(g)
    assert bridges == {14, 15, 16, 17}  # the 4 explicit bridges
    bt = build_bridge_tree(g)
    assert bt.n_components() == 5
    assert bt.is_connected() is True


def test_disconnected_forest():
    g = MultiGraph(4, ((0, 1), (2, 3)))
    bt = build_bridge_tree(g)
    assert bt.n_components() == 4
    assert bt.n_bridges() == 2
    assert bt.is_connected() is False


def test_parallel_pair_is_single_component():
    g = MultiGraph(2, ((0, 1), (0, 1)))
    bt = build_bridge_tree(g)
    assert bt.n_components() == 1
    assert bt.n_bridges() == 0


def test_long_path_no_recursion_limit():
    # find_bridges used to be recursive: a path of 1500 vertices
    # raised RecursionError (default limit 1000). The DFS is now
    # iterative.
    n = 1500
    g = MultiGraph(n, tuple((i, i + 1) for i in range(n - 1)))
    assert find_bridges(g) == frozenset(range(n - 1))
    assert build_bridge_tree(g).n_components() == n


def _brute_force_bridges(graph):
    """Edge e is a bridge iff removing it increases #components."""
    from om_lab.tseitin_multigraph import connected_components

    base = len(connected_components(graph))
    out = set()
    for ei in range(len(graph.edges)):
        rest = [e for j, e in enumerate(graph.edges) if j != ei]
        rest_graph = MultiGraph(graph.n_vertices, tuple(rest))
        if len(connected_components(rest_graph)) > base:
            out.add(ei)
    return frozenset(out)


def test_find_bridges_matches_brute_force_random():
    import random

    rng = random.Random(20261128)
    for _ in range(100):
        n = rng.randint(2, 7)
        m = rng.randint(0, 10)
        edges = []
        for _ in range(m):
            u, v = rng.randrange(n), rng.randrange(n)
            while u == v:
                v = rng.randrange(n)
            edges.append((min(u, v), max(u, v)))
        g = MultiGraph(n, tuple(edges))
        assert find_bridges(g) == _brute_force_bridges(g), g
