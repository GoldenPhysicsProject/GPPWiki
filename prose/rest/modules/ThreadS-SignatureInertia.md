# SignatureInertia

*Module `GppVerify/ThreadS/SignatureInertia.lean` · topic ThreadS · pinned commit `29eb87b7d2e2f1931d46c6b279c9b4328ed4726e`.*

## What it is

Builds the abstract Hermitian inertia core: positive/negative/zero eigenvalue counts of a Hermitian matrix sum to the dimension. Finite-dimensional and zero-free; independent GPPVerify-native development, not a reproduction of Anthropic's zeta-23-lean repository.

## Why it matters

Negative-index counting is how off-line pairs would register in a Weil form.

## Provenance

- Label: `gpp-formalization-known`
- Note: Classical inertia counting in Mathlib eigenvalue API; bridge to Weil positivity is a later file.
- Authors: Golden Physics Project

## Citations

- ThreadS/SOURCES.md (in-tree): Anthropic (2026-08-11), More than two thirds of the zeros of the Riemann zeta function are simple and on the critical line; arXiv/DOI unknown from source
- Baluyot–Goldston–Suriajaya–Turnage-Butterbaugh (year unknown), arXiv:2501.14545 (conditional result distinguished in SOURCES.md; title unknown from source)

## Main results (exact names, quoted statements)

Hypotheses are those named in each quoted statement; a result with a hypothesis binder is conditional on it. Stub entries are labelled and are not proved results.

- `GppThreadS.inertia_sum` (proved): `theorem inertia_sum : nPos hQ + nNeg hQ + nZero hQ = Fintype.card n`

Declarations in module at pin: 4 (1 theorem/lemma, 0 stub).

---
*Source pinned: GPPVerify `main` at `29eb87b7d2e2f1931d46c6b279c9b4328ed4726e`. Names and statements from the extraction at the same pin; purpose and provenance audited against the module header fetched via GitHub API.*
