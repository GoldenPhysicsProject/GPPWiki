# TransposeNotCompletelyPositive

*Module `GppVerify/QuantumInformation/TransposeNotCompletelyPositive.lean` · topic QuantumInformation · pinned commit `29eb87b7d2e2f1931d46c6b279c9b4328ed4726e`.*

## What it is

Defines transpose on M₂(ℂ) as a ℂ-linear map, proves its Choi matrix is exactly SWAP, and concludes transpose is not completely positive, retiring the concrete d=2 stub.

## Why it matters

Positive but not completely positive is the exact sense in which time-reversal-as-transposition fails complete positivity.

## Provenance

- Label: `classical-transcribed`
- Note: Classical fact about transpose; formalized unconditionally for M₂(ℂ).
- Authors: Golden Physics Project

## Citations

- Toupin, D. (year unknown), The Half-Flip Proposition, Proposition 2.2; arXiv/DOI unknown
- Choi's theorem (primary citation unknown from source)

## Main results (exact names, quoted statements)

Hypotheses are those named in each quoted statement; a result with a hypothesis binder is conditional on it. Stub entries are labelled and are not proved results.

- `GppHalfFlipMatrix.choiMatrix_transposeMap_eq_SWAP` (proved): `theorem choiMatrix_transposeMap_eq_SWAP : GppChoiMatrix.ChoiMatrix transposeMap = SWAP`
- `GppHalfFlipMatrix.transposeMap_not_completelyPositive` (proved): `theorem transposeMap_not_completelyPositive : ¬ GppChoiMatrix.CompletelyPositive transposeMap`

Declarations in module at pin: 3 (2 theorem/lemma, 0 stub).

---
*Source pinned: GPPVerify `main` at `29eb87b7d2e2f1931d46c6b279c9b4328ed4726e`. Names and statements from the extraction at the same pin; purpose and provenance audited against the module header fetched via GitHub API.*
