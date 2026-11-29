"""Builds the three VeenaAI logo concepts (black on white, 256 canvas) and their lockups.
Usage: python3 concepts.py <version>   writes ../concepts/<x>-<name>-v<version>.svg and lockups."""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import wordmark

V = sys.argv[1] if len(sys.argv) > 1 else '1'
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'concepts')
os.makedirs(OUT, exist_ok=True)
INK = '#17191A'

def svg(body, w=256, h=256, title='VeenaAI'):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img" aria-label="{title}">'
            f'<title>{title}</title>{body}</svg>\n')

def half_ellipse(cx, cy, rx, ry):
    """Closed half-ellipse below the line y=cy (a bowl)."""
    return f'M{cx-rx:.2f} {cy:.2f}A{rx:.2f} {ry:.2f} 0 0 0 {cx+rx:.2f} {cy:.2f}Z'

def ell_x(cx, cy, rx, ry, y):
    t = (y - cy) / ry
    return rx * math.sqrt(max(0.0, 1 - t * t))

def bowl_fill(cx, cy, rx, ry, level):
    """Region of the half-ellipse below y=level."""
    dx = ell_x(cx, cy, rx, ry, level)
    return f'M{cx-dx:.2f} {level:.2f}A{rx:.2f} {ry:.2f} 0 0 0 {cx+dx:.2f} {level:.2f}Z'

def bowl_counter(cx, cy, rx, ry, level):
    """Inner region of the half-ellipse between y=cy and y=level (the empty part of the bowl)."""
    dx = ell_x(cx, cy, rx, ry, level)
    return (f'M{cx-rx:.2f} {cy:.2f}H{cx+rx:.2f}A{rx:.2f} {ry:.2f} 0 0 1 {cx+dx:.2f} {level:.2f}'
            f'H{cx-dx:.2f}A{rx:.2f} {ry:.2f} 0 0 1 {cx-rx:.2f} {cy:.2f}Z')

def circle(cx, cy, r):
    return f'M{cx-r:.2f} {cy:.2f}A{r} {r} 0 1 0 {cx+r:.2f} {cy:.2f}A{r} {r} 0 1 0 {cx-r:.2f} {cy:.2f}Z'

def capsule_h(x1, x2, y, th):
    r = th / 2
    return f'M{x1:.2f} {y-r:.2f}H{x2:.2f}A{r} {r} 0 0 1 {x2:.2f} {y+r:.2f}H{x1:.2f}A{r} {r} 0 0 1 {x1:.2f} {y-r:.2f}Z'

# ---------- A: Kudam (the veena's bowl is called the kudam, a pot; ours is filled to your level) ----------
def concept_a(cy=118.0, ro=100.0, sw=22.0, cut_dy=62.0, level_dy=10.0, rim_h=22.0, rim_over=12.0):
    ri = ro - sw
    cut = cy - cut_dy                       # the pot's mouth
    level = cy + level_dy                   # fill level, just below the widest point
    def half(r, y): return math.sqrt(max(0.0, r * r - (y - cy) ** 2))
    xo, xi, xl = half(ro, cut), half(ri, cut), half(ri, level)
    c = 128
    body = f'M{c-xo:.2f} {cut:.2f}A{ro} {ro} 0 1 0 {c+xo:.2f} {cut:.2f}Z'
    room = (f'M{c-xi:.2f} {cut:.2f}H{c+xi:.2f}A{ri} {ri} 0 0 1 {c+xl:.2f} {level:.2f}'
            f'H{c-xl:.2f}A{ri} {ri} 0 0 1 {c-xi:.2f} {cut:.2f}Z')       # the room left: white
    rim = f'M{c-xo-rim_over:.2f} {cut-rim_h:.2f}H{c+xo+rim_over:.2f}V{cut:.2f}H{c-xo-rim_over:.2f}Z'
    return svg(f'<path fill="{INK}" fill-rule="evenodd" d="{body} {room}"/><path fill="{INK}" d="{rim}"/>', title='VeenaAI, concept A: Kudam')

# ---------- B: V level (a Latin V whose counter is filled flat to a line) ----------
def concept_b(top=42.0, bot=216.0, half=100.0, th=36.0, level=122.0, overshoot=4.0):
    cx = 128
    ang = math.atan2(half, bot - top)
    hx = th / math.cos(ang)                 # horizontal thickness of each arm
    ib = bot - hx / math.tan(ang)           # inner vertex
    def inner_x(x_top, y): return x_top + (cx - x_top) * (y - top) / (ib - top)
    il, ir = cx - half + hx, cx + half - hx
    xl, xr = inner_x(il, level), inner_x(ir, level)
    outer = f'M{cx-half:.2f} {top:.2f}H{cx+half:.2f}L{cx:.2f} {bot+overshoot:.2f}Z'
    counter = f'M{il:.2f} {top:.2f}H{ir:.2f}L{xr:.2f} {level:.2f}H{xl:.2f}Z'
    return svg(f'<path fill="{INK}" fill-rule="evenodd" d="{outer} {counter}"/>', title='VeenaAI, concept B: V level')

# ---------- C: va katori (Devanagari letter as a filled katori) ----------
def bowl_band(cx, cy, rx, ry, top, level):
    """Inside of the half-ellipse (centre line y=cy) between y=top and y=level."""
    t1, t2 = ell_x(cx, cy, rx, ry, top), ell_x(cx, cy, rx, ry, level)
    return (f'M{cx-t1:.2f} {top:.2f}H{cx+t1:.2f}A{rx:.2f} {ry:.2f} 0 0 1 {cx+t2:.2f} {level:.2f}'
            f'H{cx-t2:.2f}A{rx:.2f} {ry:.2f} 0 0 1 {cx-t1:.2f} {top:.2f}Z')

def concept_c():
    bar_y, bar_h = 42, 24                  # shirorekha (headline): every Hindi word hangs from it
    x0, x1 = 22, 234
    stem_x, stem_w, stem_bot = 174, 25, 214
    rim_y, rim_h = 86, 21                  # the loop's own top: va's loop sits below the headline (pa's does not)
    cx, rxo = 104, 82                      # outer bowl: left edge 22, right edge inside the stem
    ryo = 124                              # bowl centre line at rim_y, bottom at rim_y + ryo
    th = 24
    rxi, ryi = rxo - th, ryo - th - 4      # inner bowl (slightly thicker at the base)
    level = 150                            # fill level: the white counter is the room left
    bar = f'M{x0} {bar_y}H{x1}V{bar_y+bar_h}H{x0}Z'
    stem = f'M{stem_x} {bar_y}H{stem_x+stem_w}V{stem_bot}H{stem_x}Z'
    bowl = half_ellipse(cx, rim_y, rxo, ryo) + ' ' + bowl_band(cx, rim_y, rxi, ryi, rim_y + rim_h, level)
    return svg(f'<path fill="{INK}" d="{bar}"/><path fill="{INK}" d="{stem}"/><path fill="{INK}" fill-rule="evenodd" d="{bowl}"/>', title='VeenaAI, concept C: va katori')

def lockup(symbol_svg, name):
    """Symbol left, outlined Anek wordmark right; height 256."""
    inner = symbol_svg.split('</title>', 1)[1].rsplit('</svg>', 1)[0]
    cap_target = 86
    size = cap_target / 0.639
    gap = 48
    d, w, cap = wordmark.outline('VeenaAI', font='AnekLatin.ttf', size=size, wght=600, wdth=90, tracking=-8, x0=256 + gap, baseline=128 + cap_target / 2)
    total = 256 + gap + w + 12
    return svg(f'<g>{inner}</g><path fill="{INK}" d="{d}"/>', w=round(total), h=256, title=f'VeenaAI lockup, concept {name}')

for key, fn in (('a-kudam', concept_a), ('b-v', concept_b), ('c-va', concept_c)):
    s = fn()
    open(os.path.join(OUT, f'{key}-v{V}.svg'), 'w').write(s)
    open(os.path.join(OUT, f'{key}-lockup-v{V}.svg'), 'w').write(lockup(s, key[0].upper()))
print('built v' + V)

def lockup_bilingual(symbol_svg):
    """Concept C partner lockup: symbol, then VeenaAI over वीणा (both outlined)."""
    inner = symbol_svg.split('</title>', 1)[1].rsplit('</svg>', 1)[0]
    gap = 44
    d1, w1, cap = wordmark.outline('VeenaAI', font='AnekLatin.ttf', size=74 / 0.639, wght=600, wdth=90, tracking=-8, x0=256 + gap, baseline=126)
    d2, w2, _ = wordmark.outline('वीणा', font='AnekDevanagari.ttf', size=96, wght=500, wdth=90, x0=256 + gap + 2, baseline=214)
    total = 256 + gap + max(w1, w2) + 12
    return svg(f'<g>{inner}</g><path fill="{INK}" d="{d1}"/><path fill="{INK}" d="{d2}"/>', w=round(total), h=256, title='VeenaAI bilingual lockup, concept C')

open(os.path.join(OUT, f'c-va-lockup-bi-v{V}.svg'), 'w').write(lockup_bilingual(concept_c()))
