# EulerDegreeBlind

*Module `GppVerify/NoGo/EulerDegreeBlind.lean` · topic NoGo · pinned commit `29eb87b7d2e2f1931d46c6b279c9b4328ed4726e`.*

## What it is

Shows the local moment defect D_p=b₁²−b₂ is invariant under the two-channel shift t, hence detects Euler degree, not zero location. Splitting witnesses V_p and H_p do see the shift and are the indicated replacement.

## Why it matters

It retires a proposed off-line-zero detector and names what a detector must use instead.

## Provenance

- Label: `falsifier-nogo`
- Note: Exact invariance computation at local two-channel scope.
- Authors: Codex / Golden Physics Project

## Citations

- Codex (2026-10-08), prime-moment defect note / PR #274 (module header)

## Main results (exact names, quoted statements)

Hypotheses are those named in each quoted statement; a result with a hypothesis binder is conditional on it. Stub entries are labelled and are not proved results.

- `GppNoGo.EulerDegree.defect_shift_invariant` (proved): `theorem defect_shift_invariant (c t : ℝ) (ht : t ≠ 0) : (c * t + c / t) ^ 2 - ((c * t) ^ 2 + (c / t) ^ 2) = (c * 1 + c / 1) ^ 2 - ((c * 1) ^ 2 + (c / 1) ^ 2)`
- `GppNoGo.EulerDegree.splitting_sees_shift` (proved): `theorem splitting_sees_shift (c t : ℝ) (hc : c ≠ 0) (ht : t ≠ 0) : (c * t - c / t) ^ 2 = 0 ↔ t ^ 2 = 1`

Declarations in module at pin: 2 (2 theorem/lemma, 0 stub).

---
*Source pinned: GPPVerify `main` at `29eb87b7d2e2f1931d46c6b279c9b4328ed4726e`. Names and statements from the extraction at the same pin; purpose and provenance audited against the module header fetched via GitHub API.*
