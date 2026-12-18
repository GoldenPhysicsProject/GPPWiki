# SquarefreeDensityZeta

*Module `GppVerify/NumberTheory/SquarefreeDensityZeta.lean` · topic NumberTheory · pinned commit `29eb87b7d2e2f1931d46c6b279c9b4328ed4726e`.*

## What it is

Proves ∏_{p<n}(1−p⁻²)→6/π² by inverting Mathlib's Euler product for ζ(2)=π²/6: the squarefree density as a theorem about Mathlib's riemannZeta, not a truncated numerical product.

## Why it matters

It is the arithmetic core after the physical coupling α cancels.

## Provenance

- Label: `classical-transcribed`
- Note: Classical squarefree density; formalization ties it to Mathlib Euler-product machinery.
- Authors: Daniel Toupin / Golden Physics Project

## Citations

- Toupin, D. (2026, version cited in source), On the Nature of Nature v5.2.1.3, 'The Squarefree Coupling: α/π²', thm:squarefree; arXiv/DOI unknown

## Main results (exact names, quoted statements)

Hypotheses are those named in each quoted statement; a result with a hypothesis binder is conditional on it. Stub entries are labelled and are not proved results.

- `GppSquarefreeDensity.squarefree_density_partial_products_tendsto` (proved): `theorem squarefree_density_partial_products_tendsto : Tendsto (fun n : ℕ => ∏ p ∈ primesBelow n, (1 - (p : ℂ) ^ (-(2 : ℂ)))) atTop (𝓝 (riemannZeta 2)⁻¹)`
- `GppSquarefreeDensity.squarefree_density_partial_products_tendsto_six_div_pi_sq` (proved): `theorem squarefree_density_partial_products_tendsto_six_div_pi_sq : Tendsto (fun n : ℕ => ∏ p ∈ primesBelow n, (1 - (p : ℂ) ^ (-(2 : ℂ)))) atTop (𝓝 (6 / (Real.pi : ℂ) ^ 2))`

Declarations in module at pin: 2 (2 theorem/lemma, 0 stub).

---
*Source pinned: GPPVerify `main` at `29eb87b7d2e2f1931d46c6b279c9b4328ed4726e`. Names and statements from the extraction at the same pin; purpose and provenance audited against the module header fetched via GitHub API.*
