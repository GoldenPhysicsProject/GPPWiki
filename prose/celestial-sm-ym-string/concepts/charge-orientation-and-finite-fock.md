# Charge, orientation, and the finite Fock toy

*Topic: StandardModel. Source pinned at GPPVerify main `29eb87b7d2e2f1931d46c6b279c9b4328ed4726e`. Statements below are stated at the scope the Lean declarations prove; named hypotheses and open items are labelled as such.*


A large part of the Standard Model directory — 144 Lean modules at the
pinned commit, about half of them on CPT and orientation by the directory
README's account — treats charge, parity, and time arrow as independent
signs whose product is observable. This batch covers the finite core of
that programme; the orientation cluster as a whole is a listed gap.

The concrete finite model is `GppRelationalChargeFiniteFockToy`. After a
diagonal orientation quotient, the one-particle sector has two amplitudes,
matter and antimatter, with relational U(1) weights +1 and −1. The module
second-quantizes only the occupation bookkeeping for one fermionic mode of
each: basis states (n_M, n_A) with Boolean occupations, charge
Q = n_M − n_A, number N = n_M + n_A, and energy H = εN. The four states —
vacuum, matter, antimatter, pair — have charges 0, +1, −1, 0 and energies
0, ε, ε, 2ε (`fock_basis_spectrum`); charge conjugation swaps the
occupations, reverses Q, and preserves N and H. The module is explicit
that this is not a CAR-algebra construction but the occupation-spectrum
skeleton such a construction must reproduce. The parameter ε is an input
energy scale; no mass value is derived.

The electroweak angle module, `GppWeinbergSU5`, is finite algebra of a
different kind: on the fundamental 5 of SU(5), the diagonal generators
T₃ = diag(0,0,0,½,−½) and Y = diag(−⅓,−⅓,−⅓,½,½) are traceless and
trace-orthogonal, Tr(Y²)/Tr(T₃²) = 5/3 (`hypercharge_normalization`), and
with the single-coupling normalization this gives sin²θ_W = 3/8
(`weinberg_su5`), with the same ratios on the 10 = Λ²5 as a
representation-independence check. This is the tree-level unification-scale
value; running to M_Z is not in the module, and the embedding is assumed,
not derived from the spectrum carrier.

The provenance of this article is definition/construction (finite Fock toy); classical transcribed (SU(5) angle algebra).

## Citations
- H. Georgi and S. L. Glashow (unknown (not given in source)), *unknown (title not given in source)*. The SU(5) embedding derivation is as recorded in WeinbergSU5.lean header.
- Daniel Toupin (Golden Physics Project) (unknown (version cited, year not given in source)), *Which Way Is Forward? (v18/v19 as cited in module headers)*. It is a GPP manuscript cited in PatiSalamHypercharge.lean and Spin102ChiralRealityCore.lean.
