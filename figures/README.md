# GPPWiki figures

Static diagrams, plots, tables, and dependency graphs for the GPPWiki
encyclopedia, generated from the work itself where possible. Every
figure is accurately labelled with its axes, units, source, and pinned
commit, carries alt text and a caption in complete sentences, and
asserts no more than the statement or data it illustrates supports.
There is no decorative stock imagery. Gold `#D99A16` is used for lines
and rules only, and each SVG carries a `<title>` and `<desc>` for
accessibility and a neutral palette that is legible in both the dark
and the light theme.

Static figures remain labelled exact or illustrative, in the manifest
`label` field and in the caption. Interactive simulations are a
separate lane: where a mechanism is genuinely explorable, a simulation
computes the actual mathematics for the reader to explore, and a
simulation is never presented as a proof. No figure in this lane is a
simulation, and the entries schema rejects `kind: "simulation"` so that
the two lanes cannot be confused in the data.

## Regenerating

```sh
cd ~/workspace/gppwiki-build
python3 figures/make_figures.py --copy-to-site
```

The script reads `entries/data/coverage.json` and
`entries/data/entries.json` for the data figures and the pinned commit,
writes `figures/assets/*.svg` and the manifest `figures/figures.json`,
and with `--copy-to-site` copies the SVGs into
`site/assets/figures/`. Output is deterministic and carries no
timestamps, so regeneration at the same pinned commit reproduces the
same files.

## The figures

| id | kind | label | data basis |
|---|---|---|---|
| `disk-coordinate` | diagram | exact coordinate diagram | Coordinate algebra for w = s/(1−s) and s ↦ 1−s, drawn at exact coordinates. The unit circle is the critical line, the interior and exterior are the two half-planes, the origin s = 0 is the centre, and the anti-origin reading s = ∞ (−0) is w = −1. |
| `shadow-involution-strip` | diagram | exact coordinate diagram | Coordinate algebra for s ↦ 1−s at d = 1, drawn at exact coordinates. The fixed line Re s = 1/2 is fixed as a set, with 1/2 + it paired with 1/2 − it. |
| `four-hemispheres-two-spheres` | diagram | illustrative schematic | Schematic exposition of the four-hemispheres picture recorded on 2026-12-18. No Lean module is claimed. |
| `counts-by-topic` | plot | exact data plot | Per-topic module and proved-declaration counts from `entries/data/coverage.json` at the pinned commit, on linear count scales with every bar labelled. |
| `dependency-riemann-hypothesis-of-s-eq-delta` | dependency-graph | exact data graph | The direct dependency records of `GppShadowTheory.riemannHypothesis_of_s_eq_delta` in `entries/data/entries.json` at the pinned commit. Direct dependencies only. |
| `e-corr-constant-weight-ratios` | table | numerical evidence table | Recorded constant-weight falsifier values: ratios 1.976, 1.283, and 0.877 at window lengths L = 0.2, 0.4, and 0.6. Presented as a table, not a plot, so that no trend is implied. Numerical evidence, not a proof. |

## Attaching a figure

The manifest records are in the entries figure schema documented in
`entries/README.md` under "Figures". A figure is attached to an entry,
module, or concept by copying its record into that record's `figures`
list, with `src` pointing at the published asset path
(`assets/figures/<id>.svg` on the site). The generator validates the
record and passes it through; the site renders each figure with its
caption and alt text, and renders a `table` figure's rows as a text
table. The Android app parses the same field defensively and shows the
caption, alt text, and table rows as text until image rendering is
wired to bundled assets.
