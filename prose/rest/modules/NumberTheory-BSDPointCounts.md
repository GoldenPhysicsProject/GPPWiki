# BSDPointCounts

*Module `GppVerify/NumberTheory/BSDPointCounts.lean` · topic NumberTheory · pinned commit `29eb87b7d2e2f1931d46c6b279c9b4328ed4726e`.*

## What it is

Counts points on E:y²=x³−x over 𝔽_p at small good primes as Finset cardinalities, giving Frobenius traces and Hasse bounds. The BSD rank formula and parity conjecture are open stubs.

## Why it matters

It separates finite checkable arithmetic from the open rank formula.

## Provenance

- Label: `gpp-formalization-known`
- Note: Finite point counts are decidable computations; BSD itself is classical open mathematics, not proved.
- Authors: Daniel Toupin / Golden Physics Project

## Citations

- Toupin, D. (year unknown), On the Nature of Nature, BSD chapter, worked example E: y²=x³−x (Cremona label 32a2 per header); arXiv/DOI unknown
- Birch–Swinnerton-Dyer conjecture (primary citation unknown from source)

## Main results (exact names, quoted statements)

Hypotheses are those named in each quoted statement; a result with a hypothesis binder is conditional on it. Stub entries are labelled and are not proved results.

- `GppBSD.pointCount_three` (proved): `theorem pointCount_three : pointCount 3 = 4`
- `GppBSD.tracePairing_three` (proved): `theorem tracePairing_three : tracePairing 3 = 0`
- `GppBSD.pointCount_five` (proved): `theorem pointCount_five : pointCount 5 = 8`
- `GppBSD.tracePairing_five` (proved): `theorem tracePairing_five : tracePairing 5 = -2`
- `GppBSD.pointCount_seven` (proved): `theorem pointCount_seven : pointCount 7 = 8`
- `GppBSD.tracePairing_seven` (proved): `theorem tracePairing_seven : tracePairing 7 = 0`
- `GppBSD.pointCount_eleven` (proved): `theorem pointCount_eleven : pointCount 11 = 12`
- `GppBSD.tracePairing_eleven` (proved): `theorem tracePairing_eleven : tracePairing 11 = 0`
- `GppBSD.pointCount_thirteen` (proved): `theorem pointCount_thirteen : pointCount 13 = 8`
- `GppBSD.tracePairing_thirteen` (proved): `theorem tracePairing_thirteen : tracePairing 13 = 6`
- `GppBSD.pointCount_seventeen` (proved): `theorem pointCount_seventeen : pointCount 17 = 16`
- `GppBSD.tracePairing_seventeen` (proved): `theorem tracePairing_seventeen : tracePairing 17 = 2`
- `GppBSD.pointCount_nineteen` (proved): `theorem pointCount_nineteen : pointCount 19 = 20`
- `GppBSD.tracePairing_nineteen` (proved): `theorem tracePairing_nineteen : tracePairing 19 = 0`

Declarations in module at pin: 49 (43 theorem/lemma, 2 stub).

---
*Source pinned: GPPVerify `main` at `29eb87b7d2e2f1931d46c6b279c9b4328ed4726e`. Names and statements from the extraction at the same pin; purpose and provenance audited against the module header fetched via GitHub API.*
