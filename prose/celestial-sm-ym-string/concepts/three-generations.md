# Three generations and the Cayley–Dickson layers

*Topic: StandardModel. Source pinned at GPPVerify main `29eb87b7d2e2f1931d46c6b279c9b4328ed4726e`. Statements below are stated at the scope the Lean declarations prove; named hypotheses and open items are labelled as such.*


The three-generation material in GPPVerify has three distinct layers, and
the encyclopedia keeps them separate because they have different logical
status.

The first layer is finite counting, proved outright. The Cayley–Dickson
stage set {0, 1, 2, 3} — ℝ together with the three proper doublings ℂ, ℍ,
𝕆 — has cardinality 4, so there are exactly three doublings
(`GppSM.cdStages_card`, `GppSM.exactly_three_doublings`); the dimensions are
{1, 2, 4, 8} (`nda_dimensions_image`), and 16 is outside that set
(`sedenion_dim_outside_nda_set`). The division-algebra tower itself is
constructed in `GppCayleyDickson`: the doubling CD A with the Baez–Huerta
product, iterated to Cx, Hq, Oc, with conjugation an anti-involution,
multiplicative norm square at each level (the eight-square identity for
Oc), ℍ associative and noncommutative, and Oc alternative but not
associative, with an explicit witness.

The second layer is the Hurwitz classification — that ℝ, ℂ, ℍ, 𝕆 are the
only normed division algebras — which is not proved. It appears as named
hypotheses: `GppSM.HurwitzDimensionHypothesis`, a dimension statement whose
own documentation notes that Mathlib's associative `NormedDivisionRing`
excludes the octonions, making the 8 case vacuous as literally stated; and
`GppCayleyDickson.HurwitzClassification`, a composition-algebra statement
without associativity, with the classical sources (Hurwitz 1898; Albert
1947; Urbanik–Wright 1960) cited in the module header. Every declaration
using the latter takes it as an explicit hypothesis. What is proved
unconditionally around it includes the dimension arithmetic
{1,2,4,8} + 2 = {3,4,6,10} behind the classical Green–Schwarz dimensions.

The third layer is the physical identification of the three doublings with
three fermion generations. In `ThreeGenerations.lean` this is conditional:
`three_generations_of_link6_and_anomaly` and
`three_generations_of_anomaly_cancellation` derive n_gen = 3 from explicit
hypotheses — a Link-6 identification of celestial and Weyl-anomaly central
charges, vanishing of the celestial charge, and an anomaly-counting input
of Boyle–Turok type (48 = 16 × 3). The Link-6 step is recorded in the
module as an open problem, and the counting identity 48/16 = 3 appears in
`GppDivisionAlgebras` as finite arithmetic. No module covered here derives
the generation count from first principles, and none derives fermion
masses; the Koide module proves the phase-sum identity and that the
empirical ratio Q = 2/3, taken as given, forces ε = √2.

The provenance of this article is definition/construction and classical transcribed counting; conjecture/named open proposition (Link 6 identification; Hurwitz classification as hypothesis).

## Citations
- A. Hurwitz (1898), *unknown (title not given in source)*. It is cited in module headers as Hurwitz 1898.
- A. A. Albert (1947), *unknown (title not given in source)*. It is cited in HurwitzHypothesis.lean header.
- K. Urbanik and F. B. Wright (1960), *unknown (title not given in source)*. It is cited in HurwitzHypothesis.lean header.
- L. Boyle and N. Turok (2021), *unknown (title not given in source)*. It is cited in ThreeGenerations.lean / blueprint as Boyle-Turok 2021.
- Daniel Toupin (Golden Physics Project) (unknown (version cited, year not given in source)), *On the Nature of Nature (v5.2 / v5.2.1.3 as cited in module headers)*. It is a GPP manuscript cited in ThreeGenerations.lean and KoideRelation.lean.
- J. C. Baez and J. Huerta (unknown (not given in source)), *unknown (title not given in source)*. The doubling convention and critical brane dimensions are as recorded in CayleyDickson.lean / DivisionAlgebras.lean headers.
