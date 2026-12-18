# DarkMatterGammaRatio

*Module `GppVerify/Cosmology/DarkMatterGammaRatio.lean` · topic Cosmology · pinned commit `29eb87b7d2e2f1931d46c6b279c9b4328ed4726e`.*

## What it is

Proves Γ(1/2)²/Γ(3/2)²=4 from the Gamma functional equation, hence the leading dark-matter-to-baryon term 1+4=5 in the source formula. The full abundance formula with corrections is not proved here.

## Why it matters

The factor 5 is reduced to an exact Gamma identity with no free parameter in that term.

## Provenance

- Label: `gpp-formalization-known`
- Note: Gamma ratio is classical; its placement in the abundance formula is Daniel's framework.
- Authors: Daniel Toupin / Golden Physics Project

## Citations

- Toupin, D. (2026, version cited in source), On the Nature of Nature v5.2.1.3, 'The Grassmannian Spinor Bundle: Time Reversal, Chirality, and Dark Matter'; arXiv/DOI unknown

## Main results (exact names, quoted statements)

Hypotheses are those named in each quoted statement; a result with a hypothesis binder is conditional on it. Stub entries are labelled and are not proved results.

- `GppDMGamma.gamma_three_half_eq` (proved): `theorem gamma_three_half_eq : Real.Gamma (3 / 2 : ℝ) = (1 / 2) * Real.Gamma (1 / 2)`
- `GppDMGamma.gamma_ratio_one_half_three_half` (proved): `theorem gamma_ratio_one_half_three_half : Real.Gamma (1 / 2 : ℝ) ^ 2 / Real.Gamma (3 / 2 : ℝ) ^ 2 = 4`
- `GppDMGamma.dm_baryon_leading_term` (proved): `theorem dm_baryon_leading_term : 1 + Real.Gamma (1 / 2 : ℝ) ^ 2 / Real.Gamma (3 / 2 : ℝ) ^ 2 = 5`
- `GppDMGamma.shadow_kernel_normalization_three_half` (proved): `theorem shadow_kernel_normalization_three_half : Real.Gamma (3 / 2 : ℝ) / (Real.pi * Real.Gamma (2 - 3 / 2 : ℝ)) = 1 / (2 * Real.pi)`

Declarations in module at pin: 4 (4 theorem/lemma, 0 stub).

---
*Source pinned: GPPVerify `main` at `29eb87b7d2e2f1931d46c6b279c9b4328ed4726e`. Names and statements from the extraction at the same pin; purpose and provenance audited against the module header fetched via GitHub API.*
