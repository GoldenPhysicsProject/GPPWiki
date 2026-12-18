# Gauge averaging and gap certificates

*Topic: YangMills. Source pinned at GPPVerify main `29eb87b7d2e2f1931d46c6b279c9b4328ed4726e`. Statements below are stated at the scope the Lean declarations prove; named hypotheses and open items are labelled as such.*


Two YangMills modules formalize tools for extracting a gauge-invariant,
gapped sector, each with its hypotheses stated in the theorem rather than
in commentary.

`GppHaarGaugeProjection` proves that averaging over a compact group with
normalized Haar measure is the projection onto invariant functions: the
left-regular average Pf satisfies Pf = constant equal to the integral of f,
P² = P, Pf = f for invariant f, the range is exactly the constants, and P
is self-adjoint for the L² pairing. Normalization is load-bearing and the
module proves the unnormalized trap exactly: for finite left-invariant μ,
P² = (μ univ).toReal • P, so idempotence on a function with nonzero average
forces total mass 1 (`haarAvg_idempotent_iff_mass_one`), with the counting
measure instance P² = |K| • P as the concrete case. The finite gauge layer
is the same statement for a finite group Γ acting on a configuration space:
gaugeAvg is invariant, idempotent, fixes exactly the invariant functions,
and has the invariant functions as its range. Right and inversion
invariance of normalized Haar measure on a compact group are proved from
Mathlib's uniqueness theorem.

`GppSchurComplementGapCertificate` is a quantitative finite-matrix
certificate. For a block matrix H = [[A, B], [Bᵀ, D]] with D ≥ d > 0 and
Schur complement S = A − BD⁻¹Bᵀ ≥ s ≥ 0 in quadratic form, and coupling
bounded by b in the stated sense, H ≥ min(s, d)/(1 + b/d)² in quadratic
form (`schur_gap_certificate`), with a positive-semidefinite form
(`schur_gap_certificate_posSemidef`) and a version taking rational or
interval bounds on s, d, b directly. Three controls delimit the statement:
a truncation without a tail bound certifies nothing, the d hypothesis
cannot be dropped, and self-adjointness of the block form is essential, as
a non-normal counterexample shows. The scope is finite-dimensional real
matrices; nothing in the module is a continuum or uniformity statement, and
feeding it bounds from an actual gauge theory is outside its content.

The provenance of this article is GPP formalization of known result (Haar averaging); GPP-native quantitative certificate form at finite-matrix scope (conservative, audit flag).

## Citations
- The Mathlib community (unknown), *Mathlib (Lean 4 mathematics library)*. It is an external imported and cited library, and version references in module headers vary (4.19.0-4.33.1).
