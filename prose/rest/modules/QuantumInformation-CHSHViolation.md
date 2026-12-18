# CHSHViolation

*Module `GppVerify/QuantumInformation/CHSHViolation.lean` · topic QuantumInformation · pinned commit `29eb87b7d2e2f1931d46c6b279c9b4328ed4726e`.*

## What it is

Evaluates the CHSH combination at the source angle configuration exactly as −1−√2, hence |S|=1+√2>2 and |S|≤2√2, and formalizes the CKW monogamy algebra step. It does not prove 2√2 is the quantum supremum or that Haar measure forces the Tsirelson bound.

## Why it matters

An exact violation value, not a decimal approximation, at a named configuration.

## Provenance

- Label: `classical-transcribed`
- Note: Textbook CHSH/Tsirelson/CKW material, as the header states; structural Haar claim not formalized.
- Authors: Daniel Toupin / Golden Physics Project

## Citations

- Toupin, D. (2026, version cited in source), On the Nature of Nature v5.2.1.3, 'Bell Inequalities from Haar Measure' and 'Monogamy of Entanglement'; arXiv/DOI unknown
- CHSH / Tsirelson / Coffman–Kundu–Wootters (primary citations unknown from source)

## Main results (exact names, quoted statements)

Hypotheses are those named in each quoted statement; a result with a hypothesis binder is conditional on it. Stub entries are labelled and are not proved results.

- `GppCHSHViolation.chshValue_eq` (proved): `theorem chshValue_eq : chshValue = -1 - Real.sqrt 2`
- `GppCHSHViolation.chshValue_exceeds_classical_bound` (proved): `theorem chshValue_exceeds_classical_bound : 2 < |chshValue|`
- `GppCHSHViolation.chshValue_within_tsirelson_bound` (proved): `theorem chshValue_within_tsirelson_bound : |chshValue| ≤ 2 * Real.sqrt 2`
- `GppCHSHViolation.ckw_forces_zero_concurrence` (proved): `theorem ckw_forces_zero_concurrence {x y : ℝ} (h1 : 1 + x ^ 2 ≤ y ^ 2) (h2 : y ^ 2 ≤ 1) : x = 0`

Declarations in module at pin: 6 (4 theorem/lemma, 0 stub).

---
*Source pinned: GPPVerify `main` at `29eb87b7d2e2f1931d46c6b279c9b4328ed4726e`. Names and statements from the extraction at the same pin; purpose and provenance audited against the module header fetched via GitHub API.*
