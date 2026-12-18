# UniversalityCouplingFalsifier

*Topic: StringTheory. Source: `GppVerify/StringTheory/UniversalityCouplingFalsifier.lean` at GPPVerify main `29eb87b7d2e2f1931d46c6b279c9b4328ed4726e`. Namespace: `GppUniversalityFalsifier`.*

The provenance of this module is falsifier/no-go.

## Purpose

The subject of this module is a coupling-variation falsifier: in a finite data model encoding the stated universality hypotheses, theories differing only in strong coupling α_s satisfy the hypotheses but have different four-gluon tree amplitudes, refuting universality as written.

## Main results (exact names)

- `gSq_pos`
- `mhv4sq_separates`
- `modelLow_satisfies`
- `modelHigh_satisfies`
- `modelPair_separated`
- `not_universalityAsWritten`

## Scope and hypotheses

The module contains a finite model of hypotheses (a)–(c) as encoded. It refutes the formulation without coupling input and does not refute every possible universality statement. The search terms for this module are universality, celestial CFT, coupling dependence, Parke-Taylor.

## Citations
- Daniel Toupin (Golden Physics Project) (unknown (version cited, year not given in source)), *Why String Theory Works (v4/v5 as cited in module headers)*. It is a GPP manuscript cited in StringTheory module headers.
- S. J. Parke and T. R. Taylor (unknown (not given in source)), *unknown (title not given in source)*. The four-gluon amplitude form is as recorded in UniversalityCouplingFalsifier.lean header.
