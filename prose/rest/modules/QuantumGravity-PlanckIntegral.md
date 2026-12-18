# PlanckIntegral

*Module `GppVerify/QuantumGravity/PlanckIntegral.lean` · topic QuantumGravity · pinned commit `29eb87b7d2e2f1931d46c6b279c9b4328ed4726e`.*

## What it is

Evaluates the Planck integral ∫₀^∞ x³/(eˣ−1) dx = π⁴/15 by geometric expansion, justified interchange, Gamma integrals, and ζ(4)=π⁴/90.

## Why it matters

It supplies the exact quartic constant used in blackbody and Gibbs-weight arguments.

## Provenance

- Label: `classical-transcribed`
- Note: Classical Stefan–Boltzmann constant, formalized in full; no novelty claimed for the value.
- Authors: Daniel Toupin / Golden Physics Project (formalization)

## Citations

- Toupin, D. (year unknown), blackbody_law_qg_v1.tex (cited in module header); arXiv/DOI unknown
- Planck/Stefan–Boltzmann law (primary citation unknown from source)

## Main results (exact names, quoted statements)

Hypotheses are those named in each quoted statement; a result with a hypothesis binder is conditional on it. Stub entries are labelled and are not proved results.

- `GppPlanck.integral_pow_three_mul_exp` (proved): `theorem integral_pow_three_mul_exp (n : ℕ) : ∫ x in Ioi (0:ℝ), x ^ 3 * Real.exp (-((n:ℝ) + 1) * x) = 6 / ((n:ℝ) + 1) ^ 4`
- `GppPlanck.integrable_term` (proved): `theorem integrable_term (n : ℕ) : IntegrableOn (fun x : ℝ => x ^ 3 * Real.exp (-((n:ℝ) + 1) * x)) (Ioi (0:ℝ))`
- `GppPlanck.hasSum_six_div_pow_four` (proved): `theorem hasSum_six_div_pow_four : HasSum (fun n : ℕ => 6 / ((n:ℝ) + 1) ^ 4) (π ^ 4 / 15)`
- `GppPlanck.planck_summand_eq` (proved): `theorem planck_summand_eq {x : ℝ} (hx : 0 < x) : x ^ 3 / (Real.exp x - 1) = ∑' n : ℕ, x ^ 3 * Real.exp (-((n:ℝ) + 1) * x)`
- `GppPlanck.planck_integral` (proved): `theorem planck_integral : ∫ x in Ioi (0:ℝ), x ^ 3 / (Real.exp x - 1) = π ^ 4 / 15`

Declarations in module at pin: 5 (5 theorem/lemma, 0 stub).

---
*Source pinned: GPPVerify `main` at `29eb87b7d2e2f1931d46c6b279c9b4328ed4726e`. Names and statements from the extraction at the same pin; purpose and provenance audited against the module header fetched via GitHub API.*
