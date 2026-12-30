"""Render the evo-sim icon: a stopwatch whose hand is a strand of DNA (is there enough time?).
Writes three files to docs/img/:
  icon.svg           the still icon, for 64 px and up
  icon-small.svg     a bolder cut for 48 px and below
  icon-animated.svg  the hand sweeps the dial once per 6 s and twists once per 3 s; the button clicks each lap.
                     Readers who ask for reduced motion get the still icon.
    research/.venv/bin/python -I research/tools/icon.py
"""
import math, os
INK, CREAM, OR, BL = "#17150F", "#F7F4EE", "#FFB02E", "#4C9BFF"
CX, TILT, LAP, TWIST = 50, 38, 6, 3
K, N = 24, 20                                                # keyframes per twist, line segments per strand

def strand(side, ph, y0, y1, amp, lo=0.0, hi=1.0):
    """Half a turn of helix, from fraction lo to hi of its length; side is +1 (blue) or -1 (orange)."""
    ts = [lo + (hi - lo) * i / N for i in range(N + 1)]
    return "M" + " L".join(f"{CX + side * amp * math.cos(math.pi * t + ph):.2f},{y0 + (y1 - y0) * t:.2f}" for t in ts)

def tile(inner, scale, head=""):
    return (f'<svg role="img" aria-label="evo-sim icon" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100"><title>evo-sim</title>{head}'
            f'<rect width="100" height="100" rx="22.6" fill="{INK}"/><g transform="translate(50 50) scale({scale}) translate(-50 -50)">{inner}</g></svg>')

def line(d, c, w, extra="", cap="round"):
    return f'<path d="{d}" fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="{cap}" stroke-linejoin="round">{extra}</path>'

def watch(crown, button, cy, ring, hand, click=""):
    x, y, w, h, r = crown
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{CREAM}">{click}</rect>' + line(button[0], CREAM, button[1])
            + f'<circle cx="{CX}" cy="{cy}" r="34" fill="none" stroke="{CREAM}" stroke-width="{ring}"/>' + hand)

def still_hand(cy, y0, y1, amp, w, rungs):
    bars = "".join(line(f"M{CX - q},{y} H{CX + q}", CREAM, 3.4, cap="butt") for y, q in rungs)
    return f'<g transform="rotate({TILT} {CX} {cy})">{bars}{line(strand(-1, 0, y0, y1, amp), OR, w)}{line(strand(1, 0, y0, y1, amp), BL, w)}</g>'

def moving_hand(cy, y0, y1, amp, w, rungs):
    pi = math.pi
    near = lambda f: (0, (pi - f) / pi) if f <= pi else ((2 * pi - f) / pi, 1)    # the part of the blue strand nearer to us
    fr = []
    for i in range(K + 1):
        f = 2 * pi * i / K; fr.append((i / K, f, near(f)))
        if i == K // 2: fr.append((i / K, f, (1, 1)))        # listed twice: the near part jumps from one tip to the other
    times = ";".join(f"{t:.4f}" for t, _, _ in fr)
    def moving(ds, c, width, cap="round"):
        return line(ds[0], c, width, f'<animate attributeName="d" dur="{TWIST}s" repeatCount="indefinite" keyTimes="{times}" values="{";".join(ds)}"/>', cap)
    def rung(y):
        q = lambda f: amp * math.cos(pi * (y - y0) / (y1 - y0) + f)
        return moving([f"M{CX - q(f):.2f},{y:.2f} L{CX + q(f):.2f},{y:.2f}" for _, f, _ in fr], CREAM, 3.4, "butt")
    parts = "".join(rung(y) for y in (rungs[0][0], (y0 + y1) / 2, rungs[1][0]))
    parts += moving([strand(1, f, y0, y1, amp) for _, f, _ in fr], BL, w)
    parts += moving([strand(-1, f, y0, y1, amp) for _, f, _ in fr], OR, w)
    parts += moving([strand(1, f, y0, y1, amp, *n) for _, f, n in fr], BL, w)
    turn = f'<animateTransform attributeName="transform" type="rotate" from="{TILT} {CX} {cy}" to="{TILT + 360} {CX} {cy}" dur="{LAP}s" repeatCount="indefinite"/>'
    return f'<g transform="rotate({TILT} {CX} {cy})">{turn}{parts}</g>'

HAND = (55, 33, 77, 9.5, 7.5, [(38, 7.5), (72, 7.5)])
BODY = ((43, 2, 14, 14, 3), ("M79,24 L86,17", 8.5), 55, 9)
CLICK = f'<animate attributeName="y" dur="{LAP}s" repeatCount="indefinite" keyTimes="0;0.02;0.05;1" values="2;6;2;2"/>'
STYLE = "<style>.still{display:none}@media (prefers-reduced-motion:reduce){.still{display:inline}.moving{display:none}}</style>"
still = watch(*BODY, still_hand(*HAND))
small = watch((42, 1, 16, 17, 2), ("M80,24 L87,17", 11), 56, 10.5, still_hand(56, 37, 75, 10.5, 10, []))
both = f'<g class="still">{still}</g><g class="moving">{watch(*BODY, moving_hand(*HAND), CLICK)}</g>'
OUT = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))), "docs", "img")
for name, svg in (("icon.svg", tile(still, 0.7397)), ("icon-small.svg", tile(small, 0.7823)), ("icon-animated.svg", tile(both, 0.7397, STYLE))):
    open(os.path.join(OUT, name), "w").write(svg + "\n")
print("wrote icon.svg, icon-small.svg, icon-animated.svg")
