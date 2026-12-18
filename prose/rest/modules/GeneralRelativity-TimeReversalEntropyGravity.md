# TimeReversalEntropyGravity

*Module `GppVerify/GeneralRelativity/TimeReversalEntropyGravity.lean` · topic GeneralRelativity · pinned commit `29eb87b7d2e2f1931d46c6b279c9b4328ed4726e`.*

## What it is

Shows the ADM scalar constraint is even under K↦−K, Schmidt entropy is unchanged under conjugation time reversal, and a time-reversal quotient still leaves distinct volumes distinct. It does not identify Daniel's t with Wigner time reversal.

## Why it matters

It separates time-reversal evenness of gravity from any fixed-volume conclusion.

## Provenance

- Label: `falsifier-nogo`
- Note: No-go for deriving a volume constraint from time-reversal symmetry and entropy invariance alone.
- Authors: unknown (audit pending)

## Citations

- ADM constraint / Schmidt entropy (primary citations unknown from source)

## Main results (exact names, quoted statements)

Hypotheses are those named in each quoted statement; a result with a hypothesis binder is conditional on it. Stub entries are labelled and are not proved results.

- `GppTimeReversalVolume.traceK_time_odd` (proved): `theorem traceK_time_odd (K : Fin n → Fin n → ℝ) : traceK (fun i j => -K i j) = -traceK K`
- `GppTimeReversalVolume.squareK_time_even` (proved): `theorem squareK_time_even (K : Fin n → Fin n → ℝ) : squareK (fun i j => -K i j) = squareK K`
- `GppTimeReversalVolume.adm_scalar_constraint_time_even` (proved): `theorem adm_scalar_constraint_time_even (spatialR energy cosmological : ℝ) (K : Fin n → Fin n → ℝ) : hConstraint spatialR energy cosmological (fun i j => -K i j) = hConstraint spatialR energy cosmological K`
- `GppTimeReversalVolume.momentum_constraint_time_odd` (proved): `theorem momentum_constraint_time_odd (flux current : Fin n → ℝ) : momentumResidual (fun i => -flux i) (fun i => -current i) = fun i => -momentumResidual flux current i`
- `GppTimeReversalVolume.schmidt_entropy_time_even` (proved): `theorem schmidt_entropy_time_even (a : Fin n → ℂ) : schmidtEntropy (fun i => starRingEnd ℂ (a i)) = schmidtEntropy a`
- `GppTimeReversalVolume.reverse_twice` (proved): `theorem reverse_twice (s : ℝ × ℝ) : reverseOrientation (reverseOrientation s) = s`
- `GppTimeReversalVolume.volume_time_even` (proved): `theorem volume_time_even (s : ℝ × ℝ) : spatialVolume (reverseOrientation s) = spatialVolume s`
- `GppTimeReversalVolume.two_sided_time_reversal_does_not_fix_volume` (proved): `theorem two_sided_time_reversal_does_not_fix_volume : ∃ s₁ s₂ : ℝ × ℝ, spatialVolume (reverseOrientation s₁) = spatialVolume s₁ ∧ spatialVolume (reverseOrientation s₂) = spatialVolume s₂ ∧ spatialVolume s₁ ≠ spatialVolume s₂`
- `GppTimeReversalVolume.time_even_entropy_response_vanishes_on_odd_mode` (proved): `theorem time_even_entropy_response_vanishes_on_odd_mode (dS : E →ₗ[ℝ] ℝ) (T : E →ₗ[ℝ] E) (Y : E) (hinv : ∀ x, dS (T x) = dS x) (hodd : T Y = -Y) : dS Y = 0`
- `GppTimeReversalVolume.even_quadratic_direction_not_null` (proved): `theorem even_quadratic_direction_not_null (p : ℝ) (hp : p ≠ 0) : p ^ 2 ≠ 0`

Declarations in module at pin: 17 (10 theorem/lemma, 0 stub).

---
*Source pinned: GPPVerify `main` at `29eb87b7d2e2f1931d46c6b279c9b4328ed4726e`. Names and statements from the extraction at the same pin; purpose and provenance audited against the module header fetched via GitHub API.*
