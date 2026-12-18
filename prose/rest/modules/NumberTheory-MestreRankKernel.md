# MestreRankKernel

*Module `GppVerify/NumberTheory/MestreRankKernel.lean` · topic NumberTheory · pinned commit `29eb87b7d2e2f1931d46c6b279c9b4328ed4726e`.*

## What it is

Gives kernel-proved Mestre rank bounds for curves 11a1 and 37a1 conditional on GRH(E) and the explicit-formula hypothesis, with every numerical input proved in the kernel rather than trusted from interval arithmetic.

## Why it matters

It removes trusted numerical boxes from a conditional rank bound.

## Provenance

- Label: `gpp-formalization-known`
- Note: Mestre's method is classical; bounds are conditional as named. Numerical values are proved bounds, not numerical evidence alone.
- Authors: unknown (audit pending)

## Citations

- Mestre, J.-F. (year/title unknown from source), explicit-formula rank bound method

## Main results (exact names, quoted statements)

Hypotheses are those named in each quoted statement; a result with a hypothesis binder is conditional on it. Stub entries are labelled and are not proved results.

- `GppMestreRankKernel.traceOfFrobenius_11a1_two` (proved): `theorem traceOfFrobenius_11a1_two : traceOfFrobenius W11a1 2 = -2`
- `GppMestreRankKernel.traceOfFrobenius_37a1_two` (proved): `theorem traceOfFrobenius_37a1_two : traceOfFrobenius W37a1 2 = -2`
- `GppMestreRankKernel.tri_zero` (proved): `theorem tri_zero : tri 0 = 1`
- `GppMestreRankKernel.tri_of_one_le` (proved): `theorem tri_of_one_le {x : ℝ} (hx : 1 ≤ |x|) : tri x = 0`
- `GppMestreRankKernel.tri_of_mem_Icc` (proved): `theorem tri_of_mem_Icc {x : ℝ} (h0 : 0 ≤ x) (h1 : x ≤ 1) : tri x = 1 - x`
- `GppMestreRankKernel.dirichletLogCoeff_two` (proved): `theorem dirichletLogCoeff_two (W : WeierstrassCurve ℤ) {N : ℕ} (hN : ¬ 2 ∣ N) : dirichletLogCoeff W N 2 = traceOfFrobenius W 2 * log 2`
- `GppMestreRankKernel.tsum_dirichletLogCoeff_tri` (proved): `theorem tsum_dirichletLogCoeff_tri (W : WeierstrassCurve ℤ) {N : ℕ} (hN : ¬ 2 ∣ N) : ∑' n : ℕ, dirichletLogCoeff W N n / n * tri (log n) = traceOfFrobenius W 2 * log 2 / 2 * (1 - log 2)`
- `GppMestreRankKernel.integral_tri_arch` (proved): `theorem integral_tri_arch : ∫ x in Ioi (0 : ℝ), (tri 0 - tri x) / (exp x - 1) = (∫ x in Ioc (0 : ℝ) 1, x / (exp x - 1)) - log (1 - exp (-1))`
- `GppMestreRankKernel.log_eleven_le` (proved): `theorem log_eleven_le : log 11 ≤ 2.4`
- `GppMestreRankKernel.log_thirtyseven_le` (proved): `theorem log_thirtyseven_le : log 37 ≤ 3.62`
- `GppMestreRankKernel.neg_log_one_sub_exp_neg_one_le` (proved): `theorem neg_log_one_sub_exp_neg_one_le : -log (1 - exp (-1)) ≤ 0.46`
- `GppMestreRankKernel.integral_tri` (proved): `theorem integral_tri : ∫ x, tri x = 1`
- `GppMestreRankKernel.weilRHS_tri` (proved): `theorem weilRHS_tri (W : WeierstrassCurve ℤ) {N : ℕ} (hN : ¬ 2 ∣ N) : weilRHS W N tri = log N - 2 * (log 2 + log π) - 2 * eulerMascheroniConstant + 2 * ((∫ x in Ioc (0 : ℝ) 1, x / (exp x - 1)) - log (1 - exp (-1))) - traceOfFrobenius W 2 * log 2 * (1 - log 2)`
- `GppMestreRankKernel.weilRHS_tri_le` (proved): `theorem weilRHS_tri_le (W : WeierstrassCurve ℤ) {N : ℕ} (hN : ¬ 2 ∣ N) (ha : traceOfFrobenius W 2 = -2) : weilRHS W N tri ≤ log N - 1.76`

Declarations in module at pin: 25 (17 theorem/lemma, 0 stub).

---
*Source pinned: GPPVerify `main` at `29eb87b7d2e2f1931d46c6b279c9b4328ed4726e`. Names and statements from the extraction at the same pin; purpose and provenance audited against the module header fetched via GitHub API.*
