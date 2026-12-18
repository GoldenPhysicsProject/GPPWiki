# WeylCasimir

*Module `GppVerify/NumberTheory/WeylCasimir.lean` · topic NumberTheory · pinned commit `29eb87b7d2e2f1931d46c6b279c9b4328ed4726e`.*

## What it is

Computes the A₃ Weyl vector ρ=(3,1,−1,−3)/2 and ⟨ρ,ρ⟩=5 as an actual dot-product computation. Older physical conclusions attached to this neighbourhood are recorded as open framework claims with an objection, not as consequences.

## Why it matters

The value 5 stands as algebra independent of disputed physical readings.

## Provenance

- Label: `classical-transcribed`
- Note: Root-system computation is classical; physical attachments are explicitly not derived.
- Authors: Daniel Toupin / Golden Physics Project

## Citations

- Toupin, D. (year unknown), zitterbewegung_T_boundary_FINAL.tex, thm:weyl-casimir-value; arXiv/DOI unknown

## Main results (exact names, quoted statements)

Hypotheses are those named in each quoted statement; a result with a hypothesis binder is conditional on it. Stub entries are labelled and are not proved results.

- `GppWeylCasimir.rhoA3_dot_self` (proved): `theorem rhoA3_dot_self : dotProduct rhoA3 rhoA3 = 5`
- `GppWeylCasimir.weyl_vector_sq_numerator` (proved): `theorem weyl_vector_sq_numerator : 3^2 + 1^2 + 1^2 + 3^2 = (20 : ℤ)`
- `GppWeylCasimir.weyl_vector_casimir_times_four` (proved): `theorem weyl_vector_casimir_times_four : 3^2 + 1^2 + 1^2 + 3^2 = 4 * 5`
- `GppWeylCasimir.weyl_casimir_u4` (proved): `theorem weyl_casimir_u4 : (3^2 + 1^2 + 1^2 + 3^2 : ℤ) / 4 = 5`
- `GppWeylCasimir.muPlusRhoA3_dot_self` (proved): `theorem muPlusRhoA3_dot_self : dotProduct muPlusRhoA3 muPlusRhoA3 = 13`
- `GppWeylCasimir.gr24_lambda1` (proved): `theorem gr24_lambda1 : dotProduct muPlusRhoA3 muPlusRhoA3 - dotProduct rhoA3 rhoA3 = 8`
- `GppWeylCasimir.casimir_vector_eq_seven` (proved): `theorem casimir_vector_eq_seven : casimirD4 lambdaVector = 7`
- `GppWeylCasimir.casimir_spinor_eq_seven` (proved): `theorem casimir_spinor_eq_seven : casimirD4 lambdaSpinor = 7`
- `GppWeylCasimir.casimir_cospinor_eq_seven` (proved): `theorem casimir_cospinor_eq_seven : casimirD4 lambdaCospinor = 7`
- `GppWeylCasimir.casimir_triality_equal` (proved): `theorem casimir_triality_equal : casimirD4 lambdaVector = casimirD4 lambdaSpinor ∧ casimirD4 lambdaSpinor = casimirD4 lambdaCospinor`
- `GppWeylCasimir.casimirSymmetricSU4_zero` (proved): `theorem casimirSymmetricSU4_zero : casimirSymmetricSU4 0 = 0`
- `GppWeylCasimir.casimirSymmetricSU4_one` (proved): `theorem casimirSymmetricSU4_one : casimirSymmetricSU4 1 = 7 / 2`
- `GppWeylCasimir.casimirSymmetricSU4_two` (proved): `theorem casimirSymmetricSU4_two : casimirSymmetricSU4 2 = 8`
- `GppWeylCasimir.casimirSymmetricSU4_three` (proved): `theorem casimirSymmetricSU4_three : casimirSymmetricSU4 3 = 27 / 2`

Declarations in module at pin: 28 (19 theorem/lemma, 0 stub).

---
*Source pinned: GPPVerify `main` at `29eb87b7d2e2f1931d46c6b279c9b4328ed4726e`. Names and statements from the extraction at the same pin; purpose and provenance audited against the module header fetched via GitHub API.*
