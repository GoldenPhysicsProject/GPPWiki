# MellinPlancherelL2

*Module `GppVerify/Analysis/MellinPlancherelL2.lean` · topic Analysis · pinned commit `29eb87b7d2e2f1931d46c6b279c9b4328ed4726e`.*

## What it is

Extends Mellin–Plancherel to all of L²((0,∞),dx): the half-density substitution x=e^{−u} is unitary, the principal-line Mellin transform is a linear isometry equivalence onto L²(ℝ), with inversion on Re s=1/2.

## Why it matters

Completeness of the principal series in boundary dimension one is the analytic content behind s=Δ unitarity language.

## Provenance

- Label: `gpp-formalization-known`
- Note: Classical Plancherel theory in principal-line form; completeness/onto statement formalized here.
- Authors: unknown (audit pending)

## Citations

- Pasterski, S. and Shao, S. (year unknown from blueprint excerpt), arXiv:1705.01027, equations (4.7)–(4.9) as cited in blueprint; title unknown from source

## Main results (exact names, quoted statements)

Hypotheses are those named in each quoted statement; a result with a hypothesis binder is conditional on it. Stub entries are labelled and are not proved results.

- `GppMellinPlancherelL2.image_exp_neg` (proved): `theorem image_exp_neg : (fun u : ℝ => Real.exp (-u)) '' (univ : Set ℝ) = Ioi 0`
- `GppMellinPlancherelL2.lintegral_halfLine` (proved): `theorem lintegral_halfLine (G : ℝ → ℝ≥0∞) : ∫⁻ x in Ioi (0 : ℝ), G x = ∫⁻ u : ℝ, ENNReal.ofReal (Real.exp (-u)) * G (Real.exp (-u))`
- `GppMellinPlancherelL2.quasiMeasurePreserving_exp_neg` (proved): `theorem quasiMeasurePreserving_exp_neg : Measure.QuasiMeasurePreserving (fun u : ℝ => Real.exp (-u)) volume μHalf`
- `GppMellinPlancherelL2.quasiMeasurePreserving_neg_log` (proved): `theorem quasiMeasurePreserving_neg_log : Measure.QuasiMeasurePreserving (fun x : ℝ => -Real.log x) μHalf volume`
- `GppMellinPlancherelL2.T_add` (proved): `theorem T_add (f g : ℝ → ℂ) : T (f + g) = T f + T g`
- `GppMellinPlancherelL2.T_smul` (proved): `theorem T_smul (c : ℂ) (f : ℝ → ℂ) : T (c • f) = c • T f`
- `GppMellinPlancherelL2.S_add` (proved): `theorem S_add (f g : ℝ → ℂ) : S (f + g) = S f + S g`
- `GppMellinPlancherelL2.S_smul` (proved): `theorem S_smul (c : ℂ) (f : ℝ → ℂ) : S (c • f) = c • S f`
- `GppMellinPlancherelL2.T_S` (proved): `theorem T_S (g : ℝ → ℂ) : T (S g) = g`
- `GppMellinPlancherelL2.S_T_of_pos` (proved): `theorem S_T_of_pos (f : ℝ → ℂ) {x : ℝ} (hx : 0 < x) : S (T f) x = f x`
- `GppMellinPlancherelL2.enorm_ofReal_of_nonneg` (proved): `theorem enorm_ofReal_of_nonneg {r : ℝ} (hr : 0 ≤ r) : ‖(r : ℂ)‖ₑ = ENNReal.ofReal r`
- `GppMellinPlancherelL2.enorm_sq_T` (proved): `theorem enorm_sq_T (f : ℝ → ℂ) (u : ℝ) : ‖T f u‖ₑ ^ (2 : ℝ) = ENNReal.ofReal (Real.exp (-u)) * ‖f (Real.exp (-u))‖ₑ ^ (2 : ℝ)`
- `GppMellinPlancherelL2.enorm_sq_S` (proved): `theorem enorm_sq_S (g : ℝ → ℂ) (u : ℝ) : ENNReal.ofReal (Real.exp (-u)) * ‖S g (Real.exp (-u))‖ₑ ^ (2 : ℝ) = ‖g u‖ₑ ^ (2 : ℝ)`
- `GppMellinPlancherelL2.lintegral_T` (proved): `theorem lintegral_T (f : ℝ → ℂ) : ∫⁻ u, ‖T f u‖ₑ ^ (2 : ℝ) = ∫⁻ x in Ioi (0 : ℝ), ‖f x‖ₑ ^ (2 : ℝ)`

Declarations in module at pin: 37 (30 theorem/lemma, 0 stub).

---
*Source pinned: GPPVerify `main` at `29eb87b7d2e2f1931d46c6b279c9b4328ed4726e`. Names and statements from the extraction at the same pin; purpose and provenance audited against the module header fetched via GitHub API.*
