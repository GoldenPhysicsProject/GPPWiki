# GPPWiki round-2 simulations

## What was already covered, and what this round adds

The existing simulations in `site/simulations/` already cover the three mechanisms suggested
as examples for this round. The file `disk-shadow.html` covers the disk coordinate
w = s/(1−s) with the shadow reading w ↦ 1/w, the file `prime-window.html` covers the
annihilator visibility rule for the prime lags log 2, log 3, and log 5 in a finite window, and
the file `virasoro-modes.html` covers c = 1 + 12τ² and h = 1/4 + τ² with the shadow τ ↦ −τ.
This round therefore delivers three different mechanisms instead of repeating those pages. Each
new page is a single self-contained HTML file with inline CSS and inline JavaScript, with no
external reference of any kind, so each page works offline exactly as written. Each page is
readable in a dark theme and in a light theme, follows the reader's system preference by
default, and carries a theme switch button. Each control is a slider paired with a numeric
input, each canvas carries a text description for a reader who cannot see it, and every number
drawn on a canvas also appears in a readout table. The gold `#D99A16` is used for lines and
rules only and never for body text. No page animates, so every page is still under a
reduced-motion setting. The pinned GPPVerify commit for every statement below is 29eb87b7.

## The three simulations

### 1. `simulations/shadow-dimension.html` — the shadow involution at general dimension

The page computes shadow_d(Δ) = d − Δ for a real dimension d in the range 0.5 to 4 and a point
Δ = σ + iτ that the reader moves with sliders or by dragging the point on the diagram. The
formulas displayed and computed are shadow_d(Δ) = (d − σ) − iτ, the centre d/2, the identity
Δ + shadow_d(Δ) = d, the pair distance |Δ − shadow_d(Δ)| = 2|Δ − d/2|, and the equivalence
shadow_d(Δ) = conj(Δ) exactly when σ = d/2. The page states in complete sentences the
distinction that the holomorphic shadow map is a half-turn whose only fixed point is the centre
d/2, while the vertical line Re Δ = d/2 is the fixed line of the anti-linear reflection
Δ ↦ d − conj(Δ) and is exactly the locus where the shadow partner is the complex conjugate.
The presets set d = 1 for the s = Δ reading, set d = 2 for the celestial principal-series
axis, and move Δ onto the line σ = d/2. The page claims the coordinate algebra only, and it
states that it proves nothing about conformal field theory, about the zeta function, or about
the identification s = Δ.

Suggested attachment points are the concept article `concepts/shadow-involution-and-disk.html`,
the concept article `concepts/s-equals-delta.html`, and the entries
`gpp-self-dual-shadow`, `gpp-self-dual-shadow-shadow`, `gpp-self-dual-add-shadow`,
`gpp-self-dual-shadow-eq-self-iff`, `gpp-self-dual-shadow-eq-conj-iff`,
`gpp-self-dual-shadow-one-eq-conj-iff`, and
`gpp-conformal-shadow-principal-series-anti-linear-shadow-fixed-iff`. Those slugs were read
from `entries/data/entries.json` at the pinned commit.

### 2. `simulations/prime-sewing-weight.html` — the archimedean density minus a finite prime sum

The page plots three functions of r on the range 0 to 20, each of which the reader can show or
hide. The first function is the archimedean density ρ̄(r) = Re ψ(1/4 + ir/2) − log π, where ψ
is the digamma function, and that definition is taken exactly from the docstring of the entry
`gpp-packet-pairing-rho-bar`. The second function is the finite prime-power cosine sum
P_L(r) = Σ (Λ(n)/√n) cos(r log n), summed over the integers n ≥ 2 with log n < L, where Λ is
the von Mangoldt function and L is the window length chosen by the reader in the range 0 to
3.2. The third function is the difference D_L(r) = ρ̄(r) − P_L(r), drawn in gold. A term at lag
log n is included exactly when log n is less than L, so the first term enters when L passes
log 2 = 0.693147…, the boundary at L equal to log n excludes the term by the displayed
definition, and the presets at L = 0.60, 0.75, 1.20, and 2.40 place the reader before the
first onset, after log 2, after log 3, and at eight included terms respectively. The page also
tabulates every prime power n up to 32 with its lag, its coefficient, and its inclusion status
at the chosen L.

The page states in complete sentences that the finite sum and the difference are defined on the
page with the coefficients exactly as displayed and with no additional factor. The page does
not claim that the difference is the e_corr operator weight, that it satisfies the sewing
identity, or that any limit as L grows has been established, and it states that the operator
weight is a matter for the sewing operator itself. This is the honest form of the suggested
mechanism, because ρ̄ could be stated exactly from the entry data while no entry data supplied
an exact finite-window weight of the form ρ̄ minus a prime sum with a definite factor
convention.

Suggested attachment points are the concept article `concepts/e-corr-and-sewing.html` and the
entries `gpp-packet-pairing-rho-bar`,
`gpp-arithmetic-prime-wave-particle-finite-prime-wave-response-eq`,
`gpp-arithmetic-prime-wave-particle-particle-weight`,
`gpp-e-corr-operator-weight-e-corr-weight-rho-bar`, and
`gpp-e-corr-operator-weight-e-corr-weight-iff-integral-identity`. The page complements the
existing `prime-window.html`, which shows the visibility rule alone, because this page shows
the actual cosine sum and the archimedean density that the terms enter against.

### 3. `simulations/euler-product.html` — the finite Euler product

The page computes the finite Euler product E_k(s) = Π (1 − p_j^(−s))^(−1) over the first k
primes, for s = σ + it with σ in the range 1.05 to 3, t in the range −12 to 12, and k in the
range 1 to 25, so the largest prime included is 97. The expansion p^(−s) = p^(−σ) ·
(cos(t log p) − i sin(t log p)) is displayed and is the form computed. Every partial product is
drawn in the complex plane in the order in which the primes enter, the final partial product is
marked in gold, and the readout gives the product, its modulus, its principal argument, and the
size of the step caused by the last factor. At s = 2 the readout additionally gives the
remaining difference π²/6 − E_k(2) from the classical value ζ(2) = π²/6. The page states that
the infinite product equalling ζ(s) for Re s > 1 is classical background that the page does not
prove, that nothing is computed on or to the left of Re s = 1, that no analytically continued
value is evaluated, and that nothing on the page bears directly on where the zeros of ζ lie.

Suggested attachment points are the concept article `concepts/s-equals-delta.html`, as the
finite-place side of the picture, and the entries
`gpp-arch-euler-finite-euler-product-ne-zero-of-re-pos` and
`fock-gibbs-partition-fn-eq-riemann-zeta`. The page states that those entries are named as
attachment points and that the page asserts neither of their statements.

## Verification

The pure mathematics of each page is fenced between `PURE-BEGIN` and `PURE-END` markers inside
its script, so the exact code the page runs was extracted and executed under Node, and the full
script of each page passed `node --check`. The same quantities were then recomputed
independently with mpmath at thirty digits of precision in the arb virtual environment, and the
two computations agree to about 10^−14, which is the expected double-precision agreement. A
structural check confirmed that every element identifier referenced from JavaScript exists in
its page and that no page contains an external reference.

The shadow checks confirmed that shadow_1(1/2 + 2i) = 1/2 − 2i with the point classified on the
unitary line, that shadow_2(0.25 − i) = 1.75 + i, and that the pair distance equals
2|Δ − d/2| in the tested case. The prime-sum checks confirmed that no term is included at
L = 0.6, that the included terms at L = 0.75, 1.20, and 2.40 are the prime powers [2], [2, 3],
and [2, 3, 4, 5, 7, 8, 9, 11] respectively, and that the strict boundary excludes the n = 2 term
at L exactly equal to log 2. The von Mangoldt values returned for n from 2 to 16 are log 2,
log 3, log 2, log 5, 0, log 7, log 2, log 3, 0, log 11, 0, log 13, 0, 0, and log 2, which is the
correct pattern with Λ(p^k) = log p. The archimedean density values from the page code are
ρ̄(0) = −5.372183419225681, ρ̄(1) = −2.025146193103481, ρ̄(5) = −0.230118218245588, and
ρ̄(20) = 1.157750994844834, and mpmath gives the same values to the digits shown. The finite
sum at L = 1.2 and r = 5 is P = −0.018223003274545 in both computations, giving
D = −0.211895214971042. The digamma values are computed by the recurrence ψ(z + 1) = ψ(z) + 1/z
to shift the argument to real part at least 10, followed by the standard asymptotic expansion,
and the mpmath comparison is the check that this implementation is accurate on the plotted
range.

The Euler checks confirmed that the first twenty-five primes end at 97, that the factor at
p = 2 and s = 2 is exactly 4/3, that E_25(2) = 1.641945196621116 with a remaining difference
π²/6 − E_25(2) = 0.002988870227110, and that E_10(2 + 5i) = 0.849871215934774 + 0.098209303822906i.
Mpmath reproduces both products to the digits shown, and its value ζ(2 + 5i) =
0.850962943624263 + 0.098996946134831i sits beyond the ten-factor product in the expected
direction, which is recorded here as a sanity check on the approach and not as a claim made by
the page.

## Integration notes for the coordinator

No GitHub push was made, and no existing build script was executed. The three files are
complete as standalone pages, and integration consists of copying them into
`site/simulations/`, linking them from the concept articles and entries named above, and adding
them to the simulations index beside the three existing pages. If the site template later wraps
these pages in the shared header and footer, the inline style block should be reconciled with
`simulations.css` at that point, and the scope statements should be carried over without
weakening. The existing simulations README should gain one section per new page in the same
change, including the statement that the prime-sewing page defines its finite sum on the page
and does not identify the truncated difference with the e_corr weight.
