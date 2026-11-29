"""Draw the grader-agreement chart (docs/grader-agreement.svg) from the saved gradings. Standard library only.

    python3 eval/plot_agreement.py           # rewrite docs/grader-agreement.svg
    python3 eval/plot_agreement.py --check   # exit 1 if the file is out of date

Two panels, one per round: each bubble is a (reference score, grader score) pair, sized by how many of the 75
question gradings landed there. Bubbles on the diagonal are exact agreement.
"""
from __future__ import annotations

import argparse
import sys
from collections import Counter
from pathlib import Path

EVAL = Path(__file__).resolve().parent
ROOT = EVAL.parent
OUT = ROOT / "docs" / "grader-agreement.svg"
sys.path.insert(0, str(EVAL))
import grader_agreement as ga  # noqa: E402

ROUNDS = [("Round 1", EVAL / "reference", EVAL / "grades"),
          ("Round 2: per-point rubric", EVAL / "v2" / "reference", EVAL / "v2" / "grades")]
PANEL, PAD_L, PAD_T, GAP = 300, 56, 64, 70
WIDTH = PAD_L + 2 * PANEL + GAP + 30
HEIGHT = PAD_T + PANEL + 70
INK, MUTED, GRID, BG = "#1f2328", "#59636e", "#d8dee4", "#ffffff"
EXACT, OFF = "#1a7f37", "#bf8700"


def pairs(reference_dir, grades_dir):
    reference, _ = ga.load_reference(reference_dir)
    table = ga.items(reference, ga.gradings(reference, grades_dir))
    return [(v["reference"], g) for v in table.values() for g in v["grades"]]


def panel(x0, title, ps):
    step = PANEL / 10
    cx = lambda s: x0 + (s - 0.5) * step
    cy = lambda s: PAD_T + PANEL - (s - 0.5) * step
    out = ['<rect x="{}" y="{}" width="{}" height="{}" fill="none" stroke="{}"/>'.format(x0, PAD_T, PANEL, PANEL, GRID)]
    for s in range(1, 11):
        out.append('<line x1="{0:.1f}" y1="{1}" x2="{0:.1f}" y2="{2}" stroke="{3}" stroke-width="0.5"/>'.format(cx(s), PAD_T, PAD_T + PANEL, GRID))
        out.append('<line x1="{1}" y1="{0:.1f}" x2="{2}" y2="{0:.1f}" stroke="{3}" stroke-width="0.5"/>'.format(cy(s), x0, x0 + PANEL, GRID))
        out.append('<text x="{:.1f}" y="{}" text-anchor="middle" font-size="11" fill="{}">{}</text>'.format(cx(s), PAD_T + PANEL + 16, MUTED, s))
        out.append('<text x="{}" y="{:.1f}" text-anchor="end" font-size="11" fill="{}">{}</text>'.format(x0 - 8, cy(s) + 4, MUTED, s))
    out.append('<line x1="{}" y1="{}" x2="{}" y2="{}" stroke="{}" stroke-dasharray="4 4"/>'.format(x0, PAD_T + PANEL, x0 + PANEL, PAD_T, GRID))
    counts = Counter(ps)
    for (r, g), n in sorted(counts.items()):
        rad = 4 + 3.2 * n ** 0.5
        color = EXACT if r == g else OFF
        out.append('<circle cx="{:.1f}" cy="{:.1f}" r="{:.1f}" fill="{}" fill-opacity="0.75"/>'.format(cx(r), cy(g), rad, color))
        if n > 1:
            out.append('<text x="{:.1f}" y="{:.1f}" text-anchor="middle" font-size="10" font-weight="600" fill="#ffffff">{}</text>'.format(cx(r), cy(g) + 3.5, n))
    exact = sum(n for (r, g), n in counts.items() if r == g)
    within = sum(n for (r, g), n in counts.items() if abs(r - g) <= 1)
    out.append('<text x="{}" y="{}" font-size="14" font-weight="600" fill="{}">{}</text>'.format(x0, PAD_T - 30, INK, title))
    out.append('<text x="{}" y="{}" font-size="12" fill="{}">{} of {} the same score · {} within 1 point</text>'.format(
        x0, PAD_T - 12, MUTED, exact, len(ps), within))
    return out


def svg():
    parts = ['<svg xmlns="http://www.w3.org/2000/svg" width="{0}" height="{1}" viewBox="0 0 {0} {1}" '
             'font-family="-apple-system, Segoe UI, Helvetica, Arial, sans-serif" role="img" '
             'aria-label="Grader score against reference score, two rounds of 75 gradings">'.format(WIDTH, HEIGHT),
             '<rect width="100%" height="100%" fill="{}"/>'.format(BG)]
    for k, (title, ref, grades) in enumerate(ROUNDS):
        parts += panel(PAD_L + k * (PANEL + GAP), title, pairs(ref, grades))
    y = PAD_T + PANEL + 40
    parts.append('<text x="{}" y="{}" text-anchor="middle" font-size="12" fill="{}">reference score, set before grading</text>'.format(
        PAD_L + PANEL / 2, y, MUTED))
    parts.append('<text x="{}" y="{}" text-anchor="middle" font-size="12" fill="{}">reference score, set before grading</text>'.format(
        PAD_L + PANEL + GAP + PANEL / 2, y, MUTED))
    parts.append('<text transform="translate(16 {}) rotate(-90)" text-anchor="middle" font-size="12" fill="{}">grader score</text>'.format(
        PAD_T + PANEL / 2, MUTED))
    parts.append('<circle cx="{}" cy="{}" r="5" fill="{}"/><text x="{}" y="{}" font-size="11" fill="{}">same score</text>'.format(
        PAD_L + 6, HEIGHT - 12, EXACT, PAD_L + 16, HEIGHT - 8, MUTED))
    parts.append('<circle cx="{}" cy="{}" r="5" fill="{}"/><text x="{}" y="{}" font-size="11" fill="{}">1 or 2 points apart (bubble size = number of gradings)</text>'.format(
        PAD_L + 110, HEIGHT - 12, OFF, PAD_L + 120, HEIGHT - 8, MUTED))
    parts.append("</svg>")
    return "\n".join(parts) + "\n"


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("--check", action="store_true", help="exit 1 if docs/grader-agreement.svg is out of date")
    a = ap.parse_args(argv)
    text = svg()
    if a.check:
        current = OUT.read_text(encoding="utf-8") if OUT.exists() else ""
        if current != text:
            print("docs/grader-agreement.svg is out of date: run python3 eval/plot_agreement.py", file=sys.stderr)
            return 1
        return 0
    OUT.write_text(text, encoding="utf-8")
    print("wrote", OUT.relative_to(ROOT))
    return 0


if __name__ == "__main__":
    sys.exit(main())
