# Positive-Semidefinite Graph Positivity, Exact Rank Phase Transitions, the $O(m)$ Cycle-Packing Law, and the Octonionic Clifford Disproof for $K_{3,3}$

Author: **Lluis Eriksson** (Independent Researcher, Östersund, Sweden)

## Verification Artifacts

1. **Standalone Lean 4.36.0 Formalization (`lean/PsdGraphPositivityCore.lean`):**
   19 theorems (zero external dependencies, no Mathlib, compiled with `-DwarningAsError=true`, zero `sorryAx`, zero `Classical.choice`, zero `Quot.sound`, zero `Lean.ofReduceBool`, zero `Lean.trustCompiler`).
2. **AST-Pure Zero-Float Python Verification Suite (`scripts/verify_psd_graph_positivity.py`, `tests/test_psd_graph_positivity.py`):**
   Pure standard-library exact integer/rational arithmetic (`ZERO_FLOAT_AST_CLEAN`, 5/5 `pytest`), including direct $192 \times 192$ sparse integer matrix verification of $\operatorname{hom}(K_{3,3}, A_{192}) = -9{,}437{,}184 < 0$.
   `master_sha256: 63950f5e2b77802af8cad2eff531a1d5d891621719ad0b8c121a854cb59ff22c`

## Licenses
- Manuscript (`paper/`): CC-BY-4.0
- Lean 4 and Python verification code (`lean/`, `scripts/`, `tests/`): MIT
