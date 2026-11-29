"""VeenaAI symbol, final geometry: the letter va drawn as a katori hanging from the headline, filled to its level.
256-unit grid. u = 24 (the headline's thickness) is the system unit for spacing and clear space.

    mark_paths(cut)  -> list of (d, fill_rule)  for cut in {'main', 'reversed', 'small'}
    'main'      everyday drawing, 24 px and up
    'reversed'  light-on-dark: every stroke 1 unit thinner, so it does not bloom
    'small'     16 to 24 px: pixel-snapped to a 16-unit grid, wider headline gap, taller counter
"""
import math

U = 24

CUTS = {
    #           headline          stem                    loop rim        bowl (outer)              wall  base  level
    'main':     dict(bar_y=42, bar_h=24, x0=22, x1=234, stem_x=174, stem_w=25, stem_bot=211, rim_y=86, rim_h=21, cx=104, rxo=82, ryo=128, th=24, base=4, level=150),
    'reversed': dict(bar_y=42, bar_h=23, x0=22, x1=234, stem_x=174.5, stem_w=24, stem_bot=211, rim_y=86, rim_h=20, cx=104, rxo=82, ryo=128, th=23, base=4, level=150),
    'small':    dict(bar_y=32, bar_h=32, x0=8, x1=248, stem_x=184, stem_w=32, stem_bot=240, rim_y=96, rim_h=32, cx=104, rxo=96, ryo=142, th=32, base=8, level=160),
}


def _ell_x(rx, ry, cy, y):
    t = (y - cy) / ry
    return rx * math.sqrt(max(0.0, 1 - t * t))


def mark_paths(cut='main'):
    g = CUTS[cut]
    bar = f"M{g['x0']} {g['bar_y']}H{g['x1']}V{g['bar_y']+g['bar_h']}H{g['x0']}Z"
    sx, sw = g['stem_x'], g['stem_w']
    stem = f"M{sx} {g['bar_y']}H{sx+sw}V{g['stem_bot']}H{sx}Z"
    cx, cy, rxo, ryo = g['cx'], g['rim_y'], g['rxo'], g['ryo']
    outer = f"M{cx-rxo:.2f} {cy:.2f}A{rxo} {ryo} 0 0 0 {cx+rxo:.2f} {cy:.2f}Z"
    rxi, ryi = rxo - g['th'], ryo - g['th'] - g['base']
    top, lv = cy + g['rim_h'], g['level']
    t1, t2 = _ell_x(rxi, ryi, cy, top), _ell_x(rxi, ryi, cy, lv)
    counter = (f"M{cx-t1:.2f} {top:.2f}H{cx+t1:.2f}A{rxi} {ryi} 0 0 1 {cx+t2:.2f} {lv:.2f}"
               f"H{cx-t2:.2f}A{rxi} {ryi} 0 0 1 {cx-t1:.2f} {top:.2f}Z")
    return [(bar, 'nonzero'), (stem, 'nonzero'), (outer + ' ' + counter, 'evenodd')]


def mark_group(fill, cut='main', transform=''):
    t = f' transform="{transform}"' if transform else ''
    body = ''.join(f'<path fill-rule="{r}" d="{d}"/>' for d, r in mark_paths(cut))
    return f'<g fill="{fill}"{t}>{body}</g>'


BBOX = {'main': (22, 42, 234, 214), 'reversed': (22, 42, 234, 214), 'small': (8, 32, 248, 240)}
