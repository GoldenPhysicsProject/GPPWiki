# SchwartzAffinePoisson

*Module `GppVerify/Upstream/SchwartzAffinePoisson.lean` · topic Upstream · pinned commit `29eb87b7d2e2f1931d46c6b279c9b4328ed4726e`.*

## What it is

Proves Poisson summation over a shifted lattice for Schwartz functions: Σ_mφ(ρ+Nm)=Σ_kN⁻¹𝐞(ρk/N)𝓕φ(k/N) for integer N>0, in Mathlib naming for upstreaming.

## Why it matters

Shifted-lattice summation is the finite-place/Archimedean exchange in miniature.

## Provenance

- Label: `classical-transcribed`
- Note: Classical Poisson summation, affine-lattice form formalized here.
- Authors: unknown (audit pending)

## Citations

- Poisson summation formula (primary citation unknown from source)

## Main results (exact names, quoted statements)

Hypotheses are those named in each quoted statement; a result with a hypothesis binder is conditional on it. Stub entries are labelled and are not proved results.

- `SchwartzMap.affineComp_apply` (proved): `theorem affineComp_apply (φ : 𝓢(ℝ, ℂ)) (N : ℝ) (hN : N ≠ 0) (ρ x : ℝ) : affineComp φ N hN ρ x = φ (ρ + N * x)`
- `SchwartzMap.fourier_affineComp` (proved): `theorem fourier_affineComp (φ : 𝓢(ℝ, ℂ)) (N : ℝ) (hN : N ≠ 0) (ρ k : ℝ) : 𝓕 (affineComp φ N hN ρ) k = ((|N|⁻¹ : ℝ) : ℂ) * (𝐞 (ρ * k / N) : ℂ) * 𝓕 φ (k / N)`
- `SchwartzMap.summable_int` (proved): `theorem summable_int (φ : 𝓢(ℝ, ℂ)) : Summable (fun n : ℤ => φ n)`
- `SchwartzMap.tsum_affineComp_eq_tsum_fourier` (proved): `theorem tsum_affineComp_eq_tsum_fourier (φ : 𝓢(ℝ, ℂ)) (N : ℕ) (hN : N ≠ 0) (ρ : ℝ) : Summable (fun m : ℤ => φ (ρ + N * m)) ∧ Summable (fun k : ℤ => (((N : ℝ)⁻¹ : ℝ) : ℂ) * (𝐞 (ρ * k / N) : ℂ) * 𝓕 φ ((k : ℝ) / N)) ∧ ∑' m : ℤ, φ (ρ + N * m) = ∑' k : ℤ, (((N : ℝ)⁻¹ : ℝ) : ℂ) * (𝐞 (ρ * k / N) : ℂ) * 𝓕 φ ((k : ℝ) / N)`

Declarations in module at pin: 5 (4 theorem/lemma, 0 stub).

---
*Source pinned: GPPVerify `main` at `29eb87b7d2e2f1931d46c6b279c9b4328ed4726e`. Names and statements from the extraction at the same pin; purpose and provenance audited against the module header fetched via GitHub API.*
