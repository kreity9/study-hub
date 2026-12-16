#!/usr/bin/env python3
"""Writes src/azure.content.json from the modules in azure_modules.py (figures drawn here as SVG).
Run: python3 scripts/make_azure_content.py   (then python3 scripts/verify_azure.py, then python3 build.py)"""
import json, os, sys
from html import escape
D = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, D)
from azure_modules import COURSE, ACT  # noqa: E402

G, SAND, FLAG, STEEL, INK, BG2 = '#9BE15D', '#E8CF9C', '#FF5A5F', '#AEB8C2', '#F2F6EF', '#1d3a24'


def _t(x, y, s, size=18, col=INK, w=700, anchor='middle'):
    return f'<text x="{x}" y="{y}" font-size="{size}" font-weight="{w}" fill="{col}" text-anchor="{anchor}" font-family="Arial, sans-serif">{escape(s)}</text>'


def fit(s, width, cap):
    """Biggest font (16..cap) that fits the text in width (Arial bold ~0.58 em per char)."""
    return max(16, min(cap, int(width / (0.58 * max(1, len(s))))))


def row(items):
    """Boxes left to right with arrows. items = [(title, sub, colour)]"""
    n = len(items); gap = 18; bw = (600 - 20 - gap * (n - 1)) / n; out = []
    for k, (t, s, c) in enumerate(items):
        x = 10 + k * (bw + gap)
        out.append(f'<rect x="{x:.0f}" y="60" width="{bw:.0f}" height="140" rx="14" fill="{BG2}" stroke="{c}" stroke-width="3"/>')
        lines = s.split('|')
        ts = fit(t, bw - 12, 24); ss = fit(max(lines, key=len), bw - 12, 21)
        out.append(_t(x + bw / 2, 104, t, ts, c, 800))
        for j, line in enumerate(lines):
            out.append(_t(x + bw / 2, 140 + j * (ss + 6), line, ss, INK, 600))
        if k < n - 1:
            ax = x + bw + 2
            out.append(f'<path d="M{ax:.0f} 130 l{gap - 4} 0" stroke="{SAND}" stroke-width="3"/><path d="M{ax + gap - 4:.0f} 130 l-7 -6 l0 12 z" fill="{SAND}"/>')
    return svg(out)


def nest(levels):
    """Nested boxes, outermost first. levels = [(label, colour)]"""
    out = []
    for k, (t, c) in enumerate(levels):
        m = k * 34
        out.append(f'<rect x="{10 + m}" y="{12 + m}" width="{580 - 2 * m}" height="{236 - 2 * m}" rx="14" fill="{BG2 if k % 2 == 0 else "#14281a"}" stroke="{c}" stroke-width="3"/>')
        out.append(_t(24 + m, 38 + m, t, fit(t, 560 - 2 * m, 24), c, 800, "start"))
    return svg(out)


def stack(cols, rows, cells):
    """Grid: columns x rows, cells[r][c] in 'You'/'Shared'/'Microsoft'."""
    col = {'You': SAND, 'Shared': STEEL, 'Microsoft': G}
    cw, lw = (600 - 170) / len(cols), 170; rh = 220 / len(rows); out = []
    for c, name in enumerate(cols):
        out.append(_t(lw + c * cw + cw / 2, 26, name, 21, INK, 800))
    for r, name in enumerate(rows):
        y = 36 + r * rh
        out.append(_t(6, y + rh / 2 + 7, name, 19, INK, 700, 'start'))
        for c in range(len(cols)):
            v = cells[r][c]
            out.append(f'<rect x="{lw + c * cw + 3:.0f}" y="{y + 2:.0f}" width="{cw - 6:.0f}" height="{rh - 4:.0f}" rx="6" fill="{col[v]}" opacity="0.9"/>')
            out.append(_t(lw + c * cw + cw / 2, y + rh / 2 + 7, v, 19, '#0c1a0f', 800))
    return svg(out)


def svg(parts):
    return '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 600 260" role="img">' + ''.join(parts) + '</svg>'


FIG = {'row': row, 'nest': nest, 'stack': stack}
for m in COURSE['modules']:
    for sec in m['lesson']:
        f = sec.pop('fig', None)
        if f:
            sec['figure'] = FIG[f[0]](*f[1:])
with open(os.path.join(D, '..', 'src', 'azure.content.json'), 'w', encoding='utf-8') as fh:
    json.dump(COURSE, fh, ensure_ascii=False, indent=1)
with open(os.path.join(D, '..', 'src', 'azure.activities.json'), 'w', encoding='utf-8') as fh:
    json.dump(ACT, fh, ensure_ascii=False, indent=1)
print('wrote azure.content.json (%d modules) and azure.activities.json' % len(COURSE['modules']))
