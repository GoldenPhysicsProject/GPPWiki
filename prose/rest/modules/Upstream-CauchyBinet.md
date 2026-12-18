# CauchyBinet

*Module `GppVerify/Upstream/CauchyBinet.lean` · topic Upstream · pinned commit `29eb87b7d2e2f1931d46c6b279c9b4328ed4726e`.*

## What it is

Proves the Cauchy–Binet formula det(AB)=Σ_{|S|=n}det(A_{·,S})det(B_{S,·}) over a commutative ring, including the empty-sum case m<n.

## Why it matters

It expands determinants of products into minor pairings, a Gram-matrix workhorse.

## Provenance

- Label: `classical-transcribed`
- Note: Classical determinant identity, formalized here.
- Authors: unknown (audit pending)

## Citations

- Cauchy–Binet formula (primary citation unknown from source)

## Main results (exact names, quoted statements)

Hypotheses are those named in each quoted statement; a result with a hypothesis binder is conditional on it. Stub entries are labelled and are not proved results.

- `Matrix.det_mul_eq_sum_fun` (proved): `theorem det_mul_eq_sum_fun (A : Matrix (Fin n) (Fin m) R) (B : Matrix (Fin m) (Fin n) R) : (A * B).det = ∑ f : Fin n → Fin m, (∏ i, B (f i) i) * (A.submatrix id f).det`
- `Matrix.colSel_injective` (proved): `theorem colSel_injective (S : {S : Finset (Fin m) // S.card = n}) : Function.Injective (colSel S)`
- `Matrix.range_colSel` (proved): `theorem range_colSel (S : {S : Finset (Fin m) // S.card = n}) : Set.range (colSel S) = (S.1 : Set (Fin m))`
- `Matrix.param_injective` (proved): `theorem param_injective : Function.Injective (param (n := n) (m := m))`
- `Matrix.mem_range_param_iff` (proved): `theorem mem_range_param_iff (f : Fin n → Fin m) : f ∈ Set.range (param (n := n) (m := m)) ↔ Function.Injective f`
- `Matrix.det_mul_eq_sum_subsets` (proved): `theorem det_mul_eq_sum_subsets (A : Matrix (Fin n) (Fin m) R) (B : Matrix (Fin m) (Fin n) R) : (A * B).det = ∑ S : {S : Finset (Fin m) // S.card = n}, (A.submatrix id (colSel S)).det * (B.submatrix (colSel S) id).det`

Declarations in module at pin: 8 (6 theorem/lemma, 0 stub).

---
*Source pinned: GPPVerify `main` at `29eb87b7d2e2f1931d46c6b279c9b4328ed4726e`. Names and statements from the extraction at the same pin; purpose and provenance audited against the module header fetched via GitHub API.*
