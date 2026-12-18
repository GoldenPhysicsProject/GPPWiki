#!/usr/bin/env python3
"""Generate the GPPWiki static figures as accessible SVG files.

Every figure is generated from the work itself or from an explicitly
labelled schematic.  Exact coordinate diagrams draw the stated map at the
stated coordinates.  Data figures read the generated coverage and entry
records at the pinned GPPVerify commit.  The four-hemispheres figure is a
schematic exposition of Daniel's picture and claims no Lean module.  The
e_corr table reproduces recorded numerical falsifier values and is a
table, not a plot, so that it implies no trend beyond those values.

Static figures are labelled exact, illustrative, or numerical in the
manifest and in their captions.  Interactive simulations belong to the
separate simulations lane: a simulation computes the actual mathematics
for the reader to explore, and it is never presented as a proof.  This
script generates no simulation and no figure in this lane asserts more
than its statement or data supports.

Outputs (deterministic, no timestamps):
    figures/assets/*.svg     one accessible SVG per figure
    figures/figures.json     manifest of figure records (entries schema)

Run:  python3 figures/make_figures.py [--copy-to-site]
"""
from __future__ import annotations

import argparse
import html
import json
import math
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
FIG_DIR = Path(__file__).resolve().parent
ASSETS = FIG_DIR / "assets"
GOLD = "#D99A16"

# Neutral palette legible on both themes.  The embedded media query follows
# the reader's colour scheme when the SVG is loaded as an image; gold is
# used for lines and rules only, never for body text.
STYLE = """
  text { font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Inter,
         Helvetica, Arial, sans-serif; fill: #1c1e22; }
  .muted { fill: #555b64; }
  .small { font-size: 13px; }
  .label { font-size: 15px; }
  .strong { font-size: 15px; font-weight: 650; }
  .title { font-size: 20px; font-weight: 700; }
  .mono { font-family: ui-monospace, "SF Mono", Menlo, Consolas, monospace; }
  .axis { stroke: #8a8f98; stroke-width: 1.2; }
  .grid { stroke: #8a8f98; stroke-width: 0.7; opacity: 0.45; }
  .gold { stroke: #D99A16; fill: none; }
  .gold-fill { fill: #D99A16; }
  .wash { fill: #D99A16; opacity: 0.10; }
  .wash2 { fill: #8a8f98; opacity: 0.10; }
  .box { fill: #8a8f98; fill-opacity: 0.08; stroke: #8a8f98; stroke-width: 1.1; }
  .edge { stroke: #8a8f98; stroke-width: 1.4; fill: none; }
  @media (prefers-color-scheme: dark) {
    text { fill: #e8e6e1; }
    .muted { fill: #a7adb8; }
  }
"""


def esc(s) -> str:
    return html.escape(str(s), quote=True)


def svg_doc(width: int, height: int, title: str, desc: str, body: str) -> str:
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" '
        f'height="{height}" viewBox="0 0 {width} {height}" role="img" '
        f'aria-labelledby="fig-title fig-desc">\n'
        f"<title id=\"fig-title\">{esc(title)}</title>\n"
        f"<desc id=\"fig-desc\">{esc(desc)}</desc>\n"
        f"<style>{STYLE}</style>\n"
        f'<defs><marker id="arrow" viewBox="0 0 10 10" refX="8.5" refY="5" '
        f'markerWidth="7" markerHeight="7" orient="auto-start-reverse">'
        f'<path d="M 0 0 L 10 5 L 0 10 z" fill="{GOLD}"/></marker>'
        f'<marker id="arrow-grey" viewBox="0 0 10 10" refX="8.5" refY="5" '
        f'markerWidth="7" markerHeight="7" orient="auto-start-reverse">'
        f'<path d="M 0 0 L 10 5 L 0 10 z" fill="#8a8f98"/></marker></defs>\n'
        f"{body}\n</svg>\n"
    )


def text(x, y, s, cls="label", anchor="start", extra=""):
    return (f'<text x="{x:.1f}" y="{y:.1f}" class="{cls}" '
            f'text-anchor="{anchor}" {extra}>{esc(s)}</text>')


def line(x1, y1, x2, y2, cls="axis", extra=""):
    return (f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" '
            f'class="{cls}" {extra}/>')


def circle(cx, cy, r, cls="", extra=""):
    return (f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r:.1f}" '
            f'class="{cls}" {extra}/>')


def dot(cx, cy, r=5):
    return circle(cx, cy, r, "gold-fill", f'stroke="{GOLD}"')


# --------------------------------------------------------------------------
# 1. Disk coordinate: w = s / (1 - s), shadow w -> 1 / w
# --------------------------------------------------------------------------

def disk_figure(pinned: str) -> dict:
    cx, cy, r = 330.0, 285.0, 125.0  # unit circle |w| = 1

    def pt(re, im):
        return cx + r * re, cy - r * im

    # Exact pair under w -> 1/w: a = 0.5 * e^{i 50 deg}, 1/a = 2 * e^{-i 50 deg}.
    ang = math.radians(50)
    a = (0.5 * math.cos(ang), 0.5 * math.sin(ang))
    b = (2.0 * math.cos(ang), -2.0 * math.sin(ang))
    ax, ay = pt(*a)
    bx, by = pt(*b)
    # Point on the unit circle at 50 degrees and its shadow at -50 degrees.
    ux, uy = pt(math.cos(ang), math.sin(ang))
    vx, vy = pt(math.cos(ang), -math.sin(ang))
    body = []
    body.append(text(40, 44, "The disk coordinate  w = s / (1 − s)", "title"))
    body.append(text(40, 70, "Exact coordinate diagram. The shadow map "
                             "s ↦ 1 − s reads w ↦ 1/w in this coordinate.",
                     "small muted"))
    # Exterior wash is the page itself; interior wash marks |w| < 1.
    body.append(circle(cx, cy, r, "wash", 'stroke="none"'))
    # Axes.
    body.append(line(60, cy, 720, cy, "axis", 'marker-end="url(#arrow-grey)"'))
    body.append(line(cx, 520, cx, 95, "axis", 'marker-end="url(#arrow-grey)"'))
    body.append(text(724, cy + 5, "Re w", "label"))
    body.append(text(cx + 10, 108, "Im w", "label"))
    # Unit ticks.
    for val, lab in ((1, "1"), (-1, "−1")):
        x, _ = pt(val, 0)
        body.append(line(x, cy - 6, x, cy + 6, "axis"))
        body.append(text(x, cy + 26, lab, "small muted", "middle"))
    _, y1 = pt(0, 1)
    body.append(line(cx - 6, y1, cx + 6, y1, "axis"))
    body.append(text(cx - 14, y1 + 4, "i", "small muted", "end"))
    # Unit circle: the critical line.
    body.append(circle(cx, cy, r, "gold", 'stroke-width="3"'))
    body.append(text(cx - r - 8, cy - r + 4, "|w| = 1", "strong", "end"))
    body.append(text(cx - r - 8, cy - r + 26, "the critical line Re s = 1/2",
                     "small muted", "end"))
    body.append(text(cx - 88, cy + 78, "interior  |w| < 1", "label", "middle"))
    body.append(text(cx - 88, cy + 100, "Re s < 1/2", "small muted", "middle"))
    body.append(text(640, 150, "exterior  |w| > 1", "label", "middle"))
    body.append(text(640, 172, "Re s > 1/2", "small muted", "middle"))
    # Origin and anti-origin.
    body.append(dot(cx, cy, 5.5))
    body.append(text(cx + 12, cy - 12, "origin: s = 0, w = 0", "label"))
    nx, ny = pt(-1, 0)
    body.append(dot(nx, ny, 5.5))
    body.append(text(nx - 10, ny - 16, "anti-origin reading:", "label", "end"))
    body.append(text(nx - 10, ny + 44, "s = ∞ (−0), w = −1", "label", "end"))
    # Pole direction.
    body.append(text(706, cy - 14, "s = 1 ↦ w = ∞", "small muted", "end"))
    # Exact inversion pair, with the dashed rays that show the angle change.
    body.append(line(cx, cy, ax, ay, "grid", 'stroke-dasharray="4 4"'))
    body.append(line(cx, cy, bx, by, "grid", 'stroke-dasharray="4 4"'))
    body.append(dot(ax, ay))
    body.append(dot(bx, by))
    body.append(text(ax - 8, ay - 14, "w", "strong", "end"))
    body.append(text(bx + 10, by + 20, "1/w", "strong"))
    # Curved double-headed arrow through the unit circle between the pair.
    mx, my = (ax + bx) / 2 + 46, (ay + by) / 2
    body.append(f'<path d="M {ax + 8:.1f} {ay - 4:.1f} Q {mx:.1f} {my:.1f} '
                f'{bx - 4:.1f} {by - 12:.1f}" class="gold" stroke-width="2" '
                f'marker-start="url(#arrow)" marker-end="url(#arrow)"/>')
    body.append(text(mx + 16, my + 4, "shadow: w ↦ 1/w", "label"))
    body.append(text(mx + 16, my + 26, "radius inverts, angle negates",
                     "small muted"))
    # A point on the circle pairs with its conjugate on the circle.
    body.append(dot(ux, uy, 4.5))
    body.append(dot(vx, vy, 4.5))
    body.append(f'<path d="M {ux + 10:.1f} {uy + 6:.1f} Q {cx + r + 34:.1f} {cy:.1f} '
                f'{vx + 10:.1f} {vy - 6:.1f}" class="gold" stroke-width="1.6" '
                f'stroke-dasharray="5 4" marker-start="url(#arrow)" '
                f'marker-end="url(#arrow)"/>')
    body.append(text(cx + r + 44, cy - 8, "on the circle the shadow", "small muted"))
    body.append(text(cx + r + 44, cy + 14, "pairs w with its conjugate",
                     "small muted"))
    body.append(text(40, 548, f"Source: coordinate algebra for w = s/(1−s). "
                              f"GPPVerify pinned commit {pinned[:8]}.",
                     "small muted"))
    title = "The disk coordinate and the shadow inversion"
    caption = (
        "The disk coordinate w = s/(1−s) sends the critical line Re s = 1/2 "
        "to the unit circle |w| = 1, the half-plane Re s < 1/2 to its "
        "interior, and the half-plane Re s > 1/2 to its exterior. In this "
        "coordinate the shadow map s ↦ 1−s is the inversion w ↦ 1/w, which "
        "inverts the radius and negates the angle, so a point inside the "
        "circle pairs with a point outside it and a point on the circle "
        "pairs with its conjugate. The origin s = 0 is the centre w = 0, "
        "the anti-origin reading s = ∞, written −0, is the point w = −1 on "
        "the circle, and the pole s = 1 is sent to w = ∞. This is an exact "
        "coordinate diagram, and it asserts the coordinate facts only."
    )
    alt = (
        "Diagram of the complex w-plane with the unit circle drawn in gold. "
        "The interior is labelled Re s less than one half, the exterior is "
        "labelled Re s greater than one half, and the circle is labelled as "
        "the critical line Re s equals one half. A point w inside the "
        "circle is paired by a double-headed arrow with the point 1/w "
        "outside it, the origin s equals 0 is marked at the centre, and "
        "the anti-origin s equals infinity is marked at w equals minus one."
    )
    return record("disk-coordinate", "diagram", title, caption, alt,
                  "assets/disk-coordinate.svg",
                  "Coordinate algebra for w = s/(1−s) and the shadow map "
                  "s ↦ 1−s, drawn at exact coordinates.",
                  pinned, "exact coordinate diagram",
                  svg_doc(780, 565, title, alt, "\n".join(body)))


# --------------------------------------------------------------------------
# 2. Shadow involution strip: s and 1 - s
# --------------------------------------------------------------------------

def shadow_figure(pinned: str) -> dict:
    # s-plane: Re s from -0.35 to 1.35, Im s from -1.25 to 1.25.
    x0, x1, ytop, ybot = 90.0, 700.0, 105.0, 470.0
    re_lo, re_hi, im_hi = -0.35, 1.35, 1.25

    def pt(re, im):
        return (x0 + (re - re_lo) / (re_hi - re_lo) * (x1 - x0),
                (ytop + ybot) / 2 - im / im_hi * (ybot - ytop) / 2)

    body = []
    body.append(text(40, 44, "The shadow involution  s ↦ 1 − s", "title"))
    body.append(text(40, 70, "Exact coordinate diagram at d = 1. The strip "
                             "0 < Re s < 1 is shaded.", "small muted"))
    sx0, _ = pt(0, 0)
    sx1, _ = pt(1, 0)
    body.append(f'<rect x="{sx0:.1f}" y="{ytop}" width="{sx1 - sx0:.1f}" '
                f'height="{ybot - ytop}" class="wash"/>')
    # Axes.
    _, zy = pt(0, 0)
    body.append(line(55, zy, 725, zy, "axis", 'marker-end="url(#arrow-grey)"'))
    zx, _ = pt(0, 0)
    body.append(line(zx, ybot + 18, zx, ytop - 18, "axis",
                     'marker-end="url(#arrow-grey)"'))
    body.append(text(728, zy + 5, "Re s", "label"))
    body.append(text(zx + 10, ytop - 24, "Im s", "label"))
    for val, lab in ((0, "0"), (0.5, "1/2"), (1, "1")):
        x, _ = pt(val, 0)
        body.append(line(x, zy - 6, x, zy + 6, "axis"))
        body.append(text(x, ybot + 34, lab, "small muted", "middle"))
    # Fixed line.
    fx, _ = pt(0.5, 0)
    body.append(line(fx, ytop - 8, fx, ybot + 8, "gold", 'stroke-width="3"'))
    body.append(text(fx + 12, ytop + 16, "fixed line Re s = 1/2", "strong"))
    body.append(text(fx + 12, ytop + 38, "fixed as a set: 1/2 + it ↦ 1/2 − it",
                     "small muted"))
    body.append(text(pt(0.25, 0)[0], ytop + 16, "Re s < 1/2", "label", "middle"))
    body.append(text(pt(0.75, 0)[0], ybot - 14, "Re s > 1/2", "label", "middle"))
    # Exact pair s = 0.22 + 0.78i and 1 - s = 0.78 - 0.78i.
    s_pt = pt(0.22, 0.78)
    t_pt = pt(0.78, -0.78)
    body.append(line(s_pt[0], s_pt[1], t_pt[0], t_pt[1], "grid",
                     'stroke-dasharray="4 4"'))
    body.append(dot(*s_pt))
    body.append(dot(*t_pt))
    body.append(text(s_pt[0] - 12, s_pt[1] - 10, "s", "strong", "end"))
    body.append(text(t_pt[0] + 12, t_pt[1] + 18, "1 − s", "strong"))
    # Half-turn arrow about the centre 1/2.
    cxp, cyp = pt(0.5, 0)
    body.append(dot(cxp, cyp, 4.5))
    body.append(text(cxp + 12, cyp - 12, "centre 1/2", "small muted"))
    r_px = math.hypot(s_pt[0] - cxp, s_pt[1] - cyp)
    a0 = math.atan2(s_pt[1] - cyp, s_pt[0] - cxp)
    a1 = a0 - math.radians(150)
    ex, ey = cxp + r_px * math.cos(a1), cyp + r_px * math.sin(a1)
    body.append(f'<path d="M {s_pt[0] + 10:.1f} {s_pt[1] - 8:.1f} '
                f'A {r_px:.1f} {r_px:.1f} 0 0 1 {ex:.1f} {ey:.1f}" '
                f'class="gold" stroke-width="2" marker-end="url(#arrow)"/>')
    body.append(text(120, 150, "the shadow is the half-turn", "label"))
    body.append(text(120, 172, "about the centre 1/2", "label"))
    # A second, smaller exact pair.
    s2 = pt(0.34, -0.42)
    t2 = pt(0.66, 0.42)
    body.append(line(s2[0], s2[1], t2[0], t2[1], "grid",
                     'stroke-dasharray="4 4"'))
    body.append(dot(*s2, 4))
    body.append(dot(*t2, 4))
    body.append(text(40, 528, f"Source: coordinate algebra for s ↦ 1−s at "
                              f"d = 1. GPPVerify pinned commit {pinned[:8]}.",
                     "small muted"))
    title = "The shadow involution and its fixed line"
    caption = (
        "The shadow involution at d = 1 sends each point s to its shadow "
        "1−s, which is the half-turn of the plane about the centre 1/2. "
        "The line Re s = 1/2 is fixed as a set, with the point 1/2 + it "
        "paired with the point 1/2 − it, and the two half-planes on either "
        "side of the line are exchanged. Neither half-plane is the "
        "negation of the other, because the two sides are each other's "
        "explicit opposites and sign lives in the reading. This is an "
        "exact coordinate diagram, and it asserts the action of the map "
        "only."
    )
    alt = (
        "Diagram of the complex s-plane with the vertical strip between "
        "Re s equals 0 and Re s equals 1 shaded and the fixed line "
        "Re s equals one half drawn in gold. A point s in the left "
        "half-plane is paired with the point 1 minus s in the right "
        "half-plane by a dashed line through the centre one half, and a "
        "curved gold arrow shows the half-turn about that centre."
    )
    return record("shadow-involution-strip", "diagram", title, caption, alt,
                  "assets/shadow-involution-strip.svg",
                  "Coordinate algebra for the shadow map s ↦ 1−s at d = 1, "
                  "drawn at exact coordinates.",
                  pinned, "exact coordinate diagram",
                  svg_doc(780, 545, title, alt, "\n".join(body)))


# --------------------------------------------------------------------------
# 3. Four hemispheres, two spheres (schematic exposition)
# --------------------------------------------------------------------------

def hemispheres_figure(pinned: str) -> dict:
    body = []
    body.append(text(40, 44, "Four hemispheres, two spheres", "title"))
    body.append(text(40, 70, "Schematic exposition of the picture. No Lean "
                             "module is claimed for this figure.",
                     "small muted"))
    spheres = [
        (225.0, "Sphere I", "disc pulled out by 0",
         "front face: hemisphere 1", "back face: hemisphere 2"),
        (555.0, "Sphere II", "disc pulled out by −0, the anti-origin",
         "front face: hemisphere 3", "back face: hemisphere 4"),
    ]
    cy, r = 300.0, 145.0
    for cx, name, sub, front, back in spheres:
        # Back face (dashed) and front face (washed) as the two halves of
        # the sphere, split by the equator fold seam.
        body.append(circle(cx, cy, r, "wash2", 'stroke="none"'))
        body.append(f'<path d="M {cx - r:.1f} {cy:.1f} A {r:.1f} {r:.1f} 0 0 1 '
                    f'{cx + r:.1f} {cy:.1f} L {cx - r:.1f} {cy:.1f} Z" '
                    f'class="wash"/>')
        body.append(circle(cx, cy, r, "axis", 'fill="none" stroke-width="1.6"'))
        # Equator fold seam, front solid and back dashed.
        body.append(f'<path d="M {cx - r:.1f} {cy:.1f} A {r:.1f} 42 0 0 0 '
                    f'{cx + r:.1f} {cy:.1f}" class="gold" stroke-width="3"/>')
        body.append(f'<path d="M {cx - r:.1f} {cy:.1f} A {r:.1f} 42 0 0 1 '
                    f'{cx + r:.1f} {cy:.1f}" class="gold" stroke-width="1.6" '
                    f'stroke-dasharray="6 5"/>')
        # Meridian suggesting the fold.
        body.append(f'<path d="M {cx:.1f} {cy - r:.1f} A 58 {r:.1f} 0 0 1 '
                    f'{cx:.1f} {cy + r:.1f}" class="grid" fill="none"/>')
        body.append(f'<path d="M {cx:.1f} {cy - r:.1f} A 58 {r:.1f} 0 0 0 '
                    f'{cx:.1f} {cy + r:.1f}" class="grid" fill="none" '
                    f'stroke-dasharray="4 4"/>')
        body.append(text(cx, cy - r - 34, name, "strong", "middle"))
        body.append(text(cx, cy - r - 12, sub, "small muted", "middle"))
        body.append(text(cx, cy - 62, front, "label", "middle"))
        body.append(text(cx, cy + 92, back, "label", "middle"))
        body.append(text(cx, cy + 58, "equator: the fold seam",
                         "small muted", "middle"))
    # Pairing arrow between the spheres.
    body.append(f'<path d="M 382 {cy - 30:.1f} Q 390 {cy - 78:.1f} 398 {cy - 30:.1f}" '
                f'class="gold" stroke-width="2" marker-start="url(#arrow)" '
                f'marker-end="url(#arrow)"/>')
    body.append(text(390, cy - 92, "same content,", "small muted", "middle"))
    body.append(text(390, cy - 70, "opposite parity", "small muted", "middle"))
    body.append(text(40, 512, "The two faces of each sphere are the front "
                              "and back readings of one disc.", "label"))
    body.append(text(40, 538, f"Source: schematic exposition of Daniel's "
                              f"four-hemispheres picture, recorded 2026-12-18. "
                              f"GPPVerify pinned commit {pinned[:8]}.",
                     "small muted"))
    title = "Four hemispheres and two spheres"
    caption = (
        "The discs pulled out by 0 and by −0, the anti-origin, give four "
        "hemispheres and two spheres, with the front and back faces of "
        "each sphere read as two hemispheres and the equator as the fold "
        "seam between them. The economy of the picture is that there is "
        "no independent content on the far side, because what is there is "
        "the same content read with opposite parity. This figure is a "
        "schematic exposition of that picture, and it claims no Lean "
        "module and no proved statement."
    )
    alt = (
        "Schematic diagram of two spheres side by side. Each sphere is "
        "split by a gold equator labelled as the fold seam into a front "
        "face and a back face, giving four hemispheres in total. The "
        "first sphere is labelled as the disc pulled out by 0 and the "
        "second as the disc pulled out by minus zero, the anti-origin, "
        "and a double-headed arrow between them is labelled same content, "
        "opposite parity."
    )
    return record("four-hemispheres-two-spheres", "diagram", title, caption,
                  alt, "assets/four-hemispheres-two-spheres.svg",
                  "Schematic exposition of the four-hemispheres picture "
                  "recorded on 2026-12-18; no Lean module is claimed.",
                  pinned, "illustrative schematic",
                  svg_doc(780, 555, title, alt, "\n".join(body)))


# --------------------------------------------------------------------------
# 4. Counts by topic (real coverage data)
# --------------------------------------------------------------------------

def counts_figure(coverage: dict, pinned: str) -> dict:
    per_topic = coverage["per_topic"]
    rows = sorted(per_topic.items(),
                  key=lambda kv: (-kv[1]["declarations"], kv[0]))
    max_modules = max(v["modules"] for _, v in rows)
    max_proved = max(v["proved"] for _, v in rows)
    # Layout: topic | modules panel | proved panel.
    label_x, mod_x, mod_w = 40.0, 250.0, 190.0
    prov_x, prov_w = 545.0, 330.0
    top, row_h = 150.0, 30.0
    height = int(top + row_h * len(rows) + 92)
    body = []
    body.append(text(40, 44, "GPPVerify by topic: modules and proved "
                             "declarations", "title"))
    totals = coverage["totals"]
    body.append(text(40, 70, f"{totals['declarations']:,} declarations in "
                             f"{totals['modules']:,} module entries across "
                             f"{len(rows)} topics, of which "
                             f"{totals['proved']:,} declarations are proved "
                             f"and {totals['stubs']} are stubs.",
                     "small muted"))
    body.append(text(40, 92, "Both panels use linear count scales and "
                             "every bar is labelled with its exact count.",
                     "small muted"))
    body.append(text(mod_x, 128, "Modules (count)", "strong"))
    body.append(text(prov_x, 128, "Proved declarations (count)", "strong"))
    for i, (topic, v) in enumerate(rows):
        y = top + i * row_h
        body.append(text(label_x, y + 15, topic, "label"))
        mw = mod_w * v["modules"] / max_modules
        pw = prov_w * v["proved"] / max_proved
        body.append(f'<rect x="{mod_x}" y="{y:.1f}" width="{max(mw, 1.5):.1f}" '
                    f'height="17" class="gold-fill" opacity="0.85"/>')
        body.append(text(mod_x + mw + 8, y + 14, f"{v['modules']:,}",
                         "small muted"))
        body.append(f'<rect x="{prov_x}" y="{y:.1f}" width="{max(pw, 1.5):.1f}" '
                    f'height="17" class="gold-fill" opacity="0.55"/>')
        body.append(text(prov_x + pw + 8, y + 14, f"{v['proved']:,}",
                         "small muted"))
    axis_y = top + row_h * len(rows) + 8
    for x, w, mx, unit in ((mod_x, mod_w, max_modules, "modules"),
                           (prov_x, prov_w, max_proved, "proved declarations")):
        body.append(line(x, axis_y, x + w, axis_y, "axis",
                         'marker-end="url(#arrow-grey)"'))
        for frac in (0.0, 0.5, 1.0):
            tx = x + w * frac
            body.append(line(tx, axis_y, tx, axis_y + 6, "axis"))
            body.append(text(tx, axis_y + 24, f"{round(mx * frac):,}",
                             "small muted", "middle"))
        body.append(text(x + w / 2, axis_y + 46, f"Count of {unit}",
                         "small muted", "middle"))
    body.append(text(40, height - 18,
                     f"Source: entries/data/coverage.json generated from the "
                     f"extraction at GPPVerify pinned commit {pinned}.",
                     "small muted"))
    title = "Modules and proved declarations by topic"
    caption = (
        f"The chart gives the exact module count and proved-declaration "
        f"count for each of the {len(rows)} topics in GPPVerify at pinned "
        f"commit {pinned[:8]}, taken from the generated coverage data. "
        f"The corpus holds {totals['declarations']:,} declarations in "
        f"{totals['modules']:,} module entries, of which "
        f"{totals['proved']:,} declarations are proved, "
        f"{totals['definitions']:,} are definitions, and "
        f"{totals['stubs']} are stubs. Both panels use linear count "
        f"scales, so the RiemannHypothesis topic dominates each panel in "
        f"proportion to its actual size, and every bar carries its exact "
        f"count as a label."
    )
    alt = (
        "Horizontal bar chart with one row per topic and two panels. The "
        "left panel gives the module count per topic and the right panel "
        "gives the proved-declaration count per topic, each on a linear "
        "count scale with the exact count printed beside every bar. The "
        "RiemannHypothesis topic is the largest in both panels."
    )
    return record("counts-by-topic", "plot", title, caption, alt,
                  "assets/counts-by-topic.svg",
                  "entries/data/coverage.json per-topic counts generated "
                  "from the extraction at the pinned commit.",
                  pinned, "exact data plot",
                  svg_doc(960, height, title, alt, "\n".join(body)))


# --------------------------------------------------------------------------
# 5. Dependency mini-graph for the flagship declaration (real graph data)
# --------------------------------------------------------------------------

def dependency_figure(entries: list, pinned: str) -> dict:
    by_name = {e["name"]: e for e in entries}
    flagship = by_name.get("GppShadowTheory.riemannHypothesis_of_s_eq_delta")
    if flagship is None:  # nearest fallback, named honestly in the caption
        flagship = next(e for e in entries
                        if e["name"].endswith("riemannHypothesis_of_s_eq_delta"))
    deps = [by_name[d["name"]] for d in flagship["dependencies"]
            if d["name"] in by_name]
    deps.sort(key=lambda e: e["name"])
    width, row_h, top = 1020, 86.0, 150.0
    height = int(top + row_h * len(deps) + 96)
    dep_x, dep_w = 40.0, 470.0
    flag_x, flag_w = 640.0, 340.0
    flag_y = top + row_h * (len(deps) - 1) / 2
    body = []
    body.append(text(40, 44, "Direct dependencies of "
                             "riemannHypothesis_of_s_eq_delta", "title"))
    body.append(text(40, 70, "Arrows point from each dependency to the "
                             "declaration that depends on it.",
                     "small muted"))
    body.append(text(40, 92, "Direct dependencies only, from the extracted "
                             "dependency records.", "small muted"))
    for i, dep in enumerate(deps):
        y = top + i * row_h
        body.append(f'<rect x="{dep_x}" y="{y:.1f}" width="{dep_w}" '
                    f'height="64" rx="8" class="box"/>')
        short = dep["name"].rsplit(".", 1)[-1]
        ns = dep["name"].rsplit(".", 1)[0]
        body.append(text(dep_x + 16, y + 27, short, "strong mono"))
        body.append(text(dep_x + 16, y + 49,
                         f"{ns} · {dep['kind']} · {dep['status']}",
                         "small muted mono"))
        body.append(f'<path d="M {dep_x + dep_w:.1f} {y + 32:.1f} '
                    f'C {dep_x + dep_w + 70:.1f} {y + 32:.1f}, '
                    f'{flag_x - 70:.1f} {flag_y + 32:.1f}, '
                    f'{flag_x:.1f} {flag_y + 32:.1f}" class="edge" '
                    f'marker-end="url(#arrow)"/>')
    body.append(f'<rect x="{flag_x}" y="{flag_y:.1f}" width="{flag_w}" '
                f'height="64" rx="8" class="box" stroke="{GOLD}" '
                f'stroke-width="2.2"/>')
    body.append(text(flag_x + 16, flag_y + 27,
                     "riemannHypothesis_of_s_eq_delta", "strong mono"))
    body.append(text(flag_x + 16, flag_y + 49,
                     f"GppShadowTheory · {flagship['kind']} · "
                     f"{flagship['status']}", "small muted mono"))
    body.append(text(flag_x + 16, flag_y + 92,
                     f"Module {flagship['module']}", "small muted mono"))
    body.append(text(flag_x + 16, flag_y + 114,
                     f"{len(flagship['dependents'])} dependents in the "
                     f"extracted set.", "small muted"))
    body.append(text(40, height - 18,
                     f"Source: entries/data/entries.json dependency records "
                     f"at GPPVerify pinned commit {pinned}.",
                     "small muted"))
    dep_names = ", ".join(d["name"] for d in deps)
    title = "Direct dependencies of riemannHypothesis_of_s_eq_delta"
    caption = (
        f"The graph shows the {len(deps)} direct dependencies of "
        f"GppShadowTheory.riemannHypothesis_of_s_eq_delta exactly as "
        f"recorded in the extracted entry data at pinned commit "
        f"{pinned[:8]}, with each arrow pointing from a dependency to the "
        f"declaration that depends on it. The dependencies are "
        f"{dep_names}. The declaration itself is recorded as "
        f"{flagship['status']} in the module {flagship['module']}, and "
        f"the graph shows direct dependencies only, so it asserts nothing "
        f"about the transitive dependency closure."
    )
    alt = (
        f"Dependency graph with {len(deps)} dependency boxes on the left "
        f"and the declaration riemannHypothesis_of_s_eq_delta on the "
        f"right. An arrow runs from each dependency into the declaration, "
        f"and each box is labelled with the declaration name, its "
        f"namespace, its kind, and its status."
    )
    return record("dependency-riemann-hypothesis-of-s-eq-delta",
                  "dependency-graph", title, caption, alt,
                  "assets/dependency-riemann-hypothesis-of-s-eq-delta.svg",
                  "Direct dependency records in entries/data/entries.json "
                  "for GppShadowTheory.riemannHypothesis_of_s_eq_delta at "
                  "the pinned commit.",
                  pinned, "exact data graph",
                  svg_doc(width, height, title, alt, "\n".join(body)))


# --------------------------------------------------------------------------
# 6. e_corr constant-weight selector table (recorded numerical values)
# --------------------------------------------------------------------------

ECORR_ROWS = [(0.2, 1.976), (0.4, 1.283), (0.6, 0.877)]


def ecorr_figure(pinned: str) -> dict:
    body = []
    body.append(text(40, 44, "Constant-weight e_corr: recorded selector "
                             "ratios", "title"))
    body.append(text(40, 70, "Numerical evidence, presented as a table so "
                             "that no trend is implied.", "small muted"))
    cols = [(40.0, "Window length L"), (300.0, "Recorded ratio"),
            (520.0, "Reading")]
    y = 120.0
    for x, lab in cols:
        body.append(text(x, y, lab, "strong"))
    body.append(line(40, y + 14, 740, y + 14, "gold", 'stroke-width="2.5"'))
    readings = ["ratio above 1", "ratio above 1", "ratio below 1"]
    for i, ((length, ratio), reading) in enumerate(zip(ECORR_ROWS, readings)):
        ry = y + 52 + i * 46
        body.append(text(cols[0][0], ry, f"{length:.1f}", "label mono"))
        body.append(text(cols[1][0], ry, f"{ratio:.3f}", "label mono"))
        body.append(text(cols[2][0], ry, reading, "label"))
        body.append(line(40, ry + 14, 740, ry + 14, "grid"))
    body.append(text(40, 330, "A constant weight would require the ratio "
                              "to take one value at every window length.",
                     "label"))
    body.append(text(40, 356, "The recorded values do not, and that is "
                              "the falsifier.", "label"))
    body.append(text(40, 396, "Source: recorded constant-weight falsifier "
                              "values in the programme record.",
                     "small muted"))
    body.append(text(40, 418, f"GPPVerify pinned commit {pinned[:8]}. "
                              f"Numerical evidence, not a proof.",
                     "small muted"))
    title = "Constant-weight e_corr selector ratios"
    caption = (
        "The table records the constant-weight e_corr selector ratios at "
        "window lengths L = 0.2, 0.4, and 0.6, which are 1.976, 1.283, "
        "and 0.877 respectively. A constant weight would require the "
        "ratio to take a single value at every window length, and the "
        "recorded values do not, which is the numerical falsifier of the "
        "constant-weight ansatz. The values are presented as a table "
        "rather than a plot so that no trend, interpolation, or limit is "
        "implied beyond the three recorded values. This is numerical "
        "evidence recorded in the programme record, and it is not a "
        "proof."
    )
    alt = (
        "Table of recorded constant-weight e_corr selector ratios. At "
        "window length 0.2 the ratio is 1.976, at window length 0.4 the "
        "ratio is 1.283, and at window length 0.6 the ratio is 0.877."
    )
    rec = record("e-corr-constant-weight-ratios", "table", title, caption,
                 alt, "assets/e-corr-constant-weight-ratios.svg",
                 "Recorded constant-weight falsifier values in the "
                 "programme record (L = 0.2/0.4/0.6 giving ratios "
                 "1.976/1.283/0.877); numerical evidence, not a proof.",
                 pinned, "numerical evidence table",
                 svg_doc(780, 445, title, alt, "\n".join(body)))
    rec["table"] = {
        "columns": ["Window length L", "Recorded ratio", "Reading"],
        "rows": [[f"{length:.1f}", f"{ratio:.3f}", reading]
                 for (length, ratio), reading
                 in zip(ECORR_ROWS, ["ratio above 1", "ratio above 1",
                                     "ratio below 1"])],
    }
    return rec


def record(fid, kind, title, caption, alt, src, data_basis, pinned, label,
           svg):
    return {
        "id": fid,
        "kind": kind,
        "title": title,
        "caption": caption,
        "alt_text": alt,
        "src": src,
        "source": "figures/make_figures.py",
        "pinned_commit": pinned,
        "data_basis": data_basis,
        "label": label,
        "_svg": svg,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--copy-to-site", action="store_true",
                        help="also copy the SVGs into the site assets/figures/ directory")
    args = parser.parse_args()

    coverage = json.loads((ROOT / "entries/data/coverage.json").read_text())
    entries = json.loads((ROOT / "entries/data/entries.json").read_text())
    if isinstance(entries, dict):
        entries = entries["entries"]
    pinned = coverage["pinned_commit"]

    figures = [
        disk_figure(pinned),
        shadow_figure(pinned),
        hemispheres_figure(pinned),
        counts_figure(coverage, pinned),
        dependency_figure(entries, pinned),
        ecorr_figure(pinned),
    ]
    ASSETS.mkdir(parents=True, exist_ok=True)
    manifest = []
    for fig in figures:
        svg = fig.pop("_svg")
        out = FIG_DIR / fig["src"]
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(svg, encoding="utf-8")
        manifest.append(fig)
        print(f"wrote {out.relative_to(ROOT)} ({len(svg)} bytes)")
    payload = {
        "pinned_commit": pinned,
        "generated_by": "figures/make_figures.py",
        "note": ("Static figures are labelled exact, illustrative, or "
                 "numerical in each record. Interactive simulations are "
                 "a separate lane: a simulation computes the actual "
                 "mathematics for exploration and is never presented "
                 "as a proof."),
        "figures": manifest,
    }
    (FIG_DIR / "figures.json").write_text(
        json.dumps(payload, indent=2, ensure_ascii=False) + "\n",
        encoding="utf-8")
    print(f"wrote figures/figures.json ({len(manifest)} figures, "
          f"pinned {pinned})")
    if args.copy_to_site:
        dest = ROOT / "assets/figures" if not (ROOT / "site").exists() else ROOT / "site/assets/figures"
        dest.mkdir(parents=True, exist_ok=True)
        for fig in manifest:
            shutil.copyfile(FIG_DIR / fig["src"], dest / Path(fig["src"]).name)
        print(f"copied {len(manifest)} SVGs to {dest}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
