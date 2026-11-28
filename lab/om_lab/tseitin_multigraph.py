"""Tseitin formulas on multigraphs with general degree.

``matched_instances`` (Phase 4) is degree-3-simple: it rejects parallel
edges and self-loops.  Phase 5 needs Tseitin formulas on general
multigraphs (bridges, parallel edges, arbitrary degree) to attack
TR26-332 Sec. 8's bridge-tree construction.  This module is deliberately
separate; it does not modify or override the Phase 4 code.

Claim levels
------------
- ``xor_k_clauses`` is a strict CNF encoding of ``x_1 xor ... xor x_k =
  rhs``: **Proved** by truth-table enumeration (see the module's own
  test file).
- The per-component parity criterion on connected components is the
  standard GF(2) incidence criterion: **Proved** (summing the vertex
  equations over a component cancels every edge variable twice, so an
  odd total charge gives ``0 = 1``; conversely, an even total charge
  is satisfiable by assigning a spanning tree to meet all but one
  vertex equation, the last then following from even parity).
- Everything downstream (solver effort, DRAT sizes) is
  **Empirical Observation**.
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Sequence

__all__ = [
    "MultiGraph",
    "xor_k_clauses",
    "encode_tseitin_multigraph",
    "connected_components",
    "is_parity_satisfiable_multigraph",
    "parity_obstruction_multigraph",
]


@dataclass(frozen=True)
class MultiGraph:
    """A loopless multigraph on ``1..n_vertices`` vertices.

    Edges are stored as ``(u, v)`` pairs; endpoint order is
    insignificant and is preserved as given (nothing in this module
    depends on ``u < v``).  **Position in the tuple is the edge
    identifier** (edge ``i`` is variable ``i+1`` in DIMACS).  Two
    equal ``(u, v)`` pairs at different positions are distinct
    parallel edges.  Self-loops are rejected at construction (they
    are not needed by any Phase 5 fixture and are undefined in
    TR26-332's formalisation).
    """

    n_vertices: int
    edges: tuple[tuple[int, int], ...]

    def __post_init__(self) -> None:
        if type(self.n_vertices) is not int:
            raise TypeError(
                f"n_vertices must be int, got {type(self.n_vertices).__name__}"
            )
        if self.n_vertices < 1:
            raise ValueError("n_vertices must be positive")
        for i, (u, v) in enumerate(self.edges):
            if type(u) is not int or type(v) is not int:
                raise TypeError(f"edge {i}: endpoints must be int")
            if u == v:
                raise ValueError(f"self-loop at edge {i}: ({u},{v})")
            if not (0 <= u < self.n_vertices and 0 <= v < self.n_vertices):
                raise ValueError(f"edge {i}: endpoint out of range for n={self.n_vertices}")


def _check_charges(graph: MultiGraph, charges: Sequence[int]) -> tuple[int, ...]:
    """Strict charge validation, mirroring Phase 4 (CLAUDE-G24-04).

    Charges must be ``int`` (not ``bool``), values 0 or 1, one per
    vertex.  A ``bool`` or ``float`` charge is a caller type error,
    not a value that happens to equal 0 or 1.
    """
    if len(charges) != graph.n_vertices:
        raise ValueError("charges length must equal n_vertices")
    for c in charges:
        if type(c) is bool:
            raise TypeError(f"charges must be int, got bool {c!r}")
        if type(c) is not int:
            raise TypeError(
                f"charges must be int, got {type(c).__name__} {c!r}"
            )
        if c not in (0, 1):
            raise ValueError(f"charges must be 0 or 1, got {c}")
    return tuple(charges)


def xor_k_clauses(variables: Sequence[int], rhs: int) -> tuple[tuple[int, ...], ...]:
    """Strict CNF of ``variables[0] xor ... xor variables[-1] = rhs``.

    Forbids every assignment of the wrong parity (2^(k-1) clauses, each
    of length k).  Trivial cases:

    * k = 0: empty XOR; ``0 = 0`` trivially true (no clauses),
      ``0 = 1`` is the empty clause (unsatisfiable).
    * k = 1: unit clause ``(x)`` or ``(-x)``.

    ``variables`` must be positive DIMACS integers, distinct; ``rhs``
    must be ``int`` 0 or 1.  Validation runs before the trivial cases,
    so an invalid ``rhs`` or variable is rejected even for k = 0 or
    k = 1 (an earlier version returned silently for those).
    """
    if type(rhs) is bool or type(rhs) is not int or rhs not in (0, 1):
        raise ValueError("xor_k_clauses: rhs must be 0 or 1")
    variables = tuple(variables)
    if any(type(v) is bool or type(v) is not int or v <= 0 for v in variables):
        raise ValueError("xor_k_clauses: variables must be positive DIMACS ids")
    if len(set(variables)) != len(variables):
        raise ValueError("xor_k_clauses: variables must be distinct")
    k = len(variables)
    if k == 0:
        return ((),) if rhs == 1 else ()
    if k == 1:
        return ((variables[0],),) if rhs == 1 else ((-variables[0],),)
    clauses: list[tuple[int, ...]] = []
    for bits in range(1 << k):
        if bin(bits).count("1") % 2 == rhs:
            continue
        clauses.append(
            tuple(
                -variables[i] if (bits >> i) & 1 else variables[i]
                for i in range(k)
            )
        )
    return tuple(clauses)


def encode_tseitin_multigraph(
    graph: MultiGraph,
    charges: Sequence[int],
) -> tuple[int, tuple[tuple[int, ...], ...], tuple[int, ...]]:
    """Return ``(n_vars, clauses, edge_ids)`` for the Tseitin CNF.

    ``n_vars`` equals ``len(graph.edges)``; ``edge_ids`` is ``(1, ...,
    len(edges))``.  Each vertex ``v`` contributes ``xor_k_clauses`` on
    the variables of its incident edges with RHS ``charges[v]``.
    Charges are validated strictly (see ``_check_charges``).
    """
    n = graph.n_vertices
    charges = _check_charges(graph, charges)

    incidence: list[list[int]] = [[] for _ in range(n)]
    for i, (u, v) in enumerate(graph.edges):
        incidence[u].append(i)
        incidence[v].append(i)

    clauses: list[tuple[int, ...]] = []
    for v, inc in enumerate(incidence):
        variables = tuple(e + 1 for e in inc)  # 1-indexed DIMACS
        clauses.extend(xor_k_clauses(variables, charges[v]))
    return len(graph.edges), tuple(clauses), tuple(range(1, len(graph.edges) + 1))


def connected_components(graph: MultiGraph) -> tuple[frozenset[int], ...]:
    """Connected components (vertex sets), standard DFS."""
    adj: list[list[int]] = [[] for _ in range(graph.n_vertices)]
    for u, v in graph.edges:
        adj[u].append(v)
        adj[v].append(u)
    seen = [False] * graph.n_vertices
    out: list[frozenset[int]] = []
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
        out.append(frozenset(comp))
    return tuple(out)


def parity_obstruction_multigraph(
    graph: MultiGraph, charges: Sequence[int]
) -> tuple[frozenset[int], ...]:
    """Connected components whose charge sum is odd.

    Non-empty iff the Tseitin CNF is unsatisfiable.  **Proved** (per
    component, sum of vertex equations over GF(2) cancels every edge
    variable; see the module docstring for the converse).
    """
    charges = _check_charges(graph, charges)
    return tuple(
        comp
        for comp in connected_components(graph)
        if sum(charges[v] for v in comp) % 2 == 1
    )


def is_parity_satisfiable_multigraph(
    graph: MultiGraph, charges: Sequence[int]
) -> bool:
    """True iff every connected component has even charge (i.e. SAT)."""
    return not parity_obstruction_multigraph(graph, charges)
