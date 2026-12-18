# WightmanAxioms

*Module `GppVerify/QuantumGravity/WightmanAxioms.lean` · topic QuantumGravity · pinned commit `29eb87b7d2e2f1931d46c6b279c9b4328ed4726e`.*

## What it is

Records the proposed derivation of the Wightman axioms from Haar measure on the Grassmannian Gr(2,4), the Penrose correspondence, and Peter–Weyl decomposition. Only dimension and arithmetic geometry checks are proved; W1–W6, Osterwalder–Schrader reconstruction, CPT, and spin–statistics remain labelled open stubs.

## Why it matters

It marks exactly where the quantum-field-theory construction stops in the current tree.

## Provenance

- Label: `stub`
- Note: Framework claim is GPP-native; the axioms themselves are classical. Novelty of the derivation is not established in Lean because the derivation is not formalized.
- Authors: Daniel Toupin / Golden Physics Project (framework); formalization author unknown

## Citations

- Toupin, D. (year unknown), Derivation of the Wightman Axioms from Haar Measure on Gr(2,4) (wightman_paper.tex, cited in module header); arXiv/DOI unknown
- Wightman axioms (primary author/year/title unknown from source)

## Main results (exact names, quoted statements)

Hypotheses are those named in each quoted statement; a result with a hypothesis binder is conditional on it. Stub entries are labelled and are not proved results.

- `GppWightmanAxioms.dim_su4` (proved): `theorem dim_su4 : 4^2 - 1 = (15 : ℕ)`
- `GppWightmanAxioms.dim_u2` (proved): `theorem dim_u2 : 2^2 = (4 : ℕ)`
- `GppWightmanAxioms.dim_stab` (proved): `theorem dim_stab : 2^2 + 2^2 - 1 = (7 : ℕ)`
- `GppWightmanAxioms.dim_gr24_real` (proved): `theorem dim_gr24_real : 4^2 - 1 - (2^2 + 2^2 - 1) = (8 : ℕ)`
- `GppWightmanAxioms.dim_gr24_complex` (proved): `theorem dim_gr24_complex : (4^2 - 1 - (2^2 + 2^2 - 1)) / 2 = (4 : ℕ)`
- `GppWightmanAxioms.plucker_target_dim` (proved): `theorem plucker_target_dim : Nat.choose 4 2 - 1 = (5 : ℕ)`
- `GppWightmanAxioms.dim_sun` (proved): `theorem dim_sun (n : ℕ) (hn : 1 ≤ n) : n^2 - 1 + 1 = n^2`
- `GppWightmanAxioms.dim_su_four` (proved): `theorem dim_su_four : 4^2 - 1 = (15 : ℕ)`
- `GppWightmanAxioms.open_wightman_w1` (stub): `theorem open_wightman_w1 : True`
- `GppWightmanAxioms.open_wightman_w2` (stub): `theorem open_wightman_w2 : True`
- `GppWightmanAxioms.open_wightman_w3` (stub): `theorem open_wightman_w3 : True`
- `GppWightmanAxioms.open_wightman_w4` (stub): `theorem open_wightman_w4 : True`
- `GppWightmanAxioms.open_wightman_w5` (stub): `theorem open_wightman_w5 : True`
- `GppWightmanAxioms.open_wightman_w6` (stub): `theorem open_wightman_w6 : True`

Declarations in module at pin: 18 (18 theorem/lemma, 9 stub).

---
*Source pinned: GPPVerify `main` at `29eb87b7d2e2f1931d46c6b279c9b4328ed4726e`. Names and statements from the extraction at the same pin; purpose and provenance audited against the module header fetched via GitHub API.*
