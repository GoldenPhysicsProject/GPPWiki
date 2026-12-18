# WeylTraceless

*Module `GppVerify/GeneralRelativity/WeylTraceless.lean` · topic GeneralRelativity · pinned commit `29eb87b7d2e2f1931d46c6b279c9b4328ed4726e`.*

## What it is

Proves the Weyl tensor defined by the standard trace-removal formula is traceless for any 4-index array, in dimension d≥3, with a Minkowski specialization. Pointwise linear algebra only.

## Why it matters

It retires a former stub with the exact algebraic statement.

## Provenance

- Label: `classical-transcribed`
- Note: Classical definition and trace identity; no curvature symmetries needed.
- Authors: Daniel Toupin / Golden Physics Project, with Claude Code assistance

## Citations

- Weyl tensor (primary citation unknown from source)

## Main results (exact names, quoted statements)

Hypotheses are those named in each quoted statement; a result with a hypothesis binder is conditional on it. Stub entries are labelled and are not proved results.

- `GppWeylTensor.contract_self` (proved): `theorem contract_self (hg : gᵀ = g) (hinv : gi * g = 1) : ∑ α, ∑ β, gi α β * g α β = (Fintype.card ι : ℝ)`
- `GppWeylTensor.kron_left` (proved): `theorem kron_left (hgi : giᵀ = gi) (hinv : gi * g = 1) (β ν : ι) : ∑ α, gi α β * g α ν = if β = ν then 1 else 0`
- `GppWeylTensor.kron_right` (proved): `theorem kron_right (hg : gᵀ = g) (hinv : gi * g = 1) (α μ : ι) : ∑ β, gi α β * g μ β = if α = μ then 1 else 0`
- `GppWeylTensor.S3` (proved): `theorem S3 (hgi : giᵀ = gi) (hinv : gi * g = 1) (X : ι → ℝ) (ν : ι) : ∑ α, ∑ β, gi α β * g α ν * X β = X ν`
- `GppWeylTensor.S4` (proved): `theorem S4 (hg : gᵀ = g) (hinv : gi * g = 1) (X : ι → ℝ) (μ : ι) : ∑ α, ∑ β, gi α β * g μ β * X α = X μ`
- `GppWeylTensor.weyl_traceless` (proved): `theorem weyl_traceless (g gi : Matrix ι ι ℝ) (hg : gᵀ = g) (hgi : giᵀ = gi) (hinv : gi * g = 1) (hd : 3 ≤ Fintype.card ι) (R : ι → ι → ι → ι → ℝ) (μ ν : ι) : ∑ α, ∑ β, gi α β * weyl g gi R α μ β ν = 0`
- `GppWeylTensor.minkowski_transpose` (proved): `theorem minkowski_transpose : minkowskiᵀ = minkowski`
- `GppWeylTensor.minkowski_mul_self` (proved): `theorem minkowski_mul_self : minkowski * minkowski = 1`
- `GppWeylTensor.weyl_traceless_minkowski` (proved): `theorem weyl_traceless_minkowski (R : Fin 4 → Fin 4 → Fin 4 → Fin 4 → ℝ) (μ ν : Fin 4) : ∑ α, ∑ β, minkowski α β * weyl minkowski minkowski R α μ β ν = 0`

Declarations in module at pin: 13 (9 theorem/lemma, 0 stub).

---
*Source pinned: GPPVerify `main` at `29eb87b7d2e2f1931d46c6b279c9b4328ed4726e`. Names and statements from the extraction at the same pin; purpose and provenance audited against the module header fetched via GitHub API.*
