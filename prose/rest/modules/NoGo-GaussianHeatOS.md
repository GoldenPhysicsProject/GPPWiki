# GaussianHeatOS

*Module `GppVerify/NoGo/GaussianHeatOS.lean` · topic NoGo · pinned commit `29eb87b7d2e2f1931d46c6b279c9b4328ed4726e`.*

## What it is

Shows one prime's Gaussian heat amplitude g_a(t)=(4πt)^{−1/2}e^{−a²/(4t)} has a negative 2×2 OS–Hankel determinant for every a≠0, so naive termwise transfer of OS positivity through Gaussian subordination fails.

## Why it matters

Positivity cannot be imported prime-by-prime through the heat kernel.

## Provenance

- Label: `falsifier-nogo`
- Note: No-go for naive transfer; Archimedean/Gamma part must restore positivity.
- Authors: Codex / Golden Physics Project

## Citations

- Codex (2026-10-11), GPP-bridge work/codex/2026-10-11_os_kms_critical_arithmetic_transport.md §3

## Main results (exact names, quoted statements)

Hypotheses are those named in each quoted statement; a result with a hypothesis binder is conditional on it. Stub entries are labelled and are not proved results.

- `GppNoGo.GaussianHeatOS.g_left` (proved): `lemma g_left (a : ℝ) (ha : a ≠ 0) : g a (2 * (3 * a ^ 2 / 16)) = exp (-(2 / 3)) / sqrt (3 * π * a ^ 2 / 2)`
- `GppNoGo.GaussianHeatOS.g_right` (proved): `lemma g_right (a : ℝ) (ha : a ≠ 0) : g a (2 * (5 * a ^ 2 / 16)) = exp (-(2 / 5)) / sqrt (5 * π * a ^ 2 / 2)`
- `GppNoGo.GaussianHeatOS.g_mid` (proved): `lemma g_mid (a : ℝ) (ha : a ≠ 0) : g a (3 * a ^ 2 / 16 + 5 * a ^ 2 / 16) = exp (-(1 / 2)) / sqrt (2 * π * a ^ 2)`
- `GppNoGo.GaussianHeatOS.gaussian_ratio` (proved): `theorem gaussian_ratio (a : ℝ) (ha : a ≠ 0) : g a (2 * (3 * a ^ 2 / 16)) * g a (2 * (5 * a ^ 2 / 16)) = 4 * exp (-(1 / 15)) / sqrt 15 * g a (3 * a ^ 2 / 16 + 5 * a ^ 2 / 16) ^ 2`
- `GppNoGo.GaussianHeatOS.ratio_lt_one` (proved): `lemma ratio_lt_one : 4 * exp (-(1 / 15)) / sqrt 15 < 1`
- `GppNoGo.GaussianHeatOS.gaussian_hankel_det_neg` (proved): `theorem gaussian_hankel_det_neg (a : ℝ) (ha : a ≠ 0) : hankelDet a (3 * a ^ 2 / 16) (5 * a ^ 2 / 16) < 0`

Declarations in module at pin: 8 (6 theorem/lemma, 0 stub).

---
*Source pinned: GPPVerify `main` at `29eb87b7d2e2f1931d46c6b279c9b4328ed4726e`. Names and statements from the extraction at the same pin; purpose and provenance audited against the module header fetched via GitHub API.*
