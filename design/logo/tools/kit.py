"""Builds the VeenaAI logo kit masters (SVG) from mark.py and outlined Anek wordmarks.
Usage: VEENA_FONTS=<dir with AnekLatin.ttf, AnekDevanagari.ttf> python3 kit.py [outdir]
Writes <outdir>/svg/veenaai-<artwork>-<variant>.svg  (default outdir ../kit)."""
import os, sys, json
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import wordmark, mark

OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, '..', 'kit')
SVG = os.path.join(OUT, 'svg')
os.makedirs(SVG, exist_ok=True)

COL = dict(pen='#2539A6', pendeep='#18246F', ink='#17191A', pendark='#86A8FF', white='#FFFFFF', black='#000000', steel='#ECEEEB')
VARIANTS = {
    'colour':      dict(sym=COL['pen'], txt=COL['ink'], cut='main'),       # light backgrounds
    'colour-dark': dict(sym=COL['pendark'], txt=COL['white'], cut='reversed'),  # dark backgrounds
    'pen':         dict(sym=COL['pen'], txt=COL['pen'], cut='main'),       # one colour, brand
    'black':       dict(sym=COL['black'], txt=COL['black'], cut='main'),   # one colour, print
    'white':       dict(sym=COL['white'], txt=COL['white'], cut='reversed'),  # one colour, reversed
}
U = mark.U                      # 24: headline thickness, the system unit
LATIN = dict(font='AnekLatin.ttf', wght=600, wdth=90, tracking=-8)
DEVA = dict(font='AnekDevanagari.ttf', wght=500, wdth=90, tracking=0)
CAP = 0.639                     # Anek cap height = Devanagari headline height, in em


def text(s, script, cap, x, baseline):
    f = LATIN if script == 'en' else DEVA
    d, w, _ = wordmark.outline(s, size=cap / CAP, x0=x, baseline=baseline, **f)
    return d, wordmark.outline.bounds


# ---- artworks: each returns (elements, bbox); element = ('mark', transform, cut_override) or ('text', d)
def a_symbol():
    return [('mark', '', None)], (0, 0, 256, 256)            # symbol keeps the square 256 grid


def a_symbol_small():
    return [('mark', '', 'small')], (0, 0, 256, 256)


def a_horizontal():
    # the name hangs from the same line: cap top = headline top, baseline = the katori's fill level
    x0, y0, x1, y1 = mark.BBOX['main']
    top, base = y0, mark.CUTS['main']['level']
    d, b = text('VeenaAI', 'en', base - top, x1 + 1.75 * U, base)
    return [('mark', '', None), ('text', d)], (x0, y0, b[2], y1)


def a_horizontal_bi():
    x0, y0, x1, y1 = mark.BBOX['main']
    cap = 64                     # Latin cap top on the headline top; Devanagari baseline on the bowl's base
    d1, b1 = text('VeenaAI', 'en', cap, x1 + 1.75 * U, y0 + cap)
    d2, b2 = text('वीणा', 'hi', cap, x1 + 1.75 * U + 2, y1)
    return [('mark', '', None), ('text', d1), ('text', d2)], (x0, y0, max(b1[2], b2[2]), y1)


def a_stacked():
    x0, y0, x1, y1 = mark.BBOX['main']
    cap = 76
    d, b = text('VeenaAI', 'en', cap, 0, 0)
    w = b[2] - b[0]
    cx = (x0 + x1) / 2
    top = y1 + 1.75 * U
    d, b = text('VeenaAI', 'en', cap, cx - w / 2 - b[0], top + cap)
    return [('mark', '', None), ('text', d)], (min(x0, b[0]), y0, max(x1, b[2]), b[3])


def a_stacked_bi():
    x0, y0, x1, y1 = mark.BBOX['main']
    cap = 64
    cx = (x0 + x1) / 2
    out, bb = [('mark', '', None)], [x0, y0, x1, y1]
    top = y1 + 1.75 * U
    for s, sc, base in (('VeenaAI', 'en', top + cap), ('वीणा', 'hi', top + cap + 1.25 * U + cap + 0.25 * cap / CAP)):
        _, b = text(s, sc, cap, 0, 0)
        d, b = text(s, sc, cap, cx - (b[2] - b[0]) / 2 - b[0], base)
        out.append(('text', d))
        bb = [min(bb[0], b[0]), bb[1], max(bb[2], b[2]), max(bb[3], b[3])]
    return out, tuple(bb)


def a_wordmark():
    d, b = text('VeenaAI', 'en', 108, 0, 108)
    return [('text', d)], (b[0], b[1], b[2], b[3])


def a_wordmark_hi():
    d, b = text('वीणा', 'hi', 108, 0, 140)
    return [('text', d)], (b[0], b[1], b[2], b[3])


ARTWORKS = {
    'symbol': a_symbol, 'symbol-small': a_symbol_small, 'horizontal': a_horizontal, 'horizontal-bilingual': a_horizontal_bi,
    'stacked': a_stacked, 'stacked-bilingual': a_stacked_bi, 'wordmark': a_wordmark, 'wordmark-hindi': a_wordmark_hi,
}


def build(name, variant, pad=0.0):
    els, (bx0, by0, bx1, by1) = ARTWORKS[name]()
    v = VARIANTS[variant]
    parts = []
    for e in els:
        if e[0] == 'mark':
            parts.append(mark.mark_group(v['sym'], e[2] or v['cut'], e[1]))
        else:
            parts.append(f'<path fill="{v["txt"]}" d="{e[1]}"/>')
    x, y, w, h = bx0 - pad, by0 - pad, bx1 - bx0 + 2 * pad, by1 - by0 + 2 * pad
    label = 'VeenaAI' if 'hindi' not in name else 'वीणा (VeenaAI)'
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{x:.2f} {y:.2f} {w:.2f} {h:.2f}" width="{w:.0f}" height="{h:.0f}" '
            f'role="img" aria-label="{label}"><title>{label}</title>{"".join(parts)}</svg>\n')


if __name__ == '__main__':
    n = 0
    for name in ARTWORKS:
        for variant in VARIANTS:
            if name == 'symbol-small' and variant == 'colour-dark':
                pass
            open(os.path.join(SVG, f'veenaai-{name}-{variant}.svg'), 'w').write(build(name, variant))
            n += 1
    print(n, 'SVG masters in', os.path.relpath(SVG))
