"""Bridge detection and 2-edge-connected decomposition for multigraphs.

Used by the Phase 5 TR26-332 Sec. 8 adversarial fixtures.  All routines
operate on :class:`om_lab.tseitin_multigraph.MultiGraph` and take the
edge *index* (not endpoint pair) as the edge identity, so parallel
edges are never confused with a single edge.

Claim levels
------------
- The bridge-finding DFS below is Tarjan's low-link algorithm with
  edge-id tracking to distinguish parallel edges from bridges:
  **Proved** (standard; verified by the test file on graphs with
  explicit known bridge sets).
- ``two_edge_connected_components`` returns the connected components
  of the graph after removing all bridges: **Proved** by direct
  construction from ``find_bridges``.
- Everything about size or complexity downstream is
  **Empirical Observation**.
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Iterator

from .tseitin_multigraph import MultiGraph

__all__ = [
    "find_bridges",
    "two_edge_connected_components",
    "BridgeTree",
    "build_bridge_tree",
]


def find_bridges(graph: MultiGraph) -> frozenset[int]:
    """Return indices of edges that are bridges.

    Tarjan's algorithm with parent-edge exclusion: ``eid == parent_edge``
    is skipped (a tree edge is not a back edge to its own parent), but
    a *parallel* edge to the parent has a different id and is treated
    as a back edge — correctly preventing it from being classified as
    a bridge.

    The DFS is iterative (explicit stack of frames), so a graph whose
    DFS path is deeper than Python's recursion limit still works: the
    recursive form raised ``RecursionError`` on a path of 1500
    vertices.
    """
    n = graph.n_vertices
    adj: list[list[tuple[int, int]]] = [[] for _ in range(n)]
    for eid, (u, v) in enumerate(graph.edges):
        adj[u].append((v, eid))
        adj[v].append((u, eid))

    disc = [-1] * n
    low = [0] * n
    timer = 0
    bridges: set[int] = set()

    for start in range(n):
        if disc[start] != -1:
            continue
        disc[start] = low[start] = timer
        timer += 1
        # Frame: (vertex, parent edge id, adjacency iterator). The
        # iterator is stateful: re-entering the frame resumes where
        # the previous scan stopped, so each adjacency entry is
        # processed exactly once.
        stack: list[tuple[int, int, Iterator[tuple[int, int]]]] = [
            (start, -1, iter(adj[start]))
        ]
        while stack:
            u, parent_edge, it = stack[-1]
            descended = False
            for v, eid in it:
                if eid == parent_edge:
                    continue
                if disc[v] == -1:
                    disc[v] = low[v] = timer
                    timer += 1
                    stack.append((v, eid, iter(adj[v])))
                    descended = True
                    break
                low[u] = min(low[u], disc[v])
            if descended:
                continue
            # Frame exhausted: propagate to the parent.
            stack.pop()
            if stack:
                parent_u, _, _ = stack[-1]
                low[parent_u] = min(low[parent_u], low[u])
                if low[u] > disc[parent_u]:
                    bridges.add(parent_edge)
    return frozenset(bridges)


def two_edge_connected_components(
    graph: MultiGraph,
) -> tuple[frozenset[int], ...]:
    """Vertex sets of the 2-edge-connected components.

    Equivalently: connected components of ``graph`` after every bridge
    is removed.  Vertex order is deterministic (sorted by smallest
    vertex in each component).
    """
    bridges = find_bridges(graph)
    adj: list[list[int]] = [[] for _ in range(graph.n_vertices)]
    for eid, (u, v) in enumerate(graph.edges):
        if eid in bridges:
            continue
        adj[u].append(v)
        adj[v].append(u)
    seen = [False] * graph.n_vertices
    comps: list[frozenset[int]] = []
    for start in range(graph.n_vertices):
        if seen[start]:
            continue
        stack = [start]
        seen[start] = True
        comp: list[int] = []
        while stack:
            x = stack.pop()
            comp.append(x)
            for y in adj[x]:
                if not seen[y]:
                    seen[y] = True
                    stack.append(y)
        comps.append(frozenset(comp))
    # Deterministic order: by smallest vertex.
    comps.sort(key=min)
    return tuple(comps)


@dataclass(frozen=True)
class BridgeTree:
    """Structure of the bridge forest of a multigraph.

    Fields
    ------
    components
        Vertex sets of the 2-edge-connected components.
    vertex_to_comp
        Component index for each vertex.
    bridges
        Indices of bridge edges.
    tree_edges
        ``(comp_a, comp_b, edge_idx)`` per bridge; ``comp_a < comp_b``
        by component index ordering of ``components``.
    """

    components: tuple[frozenset[int], ...]
    vertex_to_comp: tuple[int, ...]
    bridges: frozenset[int]
    tree_edges: tuple[tuple[int, int, int], ...]

    def n_components(self) -> int:
        return len(self.components)

    def n_bridges(self) -> int:
        return len(self.bridges)

    def is_connected(self) -> bool:
        return len(self.tree_edges) == len(self.components) - 1


def build_bridge_tree(graph: MultiGraph) -> BridgeTree:
    """Construct the bridge forest.

    Each component index is a 2-edge-connected component of ``graph``;
    each bridge connects two distinct components.  For a connected
    graph the result is a tree; for a disconnected graph, a forest.
    """
    bridges = find_bridges(graph)
    comps = two_edge_connected_components(graph)
    v2c = [0] * graph.n_vertices
    for ci, comp in enumerate(comps):
        for v in comp:
            v2c[v] = ci
    tree_edges: list[tuple[int, int, int]] = []
    for ei in sorted(bridges):
        u, v = graph.edges[ei]
        cu, cv = v2c[u], v2c[v]
        if cu == cv:
            # Should not happen: a bridge cannot lie inside a 2-edge
            # component.  If it does, ``find_bridges`` is wrong.
            raise AssertionError(
                f"bridge {ei} inside component {cu} "
                "(find_bridges is incorrect)"
            )
        a, b = (cu, cv) if cu < cv else (cv, cu)
        tree_edges.append((a, b, ei))
    tree_edges.sort()
    return BridgeTree(
        components=comps,
        vertex_to_comp=tuple(v2c),
        bridges=bridges,
        tree_edges=tuple(tree_edges),
    )
