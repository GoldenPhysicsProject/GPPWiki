# ChoiMatrix

*Module `GppVerify/QuantumInformation/ChoiMatrix.lean` · topic QuantumInformation · pinned commit `29eb87b7d2e2f1931d46c6b279c9b4328ed4726e`.*

## What it is

Builds complete positivity and the Choi matrix for arbitrary finite-dimensional linear maps and proves the forward direction of Choi's theorem: completely positive maps have positive semidefinite Choi matrices.

## Why it matters

It is the general framework that turns a non-PSD Choi matrix into non-complete-positivity.

## Provenance

- Label: `classical-transcribed`
- Note: Classical Choi theory infrastructure; converse direction is not the proved content here.
- Authors: Golden Physics Project

## Citations

- Choi, M.-D. (year/title unknown from source), Choi's theorem

## Main results (exact names, quoted statements)

Hypotheses are those named in each quoted statement; a result with a hypothesis binder is conditional on it. Stub entries are labelled and are not proved results.

- `GppChoiMatrix.maxEntangled_posSemidef` (proved): `theorem maxEntangled_posSemidef : (maxEntangled (n := n)).PosSemidef`
- `GppChoiMatrix.choiMatrix_posSemidef_of_completelyPositive` (proved): `theorem choiMatrix_posSemidef_of_completelyPositive {Φ : Matrix n n ℂ →ₗ[ℂ] Matrix n n ℂ} (hΦ : CompletelyPositive Φ) : (ChoiMatrix Φ).PosSemidef`
- `GppChoiMatrix.not_completelyPositive_of_not_posSemidef_choiMatrix` (proved): `theorem not_completelyPositive_of_not_posSemidef_choiMatrix {Φ : Matrix n n ℂ →ₗ[ℂ] Matrix n n ℂ} (h : ¬ (ChoiMatrix Φ).PosSemidef) : ¬ CompletelyPositive Φ`

Declarations in module at pin: 7 (3 theorem/lemma, 0 stub).

---
*Source pinned: GPPVerify `main` at `29eb87b7d2e2f1931d46c6b279c9b4328ed4726e`. Names and statements from the extraction at the same pin; purpose and provenance audited against the module header fetched via GitHub API.*
