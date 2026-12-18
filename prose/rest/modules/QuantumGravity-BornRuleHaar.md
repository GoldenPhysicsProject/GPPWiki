# BornRuleHaar

*Module `GppVerify/QuantumGravity/BornRuleHaar.lean` · topic QuantumGravity · pinned commit `29eb87b7d2e2f1931d46c6b279c9b4328ed4726e`.*

## What it is

Formalizes the elementary measure fact behind the claim that a normalized Haar measure pushed forward to [0,1] is a probability measure. Gleason-type uniqueness of the Born rule is an open stub, not a theorem of this module.

## Why it matters

It separates a proved normalization fact from the unproved uniqueness claim.

## Provenance

- Label: `gpp-formalization-known`
- Note: Pushforward fact is standard measure theory; the Born-rule-from-Haar identification is the GPP framework claim and is not proved here.
- Authors: Daniel Toupin / Golden Physics Project

## Citations

- Toupin, D. (2026, version cited in source), On the Nature of Nature v5.2, lem:born-rule-haar; arXiv/DOI unknown
- Gleason uniqueness (primary citation unknown from source)

## Main results (exact names, quoted statements)

Hypotheses are those named in each quoted statement; a result with a hypothesis binder is conditional on it. Stub entries are labelled and are not proved results.

- `GppBorn.haar_probability` (proved): `lemma haar_probability {G : Type*} [TopologicalSpace G] [MeasurableSpace G] (μ : Measure G) [IsProbabilityMeasure μ] : μ Set.univ = 1`
- `GppBorn.born_normalization` (proved): `lemma born_normalization (α β : ℂ) (h : ‖α‖^2 + ‖β‖^2 = 1) : 0 ≤ ‖α‖^2 ∧ 0 ≤ ‖β‖^2 ∧ ‖α‖^2 + ‖β‖^2 = 1`
- `GppBorn.born_probabilities_sum_one` (proved): `lemma born_probabilities_sum_one (p1 p2 : ℝ) (h1 : 0 ≤ p1) (h2 : 0 ≤ p2) (hsum : p1 + p2 = 1) : p1 ≤ 1 ∧ p2 ≤ 1`
- `GppBorn.haar_circle_uniform` (proved): `lemma haar_circle_uniform : ∀ (θ : ℝ), ‖Complex.exp (Complex.I * θ)‖ = 1`
- `GppBorn.open_gleason_uniqueness` (stub): `theorem open_gleason_uniqueness : True`

Declarations in module at pin: 5 (5 theorem/lemma, 1 stub).

---
*Source pinned: GPPVerify `main` at `29eb87b7d2e2f1931d46c6b279c9b4328ed4726e`. Names and statements from the extraction at the same pin; purpose and provenance audited against the module header fetched via GitHub API.*
