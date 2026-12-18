# SuzukiReflectionSymmetry

*Module `GppVerify/ThreadWeilParity/SuzukiReflectionSymmetry.lean` · topic ThreadWeilParity · pinned commit `29eb87b7d2e2f1931d46c6b279c9b4328ed4726e`.*

## What it is

Proves the algebraic core of Suzuki reflection symmetry for an arbitrary function I:ℂ→ℂ: A(−z)=−B(z), W₀ odd, W_π even, and m̂ odd where defined. The operator T, reflection R, and integral transform are not defined here.

## Why it matters

Parity of the Weyl pair is forced by reflection symmetry alone, before analysis enters.

## Provenance

- Label: `gpp-formalization-known`
- Note: Pure symmetry/algebra portion; functional-analytic Suzuki inputs remain hypotheses elsewhere.
- Authors: unknown (audit pending)

## Citations

- Suzuki (year/title unknown from source), Suzuki–Herglotz thread; formalization_queue item dcebf59f

## Main results (exact names, quoted statements)

Hypotheses are those named in each quoted statement; a result with a hypothesis binder is conditional on it. Stub entries are labelled and are not proved results.

- `GppWeilParity.suzukiA_neg_eq_neg_suzukiB` (proved): `theorem suzukiA_neg_eq_neg_suzukiB (I : ℂ → ℂ) (z : ℂ) : suzukiA I (-z) = -suzukiB I z`
- `GppWeilParity.suzukiB_neg_eq_neg_suzukiA` (proved): `theorem suzukiB_neg_eq_neg_suzukiA (I : ℂ → ℂ) (z : ℂ) : suzukiB I (-z) = -suzukiA I z`
- `GppWeilParity.suzukiW0_odd` (proved): `theorem suzukiW0_odd (I : ℂ → ℂ) (z : ℂ) : suzukiA I (-z) + suzukiB I (-z) = -(suzukiA I z + suzukiB I z)`
- `GppWeilParity.suzukiWpi_even` (proved): `theorem suzukiWpi_even (I : ℂ → ℂ) (z : ℂ) : suzukiA I (-z) - suzukiB I (-z) = suzukiA I z - suzukiB I z`
- `GppWeilParity.suzuki_mHat_odd` (proved): `theorem suzuki_mHat_odd (I : ℂ → ℂ) (z : ℂ) : -Complex.I * (suzukiA I (-z) + suzukiB I (-z)) / (suzukiA I (-z) - suzukiB I (-z)) = -(-Complex.I * (suzukiA I z + suzukiB I z) / (suzukiA I z - suzukiB I z))`

Declarations in module at pin: 7 (5 theorem/lemma, 0 stub).

---
*Source pinned: GPPVerify `main` at `29eb87b7d2e2f1931d46c6b279c9b4328ed4726e`. Names and statements from the extraction at the same pin; purpose and provenance audited against the module header fetched via GitHub API.*
