# The Cayley–Dickson tower

*Topic: StringTheory. Source pinned at GPPVerify main `29eb87b7d2e2f1931d46c6b279c9b4328ed4726e`. Statements below are stated at the scope the Lean declarations prove; named hypotheses and open items are labelled as such.*


`GppCayleyDickson` builds the tower ℝ → ℂ → ℍ → 𝕆 by an explicit doubling
construction. For a base A with addition, negation, subtraction,
multiplication, conjugation, and zero — no associativity assumed — CD A is
the type of pairs (a, b) with the Baez–Huerta product
(a, b)(c, d) = (ac − d̄b, da + bc̄), conjugation (ā, −b), and norm square
‖(a,b)‖² = ‖a‖² + ‖b‖². Iterating from ℝ gives Cx = CD ℝ, Hq = CD Cx, and
Oc = CD Hq.

The proved content, each item by componentwise polynomial identity, is:
conjugation is an anti-involution at every level; x·x̄ = x̄·x = ‖x‖² and
‖xy‖² = ‖x‖²‖y‖² at ℂ, ℍ, and 𝕆, the last being the eight-square identity,
so each level is a normed division algebra in the composition sense; ℂ is
commutative; ℍ is associative and not commutative; 𝕆 is alternative in the
left, right, and flexible forms and not associative, with an explicit
witness; the associator of 𝕆 is alternating; nsq x = 0 implies x = 0 at
each level; and the embedded 1 is a two-sided unit. The Baez–Huerta spinor
trilinear tri vanishes at all four levels (`tri_real`, `tri_cx`, `tri_hq`,
`tri_oc`), distinguished in the module from the real-part associator
identity Re((xy)z) = Re(x(yz)), which is proved under its own names.
Equivalences with Mathlib's ℂ and ℍ[ℝ] are constructed, and
`OctonionBridge.lean` identifies Oc with the parametrized-doubling
octonions O8 used in the RiemannHypothesis tree, transporting the trilinear
vanishing across the equivalence.

What the tower does not include is the classification: that these are the
only normed division algebras is `HurwitzClassification`, a named
hypothesis in `HurwitzHypothesis.lean`, with the premise shown inhabited
and the conclusion verified on ℝ, ℂ, and ℍ, and dimension consequences
derived from the hypothesis where used. The physical readings of the tower
— three generations, brane dimensions — are conditional or finite
arithmetic, as the three-generations article records.

The provenance of this article is definition/construction; GPP formalization of known result (composition identities); conjecture/named open proposition (HurwitzClassification hypothesis).

## Citations
- J. C. Baez and J. Huerta (unknown (not given in source)), *unknown (title not given in source)*. The doubling convention and critical brane dimensions are as recorded in CayleyDickson.lean / DivisionAlgebras.lean headers.
- A. Hurwitz (1898), *unknown (title not given in source)*. It is cited in module headers as Hurwitz 1898.
- A. A. Albert (1947), *unknown (title not given in source)*. It is cited in HurwitzHypothesis.lean header.
- K. Urbanik and F. B. Wright (1960), *unknown (title not given in source)*. It is cited in HurwitzHypothesis.lean header.
