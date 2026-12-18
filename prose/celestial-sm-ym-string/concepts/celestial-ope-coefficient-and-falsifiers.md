# Celestial OPE coefficient and the falsifier modules

*Topic: StringTheory. Source pinned at GPPVerify main `29eb87b7d2e2f1931d46c6b279c9b4328ed4726e`. Statements below are stated at the scope the Lean declarations prove; named hypotheses and open items are labelled as such.*


The analytic core of the StringTheory directory on main is the celestial
OPE coefficient B(Δ₁−1, Δ₂−1) = Γ(Δ₁−1)Γ(Δ₂−1)/Γ(Δ₁+Δ₂−2), formalized in
`GppCelestialOPE`. The coefficient is symmetric, satisfies the shift
recurrences opeCoeff(Δ₁+1, Δ₂) = ((Δ₁−1)/(Δ₁+Δ₂−2))·opeCoeff(Δ₁, Δ₂)
under named nonvanishing hypotheses, and equals the simplex beta integral
∫₀¹ t^(Δ₁−2)(1−t)^(Δ₂−2) dt for Re Δ₁, Re Δ₂ > 1. Its soft residues are
computed at every level: (Δ₁−1)·opeCoeff → 1 as Δ₁ → 1, provided Δ₂−1 is
not a nonpositive integer, and more generally the residue at Δ₁ = 1 − k is
(−1)^k/k! · Γ(Δ₂−1)/Γ(Δ₂−1−k), using the gamma residues
(z+n)Γ(z) → (−1)^n/n! proved by induction. The residue is nonzero under
the stated nonvanishing hypotheses.

Around this coefficient sit three falsifier modules, each refuting a
specific formulation. The Gaussian factor
G = exp((Δ₁−1)² + (Δ₂−1)² + (Δ₃−1)²) is entire, shadow-invariant in each
variable, bounded by 1 and decaying on the principal series, and different
from 1; hence meromorphy in each variable, shadow covariance with trivial
weights, and principal-series boundedness do not determine a coefficient
uniquely (`not_unique_under_basic_hypotheses`). Soft-residue matching does
exclude the Gaussian factor, at Δ₁ = 1 and at every Δ₁ = 1 − k
(`soft_residue_matching_excludes_gauss₂_k` at Δ₂ = 3/2). The Kerr/CFT
falsifier shows the Cardy entropy (π²/3)cT with c = 12J vanishes at J = 0
for every temperature and so cannot equal a positive A/4G
(`not_cardyAllSpins`, with Schwarzschild and Reissner–Nordström positivity
as the other side); the extremal J > 0 case and any hidden-CFT existence
claim are explicitly outside the module. The universality falsifier encodes
a stated universality theorem's hypotheses — S-matrix, massless spin-2,
Standard Model content — in a finite data model where the strong coupling
is a free parameter, and refutes the statement as written because the
four-gluon tree amplitude depends on that coupling
(`not_universalityAsWritten`). None of the three constructs the theory it
tests; each locates a formulation that fails and the extra input that
would be needed.

The provenance of this article is GPP formalization of known result (beta coefficient/residues); falsifier/no-go (Gaussian, Kerr/CFT zero-spin, universality-as-written).

## Citations
- Daniel Toupin (Golden Physics Project) (unknown (version cited, year not given in source)), *Why String Theory Works (v4/v5 as cited in module headers)*. It is a GPP manuscript cited in StringTheory module headers.
- S. J. Parke and T. R. Taylor (unknown (not given in source)), *unknown (title not given in source)*. The four-gluon amplitude form is as recorded in UniversalityCouplingFalsifier.lean header.
