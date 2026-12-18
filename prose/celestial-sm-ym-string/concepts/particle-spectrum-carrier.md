# The finite particle-spectrum carrier

*Topic: StandardModel. Source pinned at GPPVerify main `29eb87b7d2e2f1931d46c6b279c9b4328ed4726e`. Statements below are stated at the scope the Lean declarations prove; named hypotheses and open items are labelled as such.*


The Standard Model sector of GPPVerify contains a finite, algebraic model
of one generation's particle content. It is a carrier of dimensions and
rational charges, not a quantum field theory: no fields, Lagrangians, or
dynamics are constructed, and no particle mass is derived anywhere in the
modules covered here.

The spectrum module, `GppPrimePatiSalamSpectrum`, assumes candidate carrier
dimensions V₄ of dimension 4 and V_L, V_R of dimension 2 — the Pati–Salam
pattern SU(4) × SU(2)_L × SU(2)_R, with the dimensions taken as input from
a prime-incidence selection made elsewhere — and proves the finite
arithmetic that follows: one chiral family has 4·2 + 4·2 = 16 complex Weyl
slots (`chiral_family_dimension`), the Spin(10) vector decomposes as
10 = C(4,2) + 2·2 (`vector_ten_dimension`), the adjoint count is
15 + 3 + 3 + 6·2·2 = 45 (`spin10_adjoint_dimension`), and the E₆ and E₈
dimension ladders 16 + 10 + 1 = 27, 45 + 16 + 16 + 1 = 78, and
78 + 8 + 27·3 + 27·3 = 248 hold as finite identities. Electric charge is
the rational function Q = l/2 + r/2 + X/6 of twice-left-isospin,
twice-right-isospin, and X = 3(B − L); evaluating it gives the familiar
charges: left lepton doublet (0, −1), left quark doublet (2/3, −1/3), and
the same values for the right-handed doublets in the physical-particle
convention (`left_lepton_charges`, `left_quark_charges`,
`right_lepton_charges`, `right_quark_charges`).

The hypercharge module, `GppPatiSalamHypercharge`, is the same arithmetic
read in the other direction: with Y = T₃R + X/6, the observed hypercharges
1/6, −1/2, 2/3, −1/3, 0, −1 are reproduced, left-handed fields reconstruct
as SU(2)_R singlets, right-handed fields as doublet weights ±1, an X = 6,
T₃R = −1 component is hypercharge-neutral, and the four Yukawa hypercharge
sums vanish. The module states its own scope: rational charge arithmetic
only, with SU(2)_R as a gauge group and dynamical symmetry breaking not
constructed. The Spin(10,2) module adds a finite sign and conjugation core
for the branching (16, +) + (16̄, −); the Clifford-algebra derivation behind
that branching is in the manuscript it accompanies, not in the Lean file.

The provenance of this article is classical transcribed (Pati-Salam/Spin(10) finite arithmetic); carrier-dimension selection is GPP input from elsewhere, not proved in these modules.

## Citations
- Daniel Toupin (Golden Physics Project) (unknown (version cited, year not given in source)), *Which Way Is Forward? (v18/v19 as cited in module headers)*. It is a GPP manuscript cited in PatiSalamHypercharge.lean and Spin102ChiralRealityCore.lean.
