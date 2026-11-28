"""Named bridge-tree fixtures for the TR26-332 Sec. 8 audit.

Two sources:

* ``gemini_*`` — the five fixtures from Gemini's Section 8 audit
  (``TR26_332_SECTION8_AUDIT.md`` §5).  Vertex/edge/charge specs are
  copied verbatim from the excerpt in Lumi's Phase 5 briefing.  Gemini's
  *measured* numbers (``S_reg(F1)=11`` etc.) are Gemini's claims, not
  mine; I do not assert them here.
* ``own_*`` — small additional families along the axes Gemini's
  fixtures exercise: pure stars, paths, a two-dipole chain, a chain of
  two K4s joined by a bridge, and a fully disconnected SAT+UNSAT
  mixture.

Each fixture function returns ``(name, MultiGraph, charges)``.

Claim levels
------------
- The **graph structure** (``n_vertices``, ``edges``, ``charges``) of
  every fixture is **Proved** against the textual spec: it is a fixed
  literal in the source, and the test file asserts the resulting
  ``MultiGraph`` matches the spec field-by-field.
- The **satisfiability** of each fixture (SAT vs UNSAT) is **Proved**
  from the per-component parity criterion on connected components
  (Parity criterion, Phase 4 ruling), *not* from execution.
- The **measured refutation sizes** are **Empirical Observation** and
  are not claimed here.
"""

from __future__ import annotations

from typing import Callable

from .tseitin_multigraph import MultiGraph

__all__ = [
    "gemini_F1_star_K1_5_root_leaf",
    "gemini_F2_dipole_chain_3_shared_v",
    "gemini_F2_scale_dipole_chain_8",
    "gemini_F3_k3_6leaves_mixed_charge",
    "gemini_F4_branching_K4_K3_B3_sing_B2",
    "gemini_F5_disconnected_K1_3_K4sat_K5unsat",
    "own_star_K1_3",
    "own_star_K1_5",
    "own_parallel_pair",
    "own_chain_of_K4s_2",
    "own_long_path_4",
    "own_disconnected_three_stars",
    "ALL_FIXTURES",
]


# ---------------------------------------------------------------------------
# Gemini fixtures (F1 -- F5 + F2-scale)
# ---------------------------------------------------------------------------


def gemini_F1_star_K1_5_root_leaf() -> tuple[str, MultiGraph, tuple[int, ...]]:
    """F1: star K_{1,5}, vertices 0..5, all 5 edges are bridges.
    Charge: c(0)=1, others 0.  Root suggested at leaf {5}."""
    edges = ((0, 1), (0, 2), (0, 3), (0, 4), (0, 5))
    graph = MultiGraph(n_vertices=6, edges=edges)
    charges = (1, 0, 0, 0, 0, 0)
    return "gemini_F1_star_K1_5_root_leaf", graph, charges


def gemini_F2_dipole_chain_3_shared_v() -> tuple[str, MultiGraph, tuple[int, ...]]:
    """F2: dipole chain B_2 - B_2 - B_2.  Vertices 0..5; 3 parallel
    pairs (0,1),(2,3),(4,5); bridges (1,2),(2,4).  Charge c(0)=1."""
    edges = (
        (0, 1), (0, 1),   # parallel pair 0-1
        (2, 3), (2, 3),   # parallel pair 2-3
        (4, 5), (4, 5),   # parallel pair 4-5
        (1, 2),           # bridge 1-2
        (2, 4),           # bridge 2-4
    )
    graph = MultiGraph(n_vertices=6, edges=edges)
    charges = (1, 0, 0, 0, 0, 0)
    return "gemini_F2_dipole_chain_3_shared_v", graph, charges


def gemini_F2_scale_dipole_chain_8() -> tuple[str, MultiGraph, tuple[int, ...]]:
    """F2-scale: 8 dipoles, bridges between consecutive dipoles."""
    edges_list: list[tuple[int, int]] = []
    for i in range(8):
        u, v = 2 * i, 2 * i + 1
        edges_list.append((u, v))
        edges_list.append((u, v))
    for i in range(7):
        edges_list.append((2 * i + 1, 2 * i + 2))
    graph = MultiGraph(n_vertices=16, edges=tuple(edges_list))
    charges = tuple(1 if i == 0 else 0 for i in range(16))
    return "gemini_F2_scale_dipole_chain_8", graph, charges


def gemini_F3_k3_6leaves_mixed_charge() -> tuple[str, MultiGraph, tuple[int, ...]]:
    """F3: K_3 on {0,1,2} plus 6 pendants at 0.  Charges c(1)=1, c(3)=1,
    c(4)=1, others 0."""
    edges_list: list[tuple[int, int]] = [
        (0, 1), (1, 2), (2, 0),
        (0, 3), (0, 4), (0, 5), (0, 6), (0, 7), (0, 8),
    ]
    graph = MultiGraph(n_vertices=9, edges=tuple(edges_list))
    charges = (0, 1, 0, 1, 1, 0, 0, 0, 0)
    return "gemini_F3_k3_6leaves_mixed_charge", graph, charges


def gemini_F4_branching_K4_K3_B3_sing_B2() -> tuple[str, MultiGraph, tuple[int, ...]]:
    """F4: branching tree mixing K4, K3, B3, singleton, B2."""
    edges_list: list[tuple[int, int]] = [
        # K4 on {0,1,2,3}
        (0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3),
        # K3 on {4,5,6}
        (4, 5), (4, 6), (5, 6),
        # B3 on {7,8} (3 parallel edges)
        (7, 8), (7, 8), (7, 8),
        # singleton {9}, no internal edges
        # B2 on {10,11} (2 parallel edges)
        (10, 11), (10, 11),
        # bridges
        (0, 4), (1, 7), (2, 9), (9, 10),
    ]
    graph = MultiGraph(n_vertices=12, edges=tuple(edges_list))
    charges = (0, 0, 0, 0, 0, 1, 0, 0, 1, 0, 0, 1)
    return "gemini_F4_branching_K4_K3_B3_sing_B2", graph, charges


def gemini_F5_disconnected_K1_3_K4sat_K5unsat() -> tuple[str, MultiGraph, tuple[int, ...]]:
    """F5: disconnected mixture (UNSAT star + SAT K4 + UNSAT K5)."""
    edges_list: list[tuple[int, int]] = [
        # K_{1,3} on {0,1,2,3}
        (0, 1), (0, 2), (0, 3),
        # K4 on {4,5,6,7}
        (4, 5), (4, 6), (4, 7), (5, 6), (5, 7), (6, 7),
        # K5 on {8,9,10,11,12}
        (8, 9), (8, 10), (8, 11), (8, 12),
        (9, 10), (9, 11), (9, 12),
        (10, 11), (10, 12), (11, 12),
    ]
    graph = MultiGraph(n_vertices=13, edges=tuple(edges_list))
    charges = [0] * 13
    charges[0] = 1  # K_{1,3}: odd
    charges[8] = 1  # K5: odd
    return "gemini_F5_disconnected_K1_3_K4sat_K5unsat", graph, tuple(charges)


# ---------------------------------------------------------------------------
# Own families
# ---------------------------------------------------------------------------


def own_star_K1_3() -> tuple[str, MultiGraph, tuple[int, ...]]:
    """Small star: vertices 0..3, edges (0,i) for i=1,2,3, c(0)=1."""
    graph = MultiGraph(4, ((0, 1), (0, 2), (0, 3)))
    return "own_star_K1_3", graph, (1, 0, 0, 0)


def own_star_K1_5() -> tuple[str, MultiGraph, tuple[int, ...]]:
    """Star K_{1,5} with centre charged 1 (same graph as F1)."""
    return "own_star_K1_5", MultiGraph(6, ((0, 1), (0, 2), (0, 3), (0, 4), (0, 5))), (1, 0, 0, 0, 0, 0)


def own_parallel_pair() -> tuple[str, MultiGraph, tuple[int, ...]]:
    """Two vertices, two parallel edges, one charged.  No bridges, so
    the bridge tree is one node and the internal CNF is the whole CNF."""
    graph = MultiGraph(2, ((0, 1), (0, 1)))
    return "own_parallel_pair", graph, (1, 0)


def own_chain_of_K4s_2() -> tuple[str, MultiGraph, tuple[int, ...]]:
    """Two K4s joined by one bridge."""
    edges: list[tuple[int, int]] = [
        (0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3),
        (4, 5), (4, 6), (4, 7), (5, 6), (5, 7), (6, 7),
        (0, 4),  # bridge
    ]
    graph = MultiGraph(8, tuple(edges))
    charges = (0, 0, 0, 0, 0, 0, 0, 0)
    # odd charge needed for UNSAT.  Put it on vertex 0.
    charges = (1, 0, 0, 0, 0, 0, 0, 0)
    return "own_chain_of_K4s_2", graph, charges


def own_long_path_4() -> tuple[str, MultiGraph, tuple[int, ...]]:
    """Path on 5 vertices, 4 edges, charge 1 at vertex 0."""
    graph = MultiGraph(5, ((0, 1), (1, 2), (2, 3), (3, 4)))
    return "own_long_path_4", graph, (1, 0, 0, 0, 0)


def own_disconnected_three_stars() -> tuple[str, MultiGraph, tuple[int, ...]]:
    """Three K_{1,2} stars, only one with odd charge (UNSAT)."""
    edges: list[tuple[int, int]] = [
        (0, 1), (0, 2),
        (3, 4), (3, 5),
        (6, 7), (6, 8),
    ]
    graph = MultiGraph(9, tuple(edges))
    charges = (1, 0, 0,   # first star UNSAT
               0, 0, 0,   # second SAT
               0, 0, 0)   # third SAT
    return "own_disconnected_three_stars", graph, charges


ALL_FIXTURES: tuple[Callable[[], tuple[str, MultiGraph, tuple[int, ...]]], ...] = (
    gemini_F1_star_K1_5_root_leaf,
    gemini_F2_dipole_chain_3_shared_v,
    gemini_F2_scale_dipole_chain_8,
    gemini_F3_k3_6leaves_mixed_charge,
    gemini_F4_branching_K4_K3_B3_sing_B2,
    gemini_F5_disconnected_K1_3_K4sat_K5unsat,
    own_star_K1_3,
    own_star_K1_5,
    own_parallel_pair,
    own_chain_of_K4s_2,
    own_long_path_4,
    own_disconnected_three_stars,
)
