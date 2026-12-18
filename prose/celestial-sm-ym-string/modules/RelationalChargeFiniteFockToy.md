# RelationalChargeFiniteFockToy

*Topic: StandardModel. Source: `GppVerify/StandardModel/RelationalChargeFiniteFockToy.lean` at GPPVerify main `29eb87b7d2e2f1931d46c6b279c9b4328ed4726e`. Namespace: `GppRelationalChargeFiniteFockToy`.*

The provenance of this module is definition/construction (finite toy model).

## Purpose

The subject of this module is a finite occupation-number Fock toy for one matter and one antimatter fermionic mode: four basis states with charges and energies, charge conjugation swapping occupations and reversing charge at fixed number and energy.

## Main results (exact names)

- `fock_basis_spectrum`
- `chargeConj_sq`
- `chargeConj_flips_charge`
- `chargeConj_preserves_number`
- `chargeConj_preserves_energy`
- `energy_nonnegative`
- `one_particle_pair_same_energy_opposite_charge`

## Scope and hypotheses

The scope stated in the header is that this is not a CAR-algebra construction. The parameter ε is an input scale, and no mass is derived. The search terms for this module are Fock space toy, relational charge, charge conjugation, occupation number.

## Citations
- Daniel Toupin (Golden Physics Project) (unknown (version cited, year not given in source)), *Which Way Is Forward? (v18/v19 as cited in module headers)*. It is a GPP manuscript cited in PatiSalamHypercharge.lean and Spin102ChiralRealityCore.lean.
