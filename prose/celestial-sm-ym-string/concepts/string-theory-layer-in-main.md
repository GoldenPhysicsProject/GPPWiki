# The string-theory layer as it stands on main

*Topic: StringTheory. Source pinned at GPPVerify main `29eb87b7d2e2f1931d46c6b279c9b4328ed4726e`. Statements below are stated at the scope the Lean declarations prove; named hypotheses and open items are labelled as such.*


At the pinned commit, `GppVerify/StringTheory/` contains nine Lean modules,
and the encyclopedia describes exactly those. There is no Virasoro algebra
module, no Sugawara construction, and no Cardy formula module on main: a
tree search for those names returns no files. Related material exists only
in narrower forms elsewhere — the Sugawara dimension and central charge as
rational functions in `GppYangMillsMassGap`, and a Cardy entropy function
inside a falsifier module — and work on other branches is not described
here, since only main is pinned.

The nine modules fall into three groups. First, the division-algebra tower:
`CayleyDickson.lean` constructs ℝ → ℂ → ℍ → 𝕆 by doubling and proves the
composition-algebra identities; `HurwitzHypothesis.lean` carries the
Hurwitz classification as a named hypothesis with unconditional dimension
arithmetic around it; `OctonionBridge.lean` identifies the two octonion
constructions in the tree; and `DivisionAlgebras.lean` is an older
finite-arithmetic module (dimension counts, critical brane dimensions
{4,5,7,11} as the image of {1,2,4,8} under +3, 48/16 = 3) whose header
still lists open stubs that are no longer present in the file — the
encyclopedia notes the stale header rather than repeating it.

Second, celestial OPE coefficient analysis: the beta-function coefficient
B(Δ₁−1, Δ₂−1), its symmetry, shift recurrences, simplex integral form, and
soft residues at Δ₁ = 1 − k for every k, together with the Gaussian-factor
falsifier showing that meromorphy, shadow covariance, and principal-series
boundedness do not determine a three-point coefficient uniquely, while
soft-residue matching excludes the Gaussian factor. Third, two further
falsifiers: the Kerr/CFT Cardy count with c = 12J cannot reproduce A/4G at
J = 0, and a universality statement for the celestial CFT as written is
refuted by coupling variation. Falsifiers are recorded as what they are:
refutations of specific formulations, not constructions of the theories
those formulations described. No string spectrum, worldsheet CFT, or
amplitude is constructed in this directory on main, and no mass is derived.

The provenance of this article is mixed: definition/construction, classical transcribed, falsifier/no-go; no Virasoro/Sugawara/Cardy module on main at pinned commit.

## Citations
- Daniel Toupin (Golden Physics Project) (unknown (version cited, year not given in source)), *Why String Theory Works (v4/v5 as cited in module headers)*. It is a GPP manuscript cited in StringTheory module headers.
- J. C. Baez and J. Huerta (unknown (not given in source)), *unknown (title not given in source)*. The doubling convention and critical brane dimensions are as recorded in CayleyDickson.lean / DivisionAlgebras.lean headers.
- A. Hurwitz (1898), *unknown (title not given in source)*. It is cited in module headers as Hurwitz 1898.
