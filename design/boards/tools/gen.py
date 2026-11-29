"""Markup generators for VeenaAI boards. Prints static SVG/HTML to paste into .dc.html files.

Usage:
  python3 -I gen.py plate '{"size":320,"katoris":[{"name":"Carbs","val":"62 g","frac":0.45,"state":0}, ...],
                            "fig":"380","unit":"mg","cap":"potassium left today","id":"p1"}'
     state: 0 under 80%, 1 near (80-100%), 2 over, 3 no budget yet. frac = share of budget used (0..1.4)
     optional per katori: "ghost": 0.25 (extra share this meal would add), "ghostKind": "less"
  python3 -I gen.py glyph '{"kind":"less","size":64}'          hero glyph, animated once (kinds: go less skip ask)
  python3 -I gen.py ghost '{"items":[{"name":"Potassium","frac":0.62,"add":0.34,"state":1,"label":"+640 mg"}],"kind":"less","size":56,"id":"g1"}'
  python3 -I gen.py appicon '{"size":120,"variant":"light"}'   app icon from the logo kit (light|dark|tinted)
  python3 -I gen.py logo '{"art":"horizontal","variant":"white","h":24}'   logo-kit lockup (files in tools/logo/)
  python3 -I gen.py rhythm '{"days":["full","full","empty","full","full","todo","todo"],"size":30}'
     day states: full (counted), empty (missed), todo (not yet), paused, today (today not yet counted)
"""
import json, math, os, re, sys

def _tw(text, size, k):
    # approximate rendered width for masking the meniscus behind labels
    w = 0
    for ch in text:
        w += size * (0.30 if ch in ' ,.' else 0.56 if ch.isdigit() else 0.52 if ch.islower() else 0.62)
    return w * k

def _katori(cx, cy, r, k, uid, idx, show_text=True, name_size=12, val_size=15):
    state = k.get('state', 0)
    frac = max(0.0, min(float(k.get('frac', 0)), 1.0))
    inner = r - 4
    top = cy + inner - 2 * inner * frac
    clip = f"{uid}k{idx}"
    ny = cy - 3 if k.get('val') else cy + name_size * 0.35
    vy = cy + val_size + 1
    s = []
    s.append(f'<clipPath id="{clip}"><circle cx="{cx:.1f}" cy="{cy:.1f}" r="{inner:.1f}"/></clipPath>')
    show_text = show_text and bool(k.get('name') or k.get('val'))
    rim_cls = 'k-rim' + (' over' if state == 2 else '') + (' nobudget' if state == 3 else '')
    s.append(f'<circle class="k-shadow" cx="{cx:.1f}" cy="{cy+1.6:.1f}" r="{r+0.8:.1f}"/>')
    s.append(f'<circle class="{rim_cls}" cx="{cx:.1f}" cy="{cy:.1f}" r="{r:.1f}"/>')
    a0, a1 = math.radians(195), math.radians(285)
    rr = r - 1.6
    s.append(f'<path class="k-hi" d="M{cx+rr*math.cos(a0):.1f} {cy+rr*math.sin(a0):.1f}A{rr:.1f} {rr:.1f} 0 0 1 {cx+rr*math.cos(a1):.1f} {cy+rr*math.sin(a1):.1f}"/>')
    s.append(f'<circle class="k-bowl" cx="{cx:.1f}" cy="{cy:.1f}" r="{inner:.1f}"/>')
    if state != 3 and frac > 0:
        f_cls = ['k-f0', 'k-f1', 'k-f2'][min(state, 2)]
        m_cls = ['k-m0', 'k-m1', 'k-m2'][min(state, 2)]
        h = cy + inner - top
        mask = ''   # no masking: the value sits on an opaque tag and the name has a halo, so the surface line never reads as dashes
        rf = k.get('riseFrom')
        g0, g1 = ('', '')
        if rf is not None:   # the fill rises from an earlier level (story boards animate .k-rise)
            g0, g1 = (f'<g class="k-rise" style="--dy:{(frac-float(rf))*2*inner:.1f}px">', '</g>')
        s.append(f'<g clip-path="url(#{clip})">{g0}<rect class="{f_cls}" x="{cx-inner:.1f}" y="{top:.1f}" width="{2*inner:.1f}" height="{h+1+(frac-float(rf or frac))*2*inner:.1f}"/>'
                 f'<line class="{m_cls}" x1="{cx-inner:.1f}" x2="{cx+inner:.1f}" y1="{top:.1f}" y2="{top:.1f}"{mask}/>{g1}</g>')
    g = k.get('ghost')
    if g:
        gk = k.get('ghostKind', 'less')
        gtop = max(cy - inner, top - 2 * inner * float(g))
        s.append(f'<g clip-path="url(#{clip})"><rect fill="url(#{uid}h{gk})" x="{cx-inner:.1f}" y="{gtop:.1f}" width="{2*inner:.1f}" height="{top-gtop:.1f}"/>'
                 f'<line class="k-g {gk}" x1="{cx-inner:.1f}" x2="{cx+inner:.1f}" y1="{gtop:.1f}" y2="{gtop:.1f}"/></g>')
    if show_text:
        on_fill = state != 3 and frac > 0 and top <= ny - name_size * 0.35
        ncls = 'k-name' + (' on' if on_fill else '') + (' dec' if k.get('deciding') else '')
        s.append(f'<text class="{ncls}" x="{cx:.1f}" y="{ny:.1f}" text-anchor="middle" style="font-size:{name_size}px">{k["name"]}</text>')
        if k.get('val'):
            tw = _tw(k['val'], val_size, 0.95) + 12
            th = val_size + 7
            s.append(f'<rect class="k-tag" x="{cx-tw/2:.1f}" y="{vy-val_size*0.80-3.5:.1f}" width="{tw:.1f}" height="{th:.1f}" rx="{th/2:.1f}"/>')
            s.append(f'<text class="k-val" x="{cx:.1f}" y="{vy:.1f}" text-anchor="middle" style="font-size:{val_size}px">{k["val"]}</text>')
    return ''.join(s)

def _hatch_defs(uid):
    out = []
    for kind in ('go', 'less', 'skip', 'ask'):
        out.append(f'<pattern id="{uid}h{kind}" class="hatch {kind}" width="5" height="5" patternUnits="userSpaceOnUse" patternTransform="rotate(45)">'
                   f'<line x1="0" y1="0" x2="0" y2="5"/></pattern>')
    return ''.join(out)

def plate(cfg):
    size = cfg.get('size', 320)
    uid = cfg.get('id', 'p')
    ks = cfg['katoris']
    R = size / 2
    n = len(ks)
    ring = cfg.get('ring', 0.62 if n >= 4 else 0.56) * R
    kr = cfg.get('kr', 0.24 if n >= 4 else 0.27) * R
    label = cfg.get('label', 'Today\'s plate')
    parts = [f'<svg class="plate" width="{size}" height="{size}" viewBox="0 0 {size} {size}" role="img" aria-label="{label}">']
    parts.append('<defs>'
                 f'<linearGradient id="plRim" x1="0" y1="0" x2="1" y2="1"><stop class="stop-a" offset="0"/><stop class="stop-b" offset=".45"/><stop class="stop-b" offset="1"/></linearGradient>'
                 f'<radialGradient id="plBed" cx=".42" cy=".38" r=".7"><stop class="stop-s" offset=".55"/><stop class="stop-w" offset="1"/></radialGradient>'
                 + _hatch_defs(uid) + '</defs>')
    c = R
    parts.append(f'<circle class="pl-rim" cx="{c}" cy="{c}" r="{R-0.75:.1f}"/>')
    parts.append(f'<circle class="pl-edge" cx="{c}" cy="{c}" r="{R-0.75:.1f}"/>')
    parts.append(f'<circle class="pl-bed" cx="{c}" cy="{c}" r="{R*0.90:.1f}"/>')
    parts.append(f'<circle class="pl-lip" cx="{c}" cy="{c}" r="{R*0.925:.1f}"/>')
    parts.append(f'<circle class="pl-beat" cx="{c}" cy="{c}" r="{R*0.962:.1f}"/>')   # the beaten rim of a steel thali
    parts.append(f'<circle class="pl-bedline" cx="{c}" cy="{c}" r="{R*0.90:.1f}"/>')
    for lr in cfg.get('lathe', (0.37,)):
        parts.append(f'<circle class="pl-lathe" cx="{c}" cy="{c}" r="{R*lr:.1f}"/>')
    for lr in (0.80, 0.845):   # spun lines near the rim, like lathe-turned steel
        parts.append(f'<circle class="pl-spun" cx="{c}" cy="{c}" r="{R*lr:.1f}"/>')
    # the thali catches the light of the hour: a glint on the rim where the light falls, warm at evening tea
    hour = cfg.get('hour')
    if hour is not None and size >= 200:
        t = max(0.0, min(1.0, (hour - 7) / 12))          # 7 am .. 7 pm sweeps the light from upper left to the right
        ang = math.radians(215 + t * 110)
        span = math.radians(34)
        rr = R * 0.962
        x0, y0 = c + rr * math.cos(ang - span), c + rr * math.sin(ang - span)
        x1, y1 = c + rr * math.cos(ang + span), c + rr * math.sin(ang + span)
        warm = ' warm' if hour >= 16 else ''
        parts.append(f'<path class="pl-glint{warm}" d="M{x0:.1f} {y0:.1f}A{rr:.1f} {rr:.1f} 0 0 1 {x1:.1f} {y1:.1f}"/>')
        if warm:
            gx, gy = c + R * 0.55 * math.cos(ang), c + R * 0.55 * math.sin(ang)
            parts.append(f'<ellipse class="pl-warm" cx="{gx:.1f}" cy="{gy:.1f}" rx="{R*0.42:.1f}" ry="{R*0.30:.1f}" transform="rotate({math.degrees(ang)+90:.0f} {gx:.1f} {gy:.1f})"/>')
    start = -90.0
    for i, k in enumerate(ks):
        ang = math.radians(start + i * 360.0 / n)
        cx = c + ring * math.cos(ang)
        cy = c + ring * math.sin(ang)
        parts.append(_katori(cx, cy, kr, k, uid, i, name_size=cfg.get('nameSize', 12 if size >= 280 else 10), val_size=cfg.get('valSize', 15 if size >= 280 else 12)))
    if cfg.get('fig'):
        fs = cfg.get('figSize', 46 if size >= 280 else 30)
        lines = 1 + bool(cfg.get('unit')) + bool(cfg.get('cap'))
        base = c + fs * 0.36 - (lines - 1) * 9
        parts.append(f'<text class="p-fig" x="{c}" y="{base:.1f}" text-anchor="middle" style="font-size:{fs}px">{cfg["fig"]}</text>')
        y = base
        if cfg.get('unit'):
            y += 20
            parts.append(f'<text class="p-unit" x="{c}" y="{y:.1f}" text-anchor="middle">{cfg["unit"]}</text>')
        if cfg.get('cap'):
            y += 18
            parts.append(f'<text class="p-cap" x="{c}" y="{y:.1f}" text-anchor="middle">{cfg["cap"]}</text>')
    parts.append('</svg>')
    return ''.join(parts)

def glyph(cfg):
    kind = cfg.get('kind', 'go')
    size = cfg.get('size', 64)
    serious = ' serious' if cfg.get('serious') else ''
    lab = cfg.get('label')
    aria = f'role="img" aria-label="{lab}"' if lab else 'aria-hidden="true"'
    if kind == 'go':
        sh = '<circle class="sh" cx="32" cy="32" r="30.25"/>'
        sy = '<path class="sy" d="M19.5 33l8.2 8.2L45 23.2" stroke-width="7"/>'
    elif kind == 'less':
        sh = '<rect class="sh" x="10.2" y="10.2" width="43.6" height="43.6" rx="5.6" transform="rotate(45 32 32)"/>'
        sy = '<path class="sy" d="M21 32h22" stroke-width="7"/>'
    elif kind == 'skip':
        sh = '<path class="sh" d="M21.4 1.75h21.2l19.65 19.65v21.2L42.6 62.25H21.4L1.75 42.6V21.4z"/>'
        sy = '<path class="sy" d="M22.5 22.5l19 19M41.5 22.5l-19 19" stroke-width="6.5"/>'
    else:
        sh = '<rect class="sh" x="1.75" y="1.75" width="60.5" height="60.5" rx="15"/>'
        sy = ('<path class="sy" d="M24.6 25.2a7.6 7.6 0 1 1 10.7 6.9c-1.9.9-3.3 2.4-3.3 4.6v1.1" stroke-width="6.2"/>'
              '<circle class="dot" cx="32" cy="46.6" r="3.7"/>')
    return f'<svg class="vgh {kind}{serious}" width="{size}" height="{size}" viewBox="0 0 64 64" {aria}><g class="shg">{sh}{sy}</g></svg>'

def ghost(cfg):
    kind0 = cfg.get('kind', 'less')
    # the nutrient that decides the verdict leads the row and is marked
    items = sorted(cfg['items'], key=lambda it: 0 if it.get('kind', kind0) in ('less', 'skip') else 1)
    size = cfg.get('size', 56)
    uid = cfg.get('id', 'g')
    gap = cfg.get('gap', 12)
    kind = cfg.get('kind', 'less')
    r = size / 2
    w = len(items) * size + (len(items) - 1) * gap
    h = size + 40
    parts = [f'<svg class="ghost" width="{w}" height="{h}" viewBox="0 0 {w} {h}" aria-hidden="true"><defs>{_hatch_defs(uid)}</defs>']
    for i, it in enumerate(items):
        cx = r + i * (size + gap)
        cy = r
        k = {'state': it.get('state', 0), 'frac': it['frac'], 'ghost': it.get('add', 0), 'ghostKind': it.get('kind', kind), 'name': '', 'val': ''}
        parts.append(_katori(cx, cy, r - 0.75, k, uid, i, show_text=False))
        dec = it.get('kind', kind) in ('less', 'skip')
        parts.append(f'<text class="k-name out{" dec" if dec else ""}" x="{cx:.1f}" y="{size+16:.1f}" text-anchor="middle">{it["name"]}</text>')
        parts.append(f'<text class="k-val{" dec" if dec else ""}" x="{cx:.1f}" y="{size+34:.1f}" text-anchor="middle" style="font-size:14px">{it.get("label","")}</text>')
    parts.append('</svg>')
    return ''.join(parts)

def rhythm(cfg):
    days = cfg['days']
    labels = cfg.get('labels', ['M', 'T', 'W', 'T', 'F', 'S', 'S'])
    size = cfg.get('size', 30)
    gap = cfg.get('gap', 14)
    w = len(days) * size + (len(days) - 1) * gap
    bh = size * 0.5
    h = bh + 30
    parts = [f'<svg class="rhythm" width="{w}" height="{h}" viewBox="0 0 {w} {h}" aria-hidden="true">']
    for i, d in enumerate(days):
        x = i * (size + gap)
        top = 8
        bowl = f'M{x+1:.1f} {top:.1f}h{size-2:.1f}a{(size-2)/2:.1f} {bh:.1f} 0 0 1 -{size-2:.1f} 0z'
        if d == 'full':
            parts.append(f'<path class="rh-full" d="{bowl}" style="animation-delay:{60 + i * 60}ms"/>')
        elif d == 'paused':
            parts.append(f'<path class="rh-empty" d="{bowl}"/>')
            parts.append(f'<path class="rh-lid" d="M{x+4:.1f} {top-4:.1f}h{size-8:.1f}M{x+size/2-3:.1f} {top-4:.1f}v-2.5h6v2.5"/>')
        elif d == 'today':
            parts.append(f'<path class="rh-empty" d="{bowl}" style="stroke:var(--ink2);stroke-dasharray:3 2.5"/>')
        else:
            parts.append(f'<path class="rh-empty" d="{bowl}"/>')
        weight = '600' if d == 'today' else '500'
        parts.append(f'<text x="{x+size/2:.1f}" y="{top+bh+18:.1f}" text-anchor="middle" style="fill:var(--ink2);font:{weight} 12px var(--text)">{labels[i]}</text>')
    parts.append('</svg>')
    return ''.join(parts)


# ---- dish sketches: top-down, drawn in ballpoint graphite, the way a doctor sketches a plate on the prescription pad
def _bowl(cx, cy, r, inner=True):
    out = f'<circle class="ds-food" cx="{cx}" cy="{cy}" r="{r}"/>'
    if inner:
        out += f'<circle class="ds-thin" cx="{cx}" cy="{cy}" r="{r-2.6:.1f}"/>'
    return out

def _rice(x, y):
    # an organic mound with a few grains
    d = (f'M{x-9} {y+3}c-1-4 2-8 6-8.5c1.5-3 6-3.5 8.5-1c3-1 6.5 1.5 6 5c2.5 2 1.5 6.5-1.5 7.5'
         f'c-2 2.5-6 3-8.5 1.5c-3 1.5-8 .5-10.5-4.5z')
    grains = ''.join(f'<path class="ds-thin" d="M{x+a} {y+b}l{c} {e}"/>' for a, b, c, e in ((-4, -1, 1.6, -.8), (1, -4, 1.7, .5), (3, 1, 1.4, -1), (-1, 3, 1.6, .6)))
    return f'<path class="ds-food" d="{d}"/>' + grains

def dish(cfg):
    """Dish sketch for meal rows. {"kind":"idli|chana|rajma|dalrice|dalroti|coconut|packet|katori","size":40}"""
    k = cfg.get('kind', 'dalrice')
    size = cfg.get('size', 40)
    b = []
    if k == 'idli':
        b.append('<ellipse class="ds-food" cx="13.5" cy="15" rx="7.5" ry="7"/><path class="ds-thin" d="M8.6 13.2a5.6 5.6 0 0 1 3.4-3"/>')
        b.append('<ellipse class="ds-food" cx="14.5" cy="27.5" rx="7.5" ry="7"/><path class="ds-thin" d="M9.6 25.7a5.6 5.6 0 0 1 3.4-3"/>')
        b.append(_bowl(28, 21, 8.5) + '<circle class="ds-dot" cx="26.5" cy="20" r="1.1"/><circle class="ds-dot" cx="29.8" cy="22.6" r="1.1"/>')
    elif k == 'chana':
        b.append(_bowl(20, 20, 13))
        for x, y in ((15.5, 16), (20.5, 14.5), (25, 17), (16.5, 21.5), (21.5, 20.5), (25.5, 22.5), (19, 25.5), (23.5, 26)):
            b.append(f'<circle class="ds-dot" cx="{x}" cy="{y}" r="1.7"/>')
    elif k == 'rajma':
        b.append(_rice(14, 23))
        b.append(_bowl(27.5, 16.5, 9))
        for x, y, a in ((25.5, 15.5, -30), (29, 17.5, 20), (26.8, 19.2, 60)):
            b.append(f'<ellipse class="ds-dot" cx="{x}" cy="{y}" rx="1.9" ry="1.1" transform="rotate({a} {x} {y})"/>')
    elif k == 'dalrice':
        b.append(_rice(14, 23))
        b.append(_bowl(27.5, 16.5, 9) + '<circle class="ds-dot" cx="26" cy="15.5" r="1"/><circle class="ds-dot" cx="29.3" cy="17.8" r="1"/>')
    elif k == 'dalroti':
        b.append('<circle class="ds-food" cx="15" cy="22" r="10.5"/>')
        for x, y in ((11.5, 19), (17.5, 25.5), (13, 26), (18.5, 18.5)):
            b.append(f'<circle class="ds-dot" cx="{x}" cy="{y}" r=".9"/>')
        b.append(_bowl(28.5, 15, 7.5) + '<circle class="ds-dot" cx="27.2" cy="14.2" r=".95"/><circle class="ds-dot" cx="30" cy="16.2" r=".95"/>')
    elif k == 'coconut':
        b.append('<circle class="ds-food" cx="19" cy="21" r="11.5"/><circle class="ds-thin" cx="19" cy="21" r="5.5"/>')
        b.append('<path class="ds-line" d="M20.5 20l8-11.5l3.5 1"/>')
    elif k == 'katori':   # the engine is unsure of the dish: a plain katori, never a wrong dish
        b.append(_bowl(20, 20, 12.5) + '<circle class="ds-dot" cx="18" cy="19" r="1"/><circle class="ds-dot" cx="22" cy="21.5" r="1"/>')
    elif k == 'packet':
        b.append('<path class="ds-food" d="M11 12.5l2-2l2 2l2-2l2 2l2-2l2 2l2-2l2 2l2-2l1 1V31a2 2 0 0 1-2 2H13a2 2 0 0 1-2-2z"/>')
        b.append('<rect class="ds-thin" x="15" y="18" width="10" height="8" rx="1.5"/>')
    return (f'<svg class="dish" width="{size}" height="{size}" viewBox="0 0 40 40" aria-hidden="true">' + ''.join(b) + '</svg>')

VA_MAIN = [('M22 42H234V66H22Z', 'nonzero'), ('M174 42H199V211H174Z', 'nonzero'), ('M22.00 86.00A82 128 0 0 0 186.00 86.00Z M47.29 107.00H160.71A58 100 0 0 1 148.57 150.00H59.43A58 100 0 0 1 47.29 107.00Z', 'evenodd')]
VA_REV = [('M22 42H234V65H22Z', 'nonzero'), ('M174.5 42H198.5V211H174.5Z', 'nonzero'), ('M22.00 86.00A82 128 0 0 0 186.00 86.00Z M46.17 106.00H161.83A59 101 0 0 1 149.64 150.00H58.36A59 101 0 0 1 46.17 106.00Z', 'evenodd')]
VA_T = 'translate(159.43 153.43) scale(2.8015)'   # mark at 58% of a 1024 tile, nudged right 6 (design/logo/tools/export.py)

def appicon(cfg):
    """App icon from the logo kit: va katori, white on pen deep. {"size":120,"variant":"light|dark|tinted"}"""
    size = cfg.get('size', 120)
    v = cfg.get('variant', 'light')
    bg, fg, paths = {'light': ('#18246F', '#FFFFFF', VA_MAIN), 'dark': ('#16181D', '#86A8FF', VA_REV), 'tinted': ('#1C1C1E', '#FFFFFF', VA_REV)}[v]
    body = ''.join(f'<path fill-rule="{r}" d="{d}"/>' for d, r in paths)
    return (f'<svg width="{size}" height="{size}" viewBox="0 0 1024 1024" role="img" aria-label="VeenaAI app icon">'
            f'<rect width="1024" height="1024" rx="229" fill="{bg}"/><g fill="{fg}" transform="{VA_T}">{body}</g></svg>')

def logo(cfg):
    """Logo-kit lockup inline. {"art":"horizontal","variant":"white","h":24}"""
    art, var, h = cfg.get('art', 'horizontal'), cfg.get('variant', 'colour'), cfg.get('h', 24)
    svg = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'logo', f'veenaai-{art}-{var}.svg')).read().strip()
    vb = [float(x) for x in re.search(r'viewBox="([^"]+)"', svg).group(1).split()]
    w = round(h * vb[2] / vb[3], 1)
    svg = re.sub(r' width="[^"]+" height="[^"]+"', f' width="{w}" height="{h}"', svg, count=1)
    return re.sub(r'<title>[^<]*</title>', '', svg)

if __name__ == '__main__':
    fn = {'plate': plate, 'glyph': glyph, 'ghost': ghost, 'rhythm': rhythm, 'appicon': appicon, 'logo': logo, 'dish': dish}[sys.argv[1]]
    print(fn(json.loads(sys.argv[2])))
