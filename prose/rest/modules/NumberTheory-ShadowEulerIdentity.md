# ShadowEulerIdentity

*Module `GppVerify/NumberTheory/ShadowEulerIdentity.lean` · topic NumberTheory · pinned commit `29eb87b7d2e2f1931d46c6b279c9b4328ed4726e`.*

## What it is

Formalizes the algebraic heart of the Shadow Euler identity (perfect-square lemma, rational shadow coupling) and proves product/evaluation consequences given the ShadowProductFormula hypothesis h. Log-concavity, moment inversion, and Li-criterion items remain open stubs.

## Why it matters

It shows exactly which evaluations follow from the product formula and which items are still open.

## Provenance

- Label: `gpp-native-novel`
- Note: Identity family is Daniel's; consequences are conditional on h, which is never asserted in the module.
- Authors: Daniel Toupin / Golden Physics Project

## Citations

- Toupin, D. (2026), The Shadow Euler Identity: A Family of Evaluations of the Completed Zeta Function at Glueball Celestial Weights via Products over the Riemann Zeros (shadow_euler_identity_expanded1.tex); arXiv/DOI unknown

## Main results (exact names, quoted statements)

Hypotheses are those named in each quoted statement; a result with a hypothesis binder is conditional on it. Stub entries are labelled and are not proved results.

- `GppShadowEuler.glueball_product_numerator` (proved): `lemma glueball_product_numerator (k N : ℤ) : 4 * k * N * (k + N - k * N) = (k + N)^2 - (k + N - 2*k*N)^2`
- `GppShadowEuler.lem_perfect_square` (proved): `theorem lem_perfect_square (k N : ℤ) : (k + N - 2 * k * N)^2 = (k + N)^2 - 4 * k * N * (k + N - k * N)`
- `GppShadowEuler.coupling_numerator_sq` (proved): `lemma coupling_numerator_sq (k N : ℤ) : (k + N - 2 * k * N)^2 = (k + N)^2 * 1 - 4 * k * N * (k + N) + 4 * k^2 * N^2`
- `GppShadowEuler.denominator_pos` (proved): `lemma denominator_pos (k N : ℤ) (hk : 1 ≤ k) (hN : 2 ≤ N) : 0 < 2 * (k + N)`
- `GppShadowEuler.coupling_numerator_nonzero` (proved): `lemma coupling_numerator_nonzero (k N : ℤ) (hk : 1 ≤ k) (hN : 2 ≤ N) : k + N - 2 * k * N ≠ 0`
- `GppShadowEuler.coupling_numerator_neg` (proved): `theorem coupling_numerator_neg (k N : ℤ) (hk : 1 ≤ k) (hN : 2 ≤ N) : k + N - 2 * k * N < 0`
- `GppShadowEuler.coupling_numerator_arith_progression` (proved): `theorem coupling_numerator_arith_progression (k N : ℤ) : (2 * k * (N + 1) - k - (N + 1)) - (2 * k * N - k - N) = 2 * k - 1`
- `GppShadowEuler.shadow_coupling_sq_rational` (proved): `lemma shadow_coupling_sq_rational (k N : ℤ) : ∃ q : ℚ, (q : ℝ) = ((k + N - 2 * k * N : ℤ).natAbs : ℝ) ^ 2 / (2 * ((k + N : ℤ).natAbs : ℝ)) ^ 2`
- `GppShadowEuler.shadow_coupling_su3` (proved): `lemma shadow_coupling_su3 : shadowCoupling 1 3 = 1/4`
- `GppShadowEuler.shadow_coupling_k1_N2` (proved): `lemma shadow_coupling_k1_N2 : shadowCoupling 1 2 = 1/6`
- `GppShadowEuler.shadow_coupling_k3_N3` (proved): `lemma shadow_coupling_k3_N3 : shadowCoupling 3 3 = 1`
- `GppShadowEuler.rho_one_sub_rho` (proved): `lemma rho_one_sub_rho (b g : ℝ) : (⟨b, g⟩ : ℂ) * (1 - ⟨b, g⟩) = ⟨b * (1 - b) + g ^ 2, g * (1 - 2 * b)⟩`
- `GppShadowEuler.rho_one_sub_rho_eq_iff_critical` (proved): `theorem rho_one_sub_rho_eq_iff_critical (b g : ℝ) : (⟨b, g⟩ : ℂ) * (1 - ⟨b, g⟩) = (⟨1 / 4 + g ^ 2, 0⟩ : ℂ) ↔ b = 1 / 2`
- `GppShadowEuler.shadow_offset_critical_line` (proved): `lemma shadow_offset_critical_line (t : ℝ) : ((1 / 2 + (t : ℂ) * Complex.I) - 1 / 2) ^ 2 = -((t : ℂ) ^ 2)`

Declarations in module at pin: 48 (45 theorem/lemma, 4 stub).

---
*Source pinned: GPPVerify `main` at `29eb87b7d2e2f1931d46c6b279c9b4328ed4726e`. Names and statements from the extraction at the same pin; purpose and provenance audited against the module header fetched via GitHub API.*
