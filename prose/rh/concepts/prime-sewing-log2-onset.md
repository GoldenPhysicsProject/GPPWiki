# Prime sewing and the screening onset at log 2

**Provenance:** `gpp-native-novel` (screening-onset / prime-sewing framing) + `falsifier-nogo` (invisible perturbations at lags ≥ log 2) + `classical-transcribed` (η(1) = log 2) + `conjecture-open` (sewing operator construction).

**Aliases / search terms:** log 2 onset, screening onset, prime sewing, first prime lag, η(1) = log 2, Q_spec prime terms


## What it says
Core test functions live in a window of length L < log 2, so their autocorrelations see only lags below log 2. The first prime, 2, sits at lag log 2, outside the window. This is why the annihilator class of e_corr is large: perturbations like cos(vr) for any lag v ≥ log 2 are invisible to every core profile, because the core cannot see that far. Prime information enters exactly at and beyond log 2, so any condition that selects the true sewing weight ρ̄ must use data from that region — the sewing operator's own structure, not regularity of the weight.

The same constant appears as η(1) = log 2, the alternating harmonic series, and in the prime part of the sewing form: Q_spec subtracts Σ 2(Λ(n)/√n)cos(r log n) from ρ̄, a sum whose first term is the prime 2 at lag log 2. On the lattice side, the celestial scattering phase of SL₂(ℤ) splits into an archimedean delay plus a prime delay given by ζ′/ζ, with the prime term arising from the lattice itself.

## Exact status in Lean
The following items are proved: `autocorr_core_lag_ge` (core autocorrelations vanish at lags ≥ log 2) and `cos_mul_annihilator` in `ECorrFinitePacketNoGo`; the sewing form's truncation consistency `Qspec_consistent` (terms with log n > L do not change the form on a window of length L); `tendsto_alternating_harmonic_log_two` (Σ(−1)ᵏ/(k+1) = log 2) in `AlternatingHarmonicLog2`; the archimedean/prime delay split `lattice_delay_split` and `prime_delay_abel` in `LatticeShadowPrimeDelay`. The following item remains open: the sewing operator construction that would make the prime terms derived rather than adjoined (see [e_corr](e-corr-sewing-identity.md)).

## Key Lean names
- `GppECorrFinitePacketNoGo.autocorr_core_lag_ge`, `.cos_mul_annihilator`
- `GppSewingFormSpec.Qspec_consistent`, `.wN`
- `GppAlternatingHarmonic.tendsto_alternating_harmonic_log_two`
- `GppLatticeShadow.lattice_delay_split`, `.prime_delay_abel`, `.lamLog_split`


## Citations

- Daniel Toupin (2026), *s = Δ: The Riemann CFT*. Its relation to this article is prime sewing in the s = Δ programme. Unpublished GPP preprint (v12 at 2026-12-16 record); arXiv/DOI unknown — audit flag.

## Reading path
[e_corr sewing identity](e-corr-sewing-identity.md) → modules `ECorrFinitePacketNoGo`, `SewingFormSpec`, `LatticeShadowPrimeDelay`, `AlternatingHarmonicLog2`.


---
*Source pinned: GPPVerify `main` at `29eb87b7d2e2f1931d46c6b279c9b4328ed4726e` (fetched via GitHub API, 2026-12-18). Lean names verified against that tree.*
