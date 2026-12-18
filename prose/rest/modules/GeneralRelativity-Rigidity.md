# Rigidity

*Module `GppVerify/GeneralRelativity/Rigidity.lean` · topic GeneralRelativity · pinned commit `29eb87b7d2e2f1931d46c6b279c9b4328ed4726e`.*

## What it is

States the rigidity claim that shadow symmetry, two-derivative truncation, and positive energy uniquely determine the Einstein equations, alongside Lovelock's theorem. Both are open stubs in this module; uniqueness is not proved here.

## Why it matters

It records the target uniqueness statement and its classical neighbour without claiming a proof.

## Provenance

- Label: `stub`
- Note: GPP rigidity claim is Daniel's; Lovelock's theorem is classical. Neither is formalized in this file.
- Authors: Daniel Toupin / Golden Physics Project

## Citations

- Toupin, D. (2026, version cited in source), On the Nature of Nature v5.2, thm:rigidity; arXiv/DOI unknown
- Lovelock, D. (1971), title unknown from source; arXiv/DOI unknown

## Main results (exact names, quoted statements)

Hypotheses are those named in each quoted statement; a result with a hypothesis binder is conditional on it. Stub entries are labelled and are not proved results.

- `GppRigidity.graviton_shadow_dimension` (proved): `lemma graviton_shadow_dimension : (2 : ℤ) - 2 = 0`
- `GppRigidity.open_lovelock_theorem` (stub): `theorem open_lovelock_theorem : True`
- `GppRigidity.open_einstein_uniqueness_from_shadow` (stub): `theorem open_einstein_uniqueness_from_shadow {c_4D_weyl : ℝ} (_hc : c_4D_weyl = 0) : True`

Declarations in module at pin: 3 (3 theorem/lemma, 2 stub).

---
*Source pinned: GPPVerify `main` at `29eb87b7d2e2f1931d46c6b279c9b4328ed4726e`. Names and statements from the extraction at the same pin; purpose and provenance audited against the module header fetched via GitHub API.*
