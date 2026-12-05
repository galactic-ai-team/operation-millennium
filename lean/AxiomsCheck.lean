/-
  Operation Millennium — axiom audit for the 12 exported PR #7 theorems.

  This file is NOT part of the `Millennium` library: it lives at
  `lean/AxiomsCheck.lean`, outside `lean/Millennium/`, so `lake build`
  (default target `Millennium`, see lakefile.toml) does not compile it
  and these `#print axioms` commands do not run as a side effect of
  building the library. CI runs this file explicitly with
  `lake env lean AxiomsCheck.lean` (see .github/workflows/lean.yml),
  so the axiom audit still runs and its output lands in the build log.

  Keep the 12 commands below in the same order as the theorems are
  exported in `Millennium.Tseitin` (formerly Part G of Tseitin.lean,
  moved here by the GEMINI-R7-06 fix).
-/

import Millennium.Tseitin

#print axioms Millennium.sum_vertexParity_eq_zero
#print axioms Millennium.odd_charge_unsat
#print axioms Millennium.vertexParity_eq_triple
#print axioms Millennium.xor3Parity_bitValue
#print axioms Millennium.xor3Parity_check_iff
#print axioms Millennium.xor3CNF_correct
#print axioms Millennium.xor3CNF_correct_mod2
#print axioms Millennium.evalCNF_append
#print axioms Millennium.eval_tseitinCNF_local
#print axioms Millennium.tseitinCNF_odd_unsat
#print axioms Millennium.xor3CNF_dimacs_true
#print axioms Millennium.xor3CNF_dimacs_false
