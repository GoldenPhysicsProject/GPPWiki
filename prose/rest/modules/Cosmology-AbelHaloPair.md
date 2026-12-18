# AbelHaloPair

*Module `GppVerify/Cosmology/AbelHaloPair.lean` · topic Cosmology · pinned commit `29eb87b7d2e2f1931d46c6b279c9b4328ed4726e`.*

## What it is

Proves the forward Abel projection of the pseudo-isothermal density ρ₀r_c²/(r²+r_c²) is πρ₀r_c²/√(b²+r_c²), and that Abel inversion of that surface density returns exactly ρ₀/(1+(r/r_c)²). Comparison with rotation curves is outside the theorems.

## Why it matters

The projection–inversion roundtrip is exact, so the profile is internally consistent as mathematics.

## Provenance

- Label: `gpp-formalization-known`
- Note: Abel projection/inversion are classical; the profile's physical role is Daniel's chapter claim.
- Authors: Daniel Toupin / Golden Physics Project

## Citations

- Toupin, D. (2026, version cited in source), On the Nature of Nature v5.2.1.3, 'Dark Matter: Geometric Origin from Shadow Symmetry', thm:surface-density-haar, thm:abel-inversion; arXiv/DOI unknown

## Main results (exact names, quoted statements)

Hypotheses are those named in each quoted statement; a result with a hypothesis binder is conditional on it. Stub entries are labelled and are not proved results.

- `GppHalo.pseudo_isothermal_eq` (proved): `theorem pseudo_isothermal_eq {rc : ℝ} (hrc : 0 < rc) (r : ℝ) : rc^2 / (r^2 + rc^2) = 1 / (1 + (r/rc)^2)`
- `GppHalo.hasDerivAt_sq_sub` (proved): `theorem hasDerivAt_sq_sub (c t : ℝ) : HasDerivAt (fun x : ℝ => x^2 - c) (2*t) t`
- `GppHalo.hasDerivAt_sq_add` (proved): `theorem hasDerivAt_sq_add (c t : ℝ) : HasDerivAt (fun x : ℝ => x^2 + c) (2*t) t`
- `GppHalo.abel_forward` (proved): `theorem abel_forward {rc b : ℝ} (hrc : 0 < rc) (hb : 0 ≤ b) : ∫ r in Ioi b, 2 * (rc^2 / (r^2 + rc^2)) * (r / Real.sqrt (r^2 - b^2)) = Real.pi * rc^2 / Real.sqrt (b^2 + rc^2)`
- `GppHalo.abel_inverse_eval` (proved): `theorem abel_inverse_eval {rc r : ℝ} (hrc : 0 < rc) (hr : 0 ≤ r) : ∫ b in Ioi r, b / (Real.sqrt (b^2 - r^2) * Real.sqrt (b^2 + rc^2)^3) = 1 / (r^2 + rc^2)`
- `GppHalo.dm_profile_boxed` (proved): `theorem dm_profile_boxed {rc r ρ₀ : ℝ} (hrc : 0 < rc) (hr : 0 ≤ r) : ρ₀ * rc^2 * ∫ b in Ioi r, b / (Real.sqrt (b^2 - r^2) * Real.sqrt (b^2 + rc^2)^3) = ρ₀ / (1 + (r/rc)^2)`

Declarations in module at pin: 6 (6 theorem/lemma, 0 stub).

---
*Source pinned: GPPVerify `main` at `29eb87b7d2e2f1931d46c6b279c9b4328ed4726e`. Names and statements from the extraction at the same pin; purpose and provenance audited against the module header fetched via GitHub API.*
