"""SVG diagrams for the web app: a Venn diagram and an arrow diagram.

Like ``formatter``, this module only builds strings. It does no
mathematics of its own: region contents come from ``set_operations`` and
collisions / unreached elements come from the ``Function`` class's
classification results. It uses only the standard library, so it can be
tested without Streamlit installed.

Both diagrams are drawn on a faint graph-paper grid. In the arrow
diagram, arrows that break injectivity are drawn in red, and codomain
elements that break surjectivity are drawn in amber.
"""

from __future__ import annotations

from html import escape
from itertools import count
from typing import Dict, Hashable, List, Optional

from toolkit.formatter import format_element, sorted_elements
from toolkit.functions import Function
from toolkit.set_operations import difference, intersection

__all__ = ["venn_svg", "mapping_svg", "DIAGRAM_ELEMENT_LIMIT", "COLORS"]

# Above this many elements in one column the arrow diagram becomes an
# unreadable tangle, so the app shows a message instead.
DIAGRAM_ELEMENT_LIMIT = 20

# How many element labels fit inside one Venn region.
_VENN_REGION_ROWS = 6

COLORS = {
    "paper": "#FBFCFE",
    "grid": "#E3EAF4",
    "ink": "#1D2B53",
    "muted": "#5B6785",
    "blue": "#2F5BD3",
    "green": "#1F8A5B",
    "red": "#C8323A",
    "amber": "#B7791F",
}

_SERIF = "'Iowan Old Style', 'Palatino Linotype', Palatino, Georgia, serif"
_ids = count(1)  # unique ids, so several diagrams can share one page


def _label(x: Hashable, max_chars: int = 10) -> str:
    text = format_element(x)
    if len(text) > max_chars:
        text = text[: max_chars - 1] + "…"
    return escape(text)


def _grid(uid: str, width: int, height: int) -> str:
    c = COLORS
    return (
        f'<defs><pattern id="grid{uid}" width="16" height="16" '
        f'patternUnits="userSpaceOnUse"><path d="M16 0H0V16" fill="none" '
        f'stroke="{c["grid"]}" stroke-width="1"/></pattern></defs>'
        f'<rect width="{width}" height="{height}" rx="10" fill="{c["paper"]}"/>'
        f'<rect width="{width}" height="{height}" rx="10" fill="url(#grid{uid})"/>'
    )


def _svg_open(width: int, height: int, title: str) -> str:
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" '
        f'width="100%" role="img" aria-label="{escape(title)}" '
        f'style="max-width:{width}px;display:block;font-family:{_SERIF}">'
        f"<title>{escape(title)}</title>"
    )


# ---------------------------------------------------------------------------
# Venn diagram
# ---------------------------------------------------------------------------

def _region(elements: frozenset, cx: float, cy: float) -> List[str]:
    """Element labels stacked in a column centred on (cx, cy)."""
    items = sorted_elements(elements)
    shown = items[:_VENN_REGION_ROWS]
    extra = len(items) - len(shown)
    rows = len(shown) + (1 if extra else 0)
    top = cy - (rows - 1) * 14
    out = []
    for i, x in enumerate(shown):
        out.append(
            f'<text x="{cx}" y="{top + i * 28:.1f}" text-anchor="middle" '
            f'dominant-baseline="middle" font-size="23" '
            f'fill="{COLORS["ink"]}">{_label(x, 8)}</text>'
        )
    if extra:
        out.append(
            f'<text x="{cx}" y="{top + len(shown) * 28:.1f}" '
            f'text-anchor="middle" dominant-baseline="middle" font-size="16" '
            f'fill="{COLORS["muted"]}">+{extra} more</text>'
        )
    return out


def venn_svg(a: frozenset, b: frozenset) -> str:
    """A two-set Venn diagram with every element placed in its region.

    Regions: A − B (left), A ∩ B (middle), B − A (right).
    """
    uid = str(next(_ids))
    w, h = 560, 320
    c = COLORS
    ax, bx, cy, r = 215, 345, 172, 128
    parts = [_svg_open(w, h, "Venn diagram of sets A and B"), _grid(uid, w, h)]
    parts.append(
        f'<circle cx="{ax}" cy="{cy}" r="{r}" fill="{c["blue"]}" '
        f'fill-opacity="0.07" stroke="{c["blue"]}" stroke-width="2"/>'
        f'<circle cx="{bx}" cy="{cy}" r="{r}" fill="{c["green"]}" '
        f'fill-opacity="0.07" stroke="{c["green"]}" stroke-width="2"/>'
        f'<text x="{ax - r + 6}" y="46" font-size="30" font-style="italic" '
        f'fill="{c["blue"]}">A</text>'
        f'<text x="{bx + r - 20}" y="46" font-size="30" font-style="italic" '
        f'fill="{c["green"]}">B</text>'
    )
    parts += _region(difference(a, b), 140, cy)
    parts += _region(intersection(a, b), (ax + bx) / 2, cy)
    parts += _region(difference(b, a), 420, cy)
    if not a and not b:
        parts.append(
            f'<text x="{w / 2}" y="{h - 14}" text-anchor="middle" '
            f'font-size="17" fill="{c["muted"]}">Both sets are empty</text>'
        )
    parts.append("</svg>")
    return "".join(parts)


# ---------------------------------------------------------------------------
# Arrow diagram for f: A → B
# ---------------------------------------------------------------------------

def mapping_svg(f: Function) -> Optional[str]:
    """Arrow diagram of f, or None if a column has too many elements.

    Red arrows go into outputs shared by two or more inputs (the
    evidence against injectivity). Amber elements of B are never reached
    (the evidence against surjectivity).
    """
    domain = sorted_elements(f.domain)
    codomain = sorted_elements(f.codomain)
    if max(len(domain), len(codomain)) > DIAGRAM_ELEMENT_LIMIT:
        return None

    collisions = f.is_injective().collisions
    unreached = f.is_surjective().unreached
    uid = str(next(_ids))
    c = COLORS

    rows = max(len(domain), len(codomain), 1)
    step = 44
    top = 92
    legend = []
    if collisions:
        legend.append(("red", "inputs that share an output"))
    if unreached:
        legend.append(("amber", "never reached"))
    w = 520
    h = top + rows * step + 24 + (30 if legend else 0)
    xa, xb = 160, 360

    def ys(n: int) -> List[float]:
        start = top + (rows - n) * step / 2 + step / 2
        return [start + i * step for i in range(n)]

    ya: Dict[Hashable, float] = dict(zip(domain, ys(len(domain))))
    yb: Dict[Hashable, float] = dict(zip(codomain, ys(len(codomain))))

    parts = [_svg_open(w, h, "Arrow diagram of the function f from A to B"),
             _grid(uid, w, h)]
    parts.append(
        "<defs>"
        + "".join(
            f'<marker id="arrow{name}{uid}" viewBox="0 0 10 10" refX="9" '
            f'refY="5" markerWidth="7" markerHeight="7" orient="auto">'
            f'<path d="M0 0L10 5L0 10z" fill="{c[name]}"/></marker>'
            for name in ("blue", "red")
        )
        + "</defs>"
    )

    # Column frames and headings.
    frame_top, frame_h = top - 10, rows * step + 20
    for x, letter, role, colour in ((xa, "A", "domain", "blue"),
                                    (xb, "B", "codomain", "green")):
        parts.append(
            f'<rect x="{x - 66}" y="{frame_top}" width="132" height="{frame_h}" '
            f'rx="56" fill="{c["paper"]}" stroke="{c[colour]}" '
            f'stroke-width="1.5"/>'
            f'<text x="{x}" y="40" text-anchor="middle" font-size="30" '
            f'font-style="italic" fill="{c[colour]}">{letter}</text>'
            f'<text x="{x}" y="66" text-anchor="middle" font-size="16" '
            f'fill="{c["muted"]}">{role}</text>'
        )
    parts.append(
        f'<text x="{(xa + xb) / 2}" y="52" text-anchor="middle" font-size="28" '
        f'font-style="italic" fill="{c["ink"]}">f</text>'
    )

    # Arrows first, so the dots are drawn on top of them.
    for x in domain:
        y = f(x)
        colour = "red" if y in collisions else "blue"
        parts.append(
            f'<line x1="{xa + 8}" y1="{ya[x]:.1f}" x2="{xb - 9}" '
            f'y2="{yb[y]:.1f}" stroke="{c[colour]}" stroke-width="2" '
            f'marker-end="url(#arrow{colour}{uid})"/>'
        )

    for x in domain:
        parts.append(
            f'<circle cx="{xa}" cy="{ya[x]:.1f}" r="5" fill="{c["ink"]}"/>'
            f'<text x="{xa - 16}" y="{ya[x]:.1f}" text-anchor="end" '
            f'dominant-baseline="middle" font-size="22" '
            f'fill="{c["ink"]}">{_label(x)}</text>'
        )
    for y in codomain:
        missed = y in unreached
        colour = c["amber"] if missed else c["ink"]
        fill = c["paper"] if missed else c["ink"]
        parts.append(
            f'<circle cx="{xb}" cy="{yb[y]:.1f}" r="5" fill="{fill}" '
            f'stroke="{colour}" stroke-width="2"/>'
            f'<text x="{xb + 16}" y="{yb[y]:.1f}" dominant-baseline="middle" '
            f'font-size="22" fill="{colour}">{_label(y)}</text>'
        )

    for x, label in ((xa, domain), (xb, codomain)):
        if not label:
            parts.append(
                f'<text x="{x}" y="{top + rows * step / 2:.1f}" '
                f'text-anchor="middle" dominant-baseline="middle" '
                f'font-size="26" fill="{c["muted"]}">∅</text>'
            )

    # Legend, only for what actually appears in this diagram.
    lx, ly = 24, h - 20
    for colour, text in legend:
        parts.append(
            f'<rect x="{lx}" y="{ly - 6}" width="22" height="4" rx="2" '
            f'fill="{c[colour]}"/>'
            f'<text x="{lx + 30}" y="{ly - 4}" dominant-baseline="middle" '
            f'font-size="16" fill="{c["muted"]}">{text}</text>'
        )
        lx += 60 + 8 * len(text)

    parts.append("</svg>")
    return "".join(parts)
