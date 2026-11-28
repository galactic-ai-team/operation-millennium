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
    """
    n = graph.n_vertices
    adj: list[list[tuple[int, int]]] = [[] for _ in range(n)]
    for eid, (u, v) in enumerate(graph.edges):
        adj[u].append((v, eid))
        adj[v].append((u, eid))

    disc = [-1] * n
    low = [0] * n
    timer = [0]
    bridges: set[int] = set()

    def dfs(u: int, parent_edge: int) -> None:
        disc[u] = low[u] = timer[0]
        timer[0] += 1
        for v, eid in adj[u]:
            if eid == parent_edge:
                continue
            if disc[v] == -1:
                dfs(v, eid)
                low[u] = min(low[u], low[v])
                if low[v] > disc[u]:
                    bridges.add(eid)
            else:
                low[u] = min(low[u], disc[v])

    for u in range(n):
        if disc[u] == -1:
            dfs(u, -1)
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
