# The Yang–Mills gap: what is formalized

*Topic: YangMills. Source pinned at GPPVerify main `29eb87b7d2e2f1931d46c6b279c9b4328ed4726e`. Statements below are stated at the scope the Lean declarations prove; named hypotheses and open items are labelled as such.*


The YangMills directory contains six modules at the pinned commit. Yang–
Mills existence and the mass gap is an open Millennium Prize problem, and
the directory's own header module, `GppYangMillsMassGap`, says so in terms:
the target statement — a Wightman QFT on ℝ^(1,3) with compact simple gauge
group, spectrum {0} ∪ [M, ∞) with M > 0, confinement, and nontriviality —
is carried as the open stubs `open_yang_mills_mass_gap` and
`open_yang_mills_existence`, which are `True`-valued placeholders recording
the open problem, not partial proofs. Formalizing the surrounding
formalism would not close it, and the module distinguishes that library gap
from the open mathematics.

What is proved in that module is rational arithmetic about explicit
functions of two natural numbers: the SU(N) Casimirs in standard
normalization (C₂(fund) = (N²−1)/(2N), so 4/3 for SU(3)), their ratio
2N²/(N²−1), the ratio function mass_gap_ratio N k = 2N/(k+N) with values
3/2 at (3,1) and 1 at (3,3), its positivity, bound by 2, and strict decrease
in k, the Sugawara dimension formula Δ = C₂/(k + h∨) as a rational
function, the Sugawara central charge formula and its positivity, and
glueball mass ratios as ratios of the defined function glueballMass. The
module is explicit that reading mass_gap_ratio as M/Λ_QCD requires both the
unconstructed celestial Hamiltonian and a quantized positive-integer
Kac–Moody level k = 4π/g², which it records as unverified source input
after a literature check failed to find the claim in the cited celestial
papers. The theorems are therefore stated about the ratio function, never
about a physical mass M, and no mass gap is claimed.

The remaining modules formalize infrastructure that a gap argument would
use, each at its own scope: the transfer-matrix gap and exponential
clustering equivalence, Haar gauge averaging as a projection, a quantitative
Schur-complement gap certificate for finite matrices, the generation of
su(3) by two explicit curvature values, and the quaternionic Hopf clutching
data. Those are covered in the companion concept and module articles.

The provenance of this article is stub (open_yang_mills_mass_gap, open_yang_mills_existence); classical transcribed rational arithmetic.

## Citations
- Daniel Toupin (Golden Physics Project) (unknown (not given in source)), *Yang-Mills Theory via Celestial Holography and Kac-Moody Algebras (YM_PAPER35.tex)*. It is a GPP manuscript cited in MassGap.lean header.
