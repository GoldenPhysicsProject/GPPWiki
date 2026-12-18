# KerrCFTZeroSpin

*Topic: StringTheory. Source: `GppVerify/StringTheory/KerrCFTZeroSpin.lean` at GPPVerify main `29eb87b7d2e2f1931d46c6b279c9b4328ed4726e`. Namespace: `GppKerrCFTZeroSpin`.*

The provenance of this module is falsifier/no-go.

## Purpose

The subject of this module is the Cardy count falsifier at zero spin: cardyEntropy c T = (π²/3)cT with c = 12J vanishes at J = 0 for all T and cannot equal positive A/4G; Schwarzschild and Reissner–Nordström area positivity supply the other side.

## Main results (exact names)

- `cardyEntropy_zero_spin`
- `no_temperature_recovers_area_at_zero_spin`
- `schwarzschild_entropy_pos`
- `reissnerNordstrom_area_pos`
- `not_cardyAllSpins`
- `schwarzschild_counterexample`

## Scope and hypotheses

The module contains the arithmetic of the stated Cardy form at c = 0. The extremal J > 0 case and hidden-CFT existence are explicitly outside the module. This is not a Cardy formula derivation. The search terms for this module are Kerr/CFT, Cardy entropy, zero spin, black hole entropy.

## Citations
- Daniel Toupin (Golden Physics Project) (unknown (version cited, year not given in source)), *Why String Theory Works (v4/v5 as cited in module headers)*. It is a GPP manuscript cited in StringTheory module headers.
