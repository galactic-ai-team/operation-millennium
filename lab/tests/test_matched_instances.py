# lab/tests/test_matched_instances.py
"""Tests for the matched Tseitin structural counterexample suite."""

from __future__ import annotations

from collections import Counter

import pytest

from om_lab import matched_instances as mi
from om_lab.matched_instances import (
    all_zero_assignment,
    apply_vertex_permutation,
    clause_widths,
    connected_cubic_registry,
    disconnected_two_k4,
    duplicate_edge_graph,
    encode_tseitin,
    generate_matched_tseitin_pair,
    is_parity_satisfiable,
    k4,
    min_fill_width_estimate,
    min_fill_width_with_ordering,
    non_cubic_graph,
    parity_obstruction,
    permute_matched_pair,
    replace_metadata,
    reverse_permutation,
    rotation_permutation,
    self_loop_graph,
    solver_effort,
    TseitinInstance,
    validate_all_zero_witness,
    validate_encoding,
    validate_graph,
    validate_incidence_multiplicities,
    validate_metadata,
    xor3_clauses,
)


def _occurrence_counts(instance):
    positive = Counter()
    negative = Counter()
    for clause in instance.clauses:
        for lit in clause:
            if lit > 0:
                positive[abs(lit)] += 1
            else:
                negative[abs(lit)] += 1
    return positive, negative


def test_registry_graphs_are_connected_simple_cubic():
    registry = connected_cubic_registry()
    assert registry
    for name, graph in registry.items():
        validate_graph(graph, require_connected=True, require_cubic=True)
        assert graph.n_vertices > 0, name
        assert len(graph.edges) == 3 * graph.n_vertices // 2, name


def test_matched_pair_has_same_unsigned_graph_and_edge_ids():
    for name, graph in connected_cubic_registry().items():
        pair = generate_matched_tseitin_pair(graph)
        assert (
            pair.even.graph.unsigned_signature()
            == pair.odd.graph.unsigned_signature()
        ), name
        assert pair.even.edge_ids == pair.odd.edge_ids, name
        assert pair.even.n_vars == pair.odd.n_vars, name
        assert pair.even.graph.unsigned_signature() == graph.unsigned_signature()


def test_positive_and_negative_occurrence_counts_are_balanced():
    for name, graph in connected_cubic_registry().items():
        pair = generate_matched_tseitin_pair(graph)
        for instance in (pair.even, pair.odd):
            positive, negative = _occurrence_counts(instance)
            assert set(positive) == set(range(1, instance.n_vars + 1)), name
            assert set(negative) == set(range(1, instance.n_vars + 1)), name
            for var in range(1, instance.n_vars + 1):
                assert positive[var] == 4, (name, var, "positive")
                assert negative[var] == 4, (name, var, "negative")


def test_all_clauses_have_width_three():
    for name, graph in connected_cubic_registry().items():
        pair = generate_matched_tseitin_pair(graph)
        for instance in (pair.even, pair.odd):
            assert set(clause_widths(instance)) == {3}, name


def test_all_zero_witness_is_independently_validated():
    for name, graph in connected_cubic_registry().items():
        pair = generate_matched_tseitin_pair(graph)
        assert pair.even.metadata["charge_sum_mod2"] == 0, name
        assert validate_all_zero_witness(pair.even), name
        assert not validate_all_zero_witness(pair.odd), name


def test_odd_charge_parity_obstruction():
    for name, graph in connected_cubic_registry().items():
        pair = generate_matched_tseitin_pair(graph)
        assert not is_parity_satisfiable(pair.odd), name
        assert parity_obstruction(pair.odd), name


def test_matched_permutations_preserve_pair_structure():
    for name, graph in connected_cubic_registry().items():
        pair = generate_matched_tseitin_pair(graph)
        perms = (
            rotation_permutation(graph.n_vertices, 1),
            reverse_permutation(graph.n_vertices),
        )
        for perm in perms:
            permuted = permute_matched_pair(pair, perm)
            assert (
                permuted.even.graph.unsigned_signature()
                == permuted.odd.graph.unsigned_signature()
            ), name
            assert permuted.even.edge_ids == permuted.odd.edge_ids, name
            assert validate_all_zero_witness(permuted.even), name
            assert not is_parity_satisfiable(permuted.odd), name

            expected_graph = apply_vertex_permutation(graph, perm)
            assert (
                permuted.graph.unsigned_signature()
                == expected_graph.unsigned_signature()
            ), name


def test_width_estimates_are_recorded_not_asserted_invariant():
    """Min-fill is a heuristic; this test records estimates under permutations.

    It deliberately does not assert invariance.  Instability of heuristic width
    estimates is an Empirical Observation, not a theorem.
    """
    for name, graph in connected_cubic_registry().items():
        pair = generate_matched_tseitin_pair(graph)
        estimates = []
        for perm in (
            rotation_permutation(graph.n_vertices, 1),
            reverse_permutation(graph.n_vertices),
        ):
            permuted = permute_matched_pair(pair, perm)
            width = min_fill_width_estimate(permuted.even)
            assert isinstance(width, int), name
            assert width >= 2, name
            estimates.append(width)
        assert len(estimates) == 2, name


def test_pysat_confirms_even_sat_and_odd_unsat_small_registry():
    pytest.importorskip("pysat")
    for name, graph in connected_cubic_registry().items():
        pair = generate_matched_tseitin_pair(graph)
        even = solver_effort(pair.even)
        odd = solver_effort(pair.odd)
        assert even["satisfiable"] is True, name
        assert odd["satisfiable"] is False, name


# ---------------------------------------------------------------------------
# Negative cases
# ---------------------------------------------------------------------------

def test_disconnected_even_total_charge_can_be_component_odd_and_unsat():
    graph = disconnected_two_k4()
    validate_graph(graph, require_connected=False, require_cubic=True)

    with pytest.raises(ValueError, match="not connected"):
        validate_graph(graph, require_connected=True, require_cubic=True)

    # Each K4 component has odd charge.  Total charge is even, but the formula
    # is still UNSAT because parity must hold separately in every component.
    charges = (1, 0, 0, 0, 1, 0, 0, 0)
    instance = encode_tseitin(graph, charges)

    assert sum(charges) % 2 == 0
    assert not is_parity_satisfiable(instance)
    obstruction = parity_obstruction(instance)
    assert len(obstruction) == 2


def test_pysat_disconnected_component_parity_counterexample():
    pytest.importorskip("pysat")
    graph = disconnected_two_k4()
    charges = (1, 0, 0, 0, 1, 0, 0, 0)
    instance = encode_tseitin(graph, charges)
    result = solver_effort(instance)
    assert result["satisfiable"] is False


def test_duplicate_edge_rejected():
    graph = duplicate_edge_graph()
    with pytest.raises(ValueError, match="duplicate edge"):
        validate_graph(graph, require_connected=False, require_cubic=False)
    with pytest.raises(ValueError, match="duplicate edge"):
        validate_incidence_multiplicities(graph, require_cubic=False)


def test_self_loop_rejected():
    graph = self_loop_graph()
    with pytest.raises(ValueError, match="self-loop"):
        validate_graph(graph, require_connected=False, require_cubic=False)


def test_non_cubic_graph_rejected():
    graph = non_cubic_graph()
    with pytest.raises(ValueError, match="degree"):
        validate_graph(graph, require_connected=False, require_cubic=True)


def test_repeated_edge_identifiers_rejected():
    graph = k4()
    with pytest.raises(ValueError, match="repeated edge identifiers"):
        encode_tseitin(
            graph,
            (0, 0, 0, 0),
            edge_ids=(1, 1, 2, 3, 4, 5),
        )


def test_malformed_xor_encodings_rejected():
    with pytest.raises(ValueError, match="distinct"):
        xor3_clauses(1, 1, 2, 0)
    with pytest.raises(ValueError, match="rhs"):
        xor3_clauses(1, 2, 3, 2)
    with pytest.raises(ValueError, match="positive"):
        xor3_clauses(0, 2, 3, 0)


def test_incorrect_charge_metadata_rejected():
    instance = encode_tseitin(k4(), (0, 0, 0, 0))
    bad = replace_metadata(instance, charge_sum_mod2=1)
    with pytest.raises(ValueError, match="charge_sum_mod2"):
        validate_metadata(bad)


def test_incidence_multiplicities_are_exactly_two_per_edge():
    graph = k4()
    incidence = validate_incidence_multiplicities(graph, require_cubic=True)
    assert all(len(vertices) == 3 for vertices in incidence)
    flat = [idx for vertices in incidence for idx in vertices]
    expected = list(range(len(graph.edges))) * 2
    assert sorted(flat) == sorted(expected)


# ---------------------------------------------------------------------------
# CLAUDE-R8-05/06/07/14/18/09 regression tests (repairs)
# ---------------------------------------------------------------------------


class TestRepairR8_05_06:
    """validate_encoding rejects instances whose clauses do not match their
    declared (graph, charges, edge_ids)."""

    def test_valid_instances_pass(self):
        for name, graph in connected_cubic_registry().items():
            instance = encode_tseitin(graph, [0] * graph.n_vertices)
            assert validate_encoding(instance) is True
            assert validate_metadata(instance) is True

    def test_missing_clause_rejected(self):
        # CLAUDE-R8-05 / M10: missing clause, n_clauses refreshed.
        instance = encode_tseitin(k4(), (0, 0, 0, 0))
        bad = TseitinInstance(
            graph=instance.graph,
            charges=instance.charges,
            edge_ids=instance.edge_ids,
            n_vars=instance.n_vars,
            clauses=instance.clauses[1:],
            metadata={**instance.metadata, "n_clauses": len(instance.clauses) - 1},
        )
        with pytest.raises(ValueError, match="clauses do not match"):
            validate_encoding(bad)
        with pytest.raises(ValueError):
            validate_metadata(bad)

    def test_wrong_charges_rejected(self):
        # CLAUDE-R8-05 / M17: metadata says odd, clauses encode even.
        instance = encode_tseitin(k4(), (0, 0, 0, 0))
        bad = TseitinInstance(
            graph=instance.graph,
            charges=(1, 0, 0, 0),
            edge_ids=instance.edge_ids,
            n_vars=instance.n_vars,
            clauses=instance.clauses,
            metadata=instance.metadata,
        )
        with pytest.raises(ValueError):
            validate_encoding(bad)

    def test_swapped_edge_ids_rejected(self):
        # CLAUDE-R8-06 / M01: edge_ids swapped, clauses unmodified.
        instance = encode_tseitin(k4(), (0, 0, 0, 0))
        swapped = (
            instance.edge_ids[1],
            instance.edge_ids[0],
        ) + instance.edge_ids[2:]
        bad = TseitinInstance(
            graph=instance.graph,
            charges=instance.charges,
            edge_ids=swapped,
            n_vars=instance.n_vars,
            clauses=instance.clauses,
            metadata=instance.metadata,
        )
        with pytest.raises(ValueError, match="clauses do not match"):
            validate_encoding(bad)

    def test_duplicate_ids_hand_built_rejected(self):
        # CLAUDE-R8-06 / M08: duplicate ids in a hand-built instance.
        instance = encode_tseitin(k4(), (0, 0, 0, 0))
        dupe = list(instance.edge_ids)
        dupe[-1] = dupe[0]
        bad = TseitinInstance(
            graph=instance.graph,
            charges=instance.charges,
            edge_ids=tuple(dupe),
            n_vars=instance.n_vars,
            clauses=instance.clauses,
            metadata=instance.metadata,
        )
        with pytest.raises(ValueError):
            validate_encoding(bad)

    def test_metadata_override_rejected(self):
        # CLAUDE-R8-09 / M18: caller cannot override computed keys.
        with pytest.raises(ValueError, match="computed"):
            encode_tseitin(k4(), (0, 0, 0, 0), metadata={"charge_sum_mod2": 1})
        with pytest.raises(ValueError, match="computed"):
            encode_tseitin(k4(), (0, 0, 0, 0), metadata={"n_vars": 99})

    def test_wrong_structural_metadata_rejected(self):
        # CLAUDE-R8-09 / M16: wrong n_vertices / n_edges / family.
        instance = encode_tseitin(k4(), (0, 0, 0, 0))
        for key, val in (
            ("n_vertices", 99),
            ("n_edges", 99),
            ("family", "SomethingElse"),
        ):
            bad = replace_metadata(instance, **{key: val})
            with pytest.raises(ValueError, match=f"{key}"):
                validate_metadata(bad)


class TestRepairR8_07:
    """encode_tseitin rejects non-int, bool, and unbounded edge ids."""

    def test_float_ids_rejected(self):
        # CLAUDE-R8-07 / M04.
        with pytest.raises((TypeError, ValueError)):
            encode_tseitin(
                k4(), (0, 0, 0, 0),
                edge_ids=(1.0, 2.0, 3.0, 4.0, 5.0, 6.0),
            )

    def test_bool_ids_rejected(self):
        # CLAUDE-R8-07 / M05.
        with pytest.raises((TypeError, ValueError)):
            encode_tseitin(
                k4(), (0, 0, 0, 0),
                edge_ids=(True, 2, 3, 4, 5, 6),
            )

    def test_unbounded_ids_rejected(self):
        # CLAUDE-R8-07: unbounded ids are a DoS vector.
        with pytest.raises(ValueError, match="MAX_DECLARED_VARS"):
            encode_tseitin(
                k4(), (0, 0, 0, 0),
                edge_ids=(1, 2, 3, 4, 5, 10**7),
            )

    def test_sparse_ids_still_allowed(self):
        # Sparse positive ids (3i+7) remain legitimate.
        encode_tseitin(
            k4(), (0, 0, 0, 0),
            edge_ids=(7, 10, 13, 16, 19, 22),
        )


class TestRepairR8_14:
    """generate_matched_tseitin_pair asserts A3 clause-level signatures."""

    def test_broken_xor3_encoder_is_caught(self, monkeypatch):
        orig = mi.xor3_clauses

        def broken(a: int, b: int, c: int, rhs: int):
            clauses = orig(a, b, c, rhs)
            if rhs == 1:
                # Mutation: replace third literal of clause 1 with the
                # negation of its second literal (Claude's probe).
                a2, b2, _c2 = clauses[1]
                clauses = (clauses[0], (a2, b2, -b2), clauses[2], clauses[3])
            return clauses

        monkeypatch.setattr(mi, "xor3_clauses", broken)
        with pytest.raises(AssertionError, match="(occurrence|primal)"):
            mi.generate_matched_tseitin_pair(k4())

    def test_broken_encoder_also_caught_through_permutation(self, monkeypatch):
        orig = mi.xor3_clauses

        def broken(a: int, b: int, c: int, rhs: int):
            clauses = orig(a, b, c, rhs)
            if rhs == 1:
                a2, b2, _c2 = clauses[1]
                clauses = (clauses[0], (a2, b2, -b2), clauses[2], clauses[3])
            return clauses

        # Build a good pair first (unmutated), then patch and permute.
        pair = generate_matched_tseitin_pair(k4())
        monkeypatch.setattr(mi, "xor3_clauses", broken)
        with pytest.raises(AssertionError):
            permute_matched_pair(pair, rotation_permutation(4, 1))


class TestRepairR8_18:
    """min_fill_width_estimate delegates to the canonical implementation."""

    def test_width_matches_canonical(self):
        from om_lab.width_features import primal_min_fill_width
        for name, graph in connected_cubic_registry().items():
            instance = encode_tseitin(graph, [0] * graph.n_vertices)
            expected = primal_min_fill_width(
                instance.n_vars, instance.clauses
            ).width
            assert min_fill_width_estimate(instance) == expected, name

    def test_ordering_exposed(self):
        from om_lab.width_features import primal_min_fill_width
        instance = encode_tseitin(k4(), (0, 0, 0, 0))
        expected = primal_min_fill_width(instance.n_vars, instance.clauses)
        got = min_fill_width_with_ordering(instance)
        assert got.width == expected.width
        assert got.ordering == expected.ordering


# ---------------------------------------------------------------------------
# CLAUDE-R8-08 / R8-10 / R8-19 / R8-22 / R8-23 regression tests
# ---------------------------------------------------------------------------


def test_r8_08_components_rejects_out_of_range_endpoints():
    """R8-08: components() refuses out-of-range endpoints instead of
    silently dropping them (previously flipped is_parity_satisfiable on
    a hand-built graph)."""
    from om_lab.matched_instances import (
        SimpleGraph,
        components,
        is_parity_satisfiable,
        parity_obstruction,
        component_charge_parities,
    )

    # Valid 4-cycle
    good = SimpleGraph(4, ((0, 1), (1, 2), (2, 3), (3, 0)))
    assert len(components(good)) == 1
    # Same graph with one endpoint re-pointed to vertex 99
    bad = SimpleGraph(4, ((0, 1), (1, 2), (2, 99), (3, 0)))
    with pytest.raises(ValueError, match="out of range"):
        components(bad)
    # Every label function that goes through components() must now refuse.
    # is_parity_satisfiable / parity_obstruction take a TseitinInstance
    # (Lumi repair of Dee's draft, which passed (graph, charges)).
    from dataclasses import replace
    from om_lab.matched_instances import encode_tseitin, k4

    inst_bad = replace(encode_tseitin(k4(), (0, 0, 0, 0)), graph=bad)
    for fn in (is_parity_satisfiable, parity_obstruction):
        with pytest.raises(ValueError, match="out of range"):
            fn(inst_bad)
    with pytest.raises(ValueError, match="out of range"):
        component_charge_parities(bad, (0, 0, 0, 0))


def test_r8_10_encode_tseitin_validate_false_skips_incidence_check():
    """R8-10: validate=False truly skips validate_incidence_multiplicities,
    so a self-loop (which validate=True rejects with a specific message)
    falls through to the downstream per-vertex check instead."""
    from om_lab.matched_instances import SimpleGraph, encode_tseitin

    # 3-vertex graph with a self-loop at vertex 0
    bad = SimpleGraph(3, ((0, 0), (0, 1), (1, 2), (2, 0)))
    # validate=True -> the specific "self-loop is not allowed" error
    with pytest.raises(ValueError, match="self-loop"):
        encode_tseitin(bad, (0, 0, 0))
    # validate=False -> skips the self-loop check; the "requires degree 3"
    # downstream check fires (vertex 0 gets 4 incidence entries)
    with pytest.raises(ValueError) as exc_info:
        encode_tseitin(bad, (0, 0, 0), validate=False)
    msg = str(exc_info.value)
    assert "self-loop" not in msg, msg
    assert "degree" in msg.lower() or "requires degree 3" in msg, msg


def test_r8_19_module_docstring_states_both_directions():
    """R8-19: the module docstring must state both directions of the
    connected parity criterion, not only the if-direction."""
    import om_lab.matched_instances as mi
    doc = mi.__doc__ or ""
    assert "both directions" in doc.lower() or "both" in doc.lower(), (
        "module docstring should state both directions, not only the "
        "summation argument"
    )
    assert "spanning" in doc.lower(), (
        "module docstring should name the spanning-tree construction "
        "(the converse direction)"
    )


def test_r8_22_structural_counterexamples_names_all_negative_cases():
    """R8-22: STRUCTURAL_COUNTEREXAMPLES.md negative-cases list names
    the extended cases the tests now cover."""
    from pathlib import Path
    # Repo-root-relative path: docs/phase4/STRUCTURAL_COUNTEREXAMPLES.md
    md = Path(__file__).resolve().parents[2] / "docs" / "phase4" / "STRUCTURAL_COUNTEREXAMPLES.md"
    if not md.exists():
        pytest.skip(f"{md} not found; cannot check documentation update")
    text = md.read_text(encoding="utf-8")
    for required in (
        "invalid edge endpoints",
        "missing or extra clauses",
        "swapped or duplicated edge identifiers",
        "non-int or over-cap edge identifiers",
    ):
        assert required in text, (
            f"STRUCTURAL_COUNTEREXAMPLES.md must mention {required!r} "
            "in the negative-cases section"
        )


def test_r8_23_solver_effort_certifies_by_default():
    """R8-23: solver_effort now defaults to certify=True and reports
    certification_status; 'verified' is no longer the raw uncertified
    solver flag."""
    pytest.importorskip("pysat")
    import inspect
    from om_lab.matched_instances import k4, encode_tseitin, solver_effort

    sig = inspect.signature(solver_effort)
    assert sig.parameters["certify"].default is True, (
        "R8-23: solver_effort must default to certify=True"
    )
    # Small SAT instance: K_4 all-zero charge
    inst = encode_tseitin(k4(), (0, 0, 0, 0))
    result = solver_effort(inst)
    assert result["satisfiable"] is True
    assert result["verified"] is True
    assert result["certify_requested"] is True
    assert result["certification_status"] == "SAT_MODEL_VERIFIED"


def test_r8_23_solver_effort_certify_false_is_not_requested():
    """R8-23: certify=False reports NOT_REQUESTED, so a caller reading
    'verified: False' on UNSAT knows it means 'not certified', not
    'wrong'."""
    pytest.importorskip("pysat")
    from om_lab.matched_instances import k4, encode_tseitin, solver_effort

    inst = encode_tseitin(k4(), (1, 0, 0, 0))  # UNSAT (odd charge)
    result = solver_effort(inst, certify=False)
    assert result["satisfiable"] is False
    assert result["certify_requested"] is False
    assert result["certification_status"] == "NOT_REQUESTED"


def test_r8_23_solver_effort_unsat_proof_verified_by_default():
    """R8-23: UNSAT with the default certify=True reports
    UNSAT_PROOF_VERIFIED (the DRAT proof is generated and checked by
    the internal checker); 'verified' is the certified flag, not the
    raw solver flag."""
    pytest.importorskip("pysat")
    from om_lab.matched_instances import k4, encode_tseitin, solver_effort

    inst = encode_tseitin(k4(), (1, 0, 0, 0))  # UNSAT (odd charge)
    result = solver_effort(inst)
    assert result["satisfiable"] is False
    assert result["verified"] is True
    assert result["certify_requested"] is True
    assert result["certification_status"] == "UNSAT_PROOF_VERIFIED"
    assert result["certificate"] is not None
    assert result["certificate"]["result"] == "VALID"
