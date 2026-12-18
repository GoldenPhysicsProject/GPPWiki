# UnifiedDipole

*Module `GppVerify/Cosmology/UnifiedDipole.lean` · topic Cosmology · pinned commit `29eb87b7d2e2f1931d46c6b279c9b4328ed4726e`.*

## What it is

Computes the shadow dipole eigenvalue real part −2/(1+λ²), its sign, bounds and value at λ=1, and tilt arithmetic ε=(1−n_s)/2. Observational identification with the number-count dipole is not proved by these identities.

## Why it matters

Exact eigenvalue sign and size are the checkable core beneath the dipole claim.

## Provenance

- Label: `gpp-native-novel`
- Note: Framework is Daniel's; proved content is complex-division and real arithmetic.
- Authors: Daniel Toupin / Golden Physics Project

## Citations

- Toupin, D. (year unknown), The Unified Dipole: Haar Self-Duality and the Number-Count Dipole Anomaly (unified_dipole_v115.tex); arXiv/DOI unknown

## Main results (exact names, quoted statements)

Hypotheses are those named in each quoted statement; a result with a hypothesis binder is conditional on it. Stub entries are labelled and are not proved results.

- `GppUnifiedDipole.dipole_shadow_eigenvalue_complex` (proved): `theorem dipole_shadow_eigenvalue_complex (lam : ℝ) (hlam : lam ≠ 0) : (((1 : ℂ) - Complex.I * lam) / (Complex.I * lam * (1 + Complex.I * lam))).re = -2 / (1 + lam^2)`
- `GppUnifiedDipole.dipole_eigenvalue_negative` (proved): `theorem dipole_eigenvalue_negative (lam : ℝ) : -2 / (1 + lam^2) < 0`
- `GppUnifiedDipole.dipole_eigenvalue_at_unit` (proved): `theorem dipole_eigenvalue_at_unit : (-2 : ℝ) / (1 + 1^2) = -1`
- `GppUnifiedDipole.dipole_eigenvalue_bounded` (proved): `theorem dipole_eigenvalue_bounded (lam : ℝ) : 2 / (1 + lam^2) ≤ 2`
- `GppUnifiedDipole.dipole_eigenvalue_decreasing` (proved): `theorem dipole_eigenvalue_decreasing (lam μ : ℝ) (h : 0 ≤ lam) (hlt : lam < μ) : -2 / (1 + μ^2) > -2 / (1 + lam^2)`
- `GppUnifiedDipole.harrison_zeldovich_exponent` (proved): `theorem harrison_zeldovich_exponent : (1 : ℝ) - 1 = 0`
- `GppUnifiedDipole.slow_roll_from_tilt` (proved): `theorem slow_roll_from_tilt : (1 - (0.965 : ℝ)) / 2 = 0.0175`
- `GppUnifiedDipole.bost_connes_inflation_parameter` (proved): `theorem bost_connes_inflation_parameter : (1 : ℝ) + 0.0175 = 1.0175`
- `GppUnifiedDipole.shadow_deficit_positive` (proved): `theorem shadow_deficit_positive (x : ℝ) : Real.exp (-x) > 0`
- `GppUnifiedDipole.shadow_enhancement_exceeds_one` (proved): `theorem shadow_enhancement_exceeds_one (x : ℝ) (hx : x > -1) : 1 + Real.exp (-x) * (2 * Real.pi) / (x + 1) > 1`
- `GppUnifiedDipole.shadow_catwise_enhancement` (proved): `theorem shadow_catwise_enhancement : 1 + Real.exp (-1) * (2 * Real.pi) / (1 + 1) = 1 + Real.exp (-1) * Real.pi`

Declarations in module at pin: 11 (11 theorem/lemma, 0 stub).

---
*Source pinned: GPPVerify `main` at `29eb87b7d2e2f1931d46c6b279c9b4328ed4726e`. Names and statements from the extraction at the same pin; purpose and provenance audited against the module header fetched via GitHub API.*
