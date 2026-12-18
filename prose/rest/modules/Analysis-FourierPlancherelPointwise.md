# FourierPlancherelPointwise

*Module `GppVerify/Analysis/FourierPlancherelPointwise.lean` · topic Analysis · pinned commit `29eb87b7d2e2f1931d46c6b279c9b4328ed4726e`.*

## What it is

Identifies Mathlib's L² Fourier transform, built by extension from Schwartz functions, with the pointwise Fourier integral for f∈L¹∩L², by duality against Schwartz test functions.

## Why it matters

It lets L² unitarity and pointwise integral formulas be used interchangeably on L¹∩L².

## Provenance

- Label: `gpp-formalization-known`
- Note: Classical identification missing from Mathlib per header; formalized here.
- Authors: unknown (audit pending)

## Citations

- Mathlib, Lp.fourierTransformₗᵢ API (version unknown from source)

## Main results (exact names, quoted statements)

Hypotheses are those named in each quoted statement; a result with a hypothesis binder is conditional on it. Stub entries are labelled and are not proved results.

- `GppPlancherelPointwise.integral_inner_fourier_L1` (proved): `theorem integral_inner_fourier_L1 {f : ℝ → ℂ} (hf : Integrable f) (s : 𝓢(ℝ, ℂ)) : ∫ ξ, inner ℂ (𝓕 f ξ) (s ξ) = ∫ x, inner ℂ (f x) (𝓕⁻ s x)`
- `GppPlancherelPointwise.integral_inner_fourier_L2` (proved): `theorem integral_inner_fourier_L2 (F : Lp ℂ 2 (volume : Measure ℝ)) (s : 𝓢(ℝ, ℂ)) : ∫ ξ, inner ℂ ((𝓕 F : Lp ℂ 2 (volume : Measure ℝ)) ξ) (s ξ) = ∫ x, inner ℂ (F x) (𝓕⁻ s x)`
- `GppPlancherelPointwise.lpFourier_eq_fourierIntegral` (proved): `theorem lpFourier_eq_fourierIntegral {f : ℝ → ℂ} (hf1 : Integrable f) (hf2 : MemLp f 2) : ((𝓕 (hf2.toLp f) : Lp ℂ 2 (volume : Measure ℝ)) : ℝ → ℂ) =ᵐ[volume] 𝓕 f`
- `GppPlancherelPointwise.fourierIntegral_memLp_eLpNorm` (proved): `theorem fourierIntegral_memLp_eLpNorm {f : ℝ → ℂ} (hf1 : Integrable f) (hf2 : MemLp f 2) : MemLp (𝓕 f) 2 ∧ eLpNorm (𝓕 f) 2 volume = eLpNorm f 2 volume`

Declarations in module at pin: 4 (4 theorem/lemma, 0 stub).

---
*Source pinned: GPPVerify `main` at `29eb87b7d2e2f1931d46c6b279c9b4328ed4726e`. Names and statements from the extraction at the same pin; purpose and provenance audited against the module header fetched via GitHub API.*
