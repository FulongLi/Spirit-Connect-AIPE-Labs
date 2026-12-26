"""Drawing helpers for the AIPE figure style (assets/figures.css; reference sheet at /style/figures/).

A curve is emitted at four widths (300, 540, 720 and 1040 user units) and CSS shows the one that fits the
figure, so text keeps its size from a phone to a full-width card. Lines are named at their right ends; there is no legend box and no rotated axis title.
"""

# One drawing per width, in user units; CSS picks by the figure's own width so the rendered scale stays near 1
# and text keeps its size (assets/figures.css). Narrow ticks are used on the smallest only.
GEOM = {"w300": dict(w=280, h=225, left=36, right=30, top=14, bottom=26),
        "w540": dict(w=540, h=280, left=40, right=40, top=14, bottom=26),
        "w720": dict(w=720, h=300, left=40, right=46, top=14, bottom=26),
        "w1040": dict(w=1040, h=320, left=40, right=46, top=14, bottom=26)}


def fmt(v):
    return f"{v:g}".replace("-", "\u2212")


def curve(xs, series, *, xmin, xmax, ymin, ymax, yticks, xticks, xticks_narrow, aria, refs=(), bands=(),
          marks=(), notes=(), xunit="", right=None, points=False):
    """series: (ys, colour index 1-4, end label html or "", dashed?[, lighter?]). refs: (y, label). bands: (x0, x1).
    marks: (x, y, label, anchor). notes: (x, y, dy, colour index, label), a line named beside it when its
    end is not a clear place for the name. Returns the two <svg> elements."""
    out = []
    series = [(tuple(s) + (False,))[:5] for s in series]      # an optional fifth value draws the line lighter
    for kind, g in GEOM.items():
        g = dict(g)
        if right:
            g["right"] = right[1] if kind == "w300" else right[0]
        x0, x1, y0, y1 = g["left"], g["w"] - g["right"], g["top"], g["h"] - g["bottom"]
        fx = lambda v: x0 + (x1 - x0) * (v - xmin) / (xmax - xmin)
        fy = lambda v: y1 - (y1 - y0) * (v - ymin) / (ymax - ymin)
        p = [f'<svg class="afig-{kind}" viewBox="0 0 {g["w"]} {g["h"]}" role="img" aria-label="{aria}">']
        for a, b in bands:
            p.append(f'<rect class="afig-band" x="{fx(a):.1f}" y="{y0}" width="{fx(b)-fx(a):.1f}" height="{y1-y0}"/>')
        for t in yticks:
            p.append(f'<line class="{"afig-zero" if t == 0 else "afig-grid"}" x1="{x0}" y1="{fy(t):.1f}" x2="{x1}" y2="{fy(t):.1f}"/>')
            p.append(f'<text class="afig-tk" x="{x0-8}" y="{fy(t)+4:.1f}" text-anchor="end">{fmt(t)}</text>')
        ticks = xticks_narrow if kind == "w300" else xticks
        for i, t in enumerate(ticks):
            label = fmt(t) + (xunit if i == len(ticks) - 1 else "")
            p.append(f'<text class="afig-tk" x="{fx(t):.1f}" y="{g["h"]-8}" text-anchor="middle">{label}</text>')
        for y, label in refs:
            p.append(f'<line class="afig-ref" x1="{x0}" y1="{fy(y):.1f}" x2="{x1}" y2="{fy(y):.1f}"/>')
            p.append(f'<text class="afig-rl" x="{x0+8}" y="{fy(y)-9:.1f}">{label}</text>')
        for ys, colour, label, dashed, light in series:
            d = "M" + " L".join(f"{fx(x):.1f},{fy(y):.1f}" for x, y in zip(xs, ys))
            dash = ' stroke-dasharray="7 5"' if dashed else ""
            p.append(f'<path class="afig-line afig-s{colour}{" afig-light" if light else ""}"{dash} d="{d}"/>')
            if points:                            # the series is a few solved values: show each one
                p.extend(f'<circle class="afig-dot afig-f{colour}" cx="{fx(x):.1f}" cy="{fy(y):.1f}" r="{2.5 if light else 3.5}"/>' for x, y in zip(xs, ys))
        for ys, colour, label, dashed, light in series:
            if label:
                p.append(f'<circle class="afig-dot afig-f{colour}" cx="{fx(xs[-1]):.1f}" cy="{fy(ys[-1]):.1f}" r="4"/>')
        ends = sorted(((fy(ys[-1]), label) for ys, _, label, _, _ in series if label), key=lambda e: e[0])
        last = -99
        for y, label in ends:                     # keep end labels at least 15 px apart
            y = max(y, last + 15); last = y
            p.append(f'<text class="afig-dl" x="{x1+9}" y="{y+4:.1f}">{label}</text>')
        for x, y, label, anchor, *rest in marks:          # an optional fifth value moves the label (dy, default below)
            dy = rest[0] if rest else 16
            p.append(f'<circle class="afig-mark" cx="{fx(x):.1f}" cy="{fy(y):.1f}" r="5"/>')
            dx = 10 if anchor == "start" else -10
            p.append(f'<text class="afig-rl" x="{fx(x)+dx:.1f}" y="{fy(y)+dy:.1f}" text-anchor="{anchor}">{label}</text>')
        for x, y, dy, colour, label in notes:
            p.append(f'<circle class="afig-f{colour}" cx="{fx(x):.1f}" cy="{fy(y)+dy-4:.1f}" r="3.5"/>')
            p.append(f'<text class="afig-dl" x="{fx(x)+9:.1f}" y="{fy(y)+dy:.1f}">{label}</text>')
        p.append("</svg>")
        out.append("".join(p))
    return "\n  ".join(out)


def symbol(name, sub):
    return f'{name}<tspan class="afig-subscript" dy="3">{sub}</tspan>'


def bars(rows, aria, label_width=150):
    """Comparison bars, one quantity and one colour, value at the tip. rows: (label html, value, value text).
    The same drawing as _includes/afig-bars.html, for figures whose labels are written by a script."""
    top = max(v for _, v, _ in rows)
    h = len(rows) * 30 + 4
    out = []
    for kind, w in (("w300", 280), ("w540", 540), ("w720", 720), ("w1040", 1040)):
        x = min(label_width, 140) if kind == "w300" else label_width
        span = w - x - 76
        p = [f'<svg class="afig-{kind}" viewBox="0 0 {w} {h}" role="img" aria-label="{aria}">',
             f'<line class="afig-zero" x1="{x}" y1="0" x2="{x}" y2="{h}"/>']
        for i, (label, value, text) in enumerate(rows):
            y = i * 30 + 9
            end = x + max(6, value * span / top)
            p.append(f'<text class="afig-rl" x="{x-10}" y="{y+12}" text-anchor="end">{label}</text>')
            p.append(f'<path class="afig-f1" d="M{x},{y} H{end-4:.1f} a4,4 0 0 1 4,4 v8 a4,4 0 0 1 -4,4 H{x} Z"/>')
            p.append(f'<text class="afig-vl" x="{end+8:.1f}" y="{y+12}">{text}</text>')
        p.append("</svg>")
        out.append("".join(p))
    return "\n  ".join(out)
