"""Markup generators for VeenaAI boards. Prints static SVG/HTML to paste into .dc.html files.

Usage:
  python3 -I gen.py plate '{"size":320,"katoris":[{"name":"Carbs","val":"62 g","frac":0.45,"state":0}, ...],
                            "fig":"380","unit":"mg","cap":"potassium left today","id":"p1"}'
     state: 0 under 80%, 1 near (80-100%), 2 over, 3 no budget yet. frac = share of budget used (0..1.4)
     optional per katori: "ghost": 0.25 (extra share this meal would add), "ghostKind": "less"
  python3 -I gen.py glyph '{"kind":"less","size":64}'          hero glyph, animated once (kinds: go less skip ask)
  python3 -I gen.py ghost '{"items":[{"name":"Potassium","frac":0.62,"add":0.34,"state":1,"label":"+640 mg"}],"kind":"less","size":56,"id":"g1"}'
  python3 -I gen.py appicon '{"size":120,"variant":"light","id":"ai1"}'   draft app icon (light|dark|tinted)
  python3 -I gen.py rhythm '{"days":["full","full","empty","full","full","todo","todo"],"size":30}'
     day states: full (counted), empty (missed), todo (not yet), paused, today (today not yet counted)
"""
import json, math, sys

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
    ny = cy - 3
    vy = cy + val_size + 1
    s = []
    s.append(f'<clipPath id="{clip}"><circle cx="{cx:.1f}" cy="{cy:.1f}" r="{inner:.1f}"/></clipPath>')
    show_text = show_text and bool(k.get('name') or k.get('val'))
    if show_text:
        nw = _tw(k['name'], name_size, 1.0) + 8
        vw = _tw(k['val'], val_size, 0.98) + 8
        s.append(f'<mask id="{clip}m" maskUnits="userSpaceOnUse"><rect x="{cx-r:.1f}" y="{cy-r:.1f}" width="{2*r:.1f}" height="{2*r:.1f}" fill="#fff"/>'
                 f'<rect x="{cx-nw/2:.1f}" y="{ny-name_size*0.95:.1f}" width="{nw:.1f}" height="{name_size*1.35:.1f}" rx="3" fill="#000"/>'
                 f'<rect x="{cx-vw/2:.1f}" y="{vy-val_size*0.92:.1f}" width="{vw:.1f}" height="{val_size*1.25:.1f}" rx="3" fill="#000"/></mask>')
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
        mask = f' mask="url(#{clip}m)"' if show_text else ''
        s.append(f'<g clip-path="url(#{clip})"><rect class="{f_cls}" x="{cx-inner:.1f}" y="{top:.1f}" width="{2*inner:.1f}" height="{h+1:.1f}"/>'
                 f'<line class="{m_cls}" x1="{cx-inner:.1f}" x2="{cx+inner:.1f}" y1="{top:.1f}" y2="{top:.1f}"{mask}/></g>')
    g = k.get('ghost')
    if g:
        gk = k.get('ghostKind', 'less')
        gtop = max(cy - inner, top - 2 * inner * float(g))
        s.append(f'<g clip-path="url(#{clip})"><rect fill="url(#{uid}h{gk})" x="{cx-inner:.1f}" y="{gtop:.1f}" width="{2*inner:.1f}" height="{top-gtop:.1f}"/>'
                 f'<line class="k-g {gk}" x1="{cx-inner:.1f}" x2="{cx+inner:.1f}" y1="{gtop:.1f}" y2="{gtop:.1f}"/></g>')
    if show_text:
        s.append(f'<text class="k-name" x="{cx:.1f}" y="{ny:.1f}" text-anchor="middle" style="font-size:{name_size}px">{k["name"]}</text>')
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
                 + _hatch_defs(uid) + '</defs>')
    c = R
    parts.append(f'<circle class="pl-rim" cx="{c}" cy="{c}" r="{R-0.75:.1f}"/>')
    parts.append(f'<circle class="pl-edge" cx="{c}" cy="{c}" r="{R-0.75:.1f}"/>')
    parts.append(f'<circle class="pl-bed" cx="{c}" cy="{c}" r="{R*0.90:.1f}"/>')
    parts.append(f'<circle class="pl-lip" cx="{c}" cy="{c}" r="{R*0.925:.1f}"/>')
    parts.append(f'<circle class="pl-bedline" cx="{c}" cy="{c}" r="{R*0.90:.1f}"/>')
    for lr in cfg.get('lathe', (0.37,)):
        parts.append(f'<circle class="pl-lathe" cx="{c}" cy="{c}" r="{R*lr:.1f}"/>')
    start = -90.0
    for i, k in enumerate(ks):
        ang = math.radians(start + i * 360.0 / n)
        cx = c + ring * math.cos(ang)
        cy = c + ring * math.sin(ang)
        parts.append(_katori(cx, cy, kr, k, uid, i, name_size=cfg.get('nameSize', 12 if size >= 280 else 10), val_size=cfg.get('valSize', 15 if size >= 280 else 12)))
    if cfg.get('fig'):
        fs = cfg.get('figSize', 40 if size >= 280 else 28)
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
    items = cfg['items']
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
        parts.append(f'<text class="k-name" x="{cx:.1f}" y="{size+16:.1f}" text-anchor="middle">{it["name"]}</text>')
        parts.append(f'<text class="k-val" x="{cx:.1f}" y="{size+34:.1f}" text-anchor="middle" style="font-size:14px">{it.get("label","")}</text>')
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
            parts.append(f'<path class="rh-full" d="{bowl}"/>')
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

def appicon(cfg):
    """Draft app icon: a steel thali with three katoris on pen-deep blue. {"size":120,"variant":"light|dark|tinted"}"""
    size = cfg.get('size', 120)
    v = cfg.get('variant', 'light')
    pal = {'light': ('#18246F', '#DDE1DD', '#F6F7F6', '#FFFFFF', '#C4CAC6', '#E9ECE9', '#18246F'),
           'dark': ('#0B0F2E', '#3A3F3D', '#262A29', '#4A514E', '#5A625F', '#2E3331', '#8DA0FF'),
           'tinted': ('#1C1C1E', '#8E8E93', '#3A3A3C', '#AEAEB2', '#636366', '#48484A', '#FFFFFF')}[v]
    bg, rim, bed, kr, ke, kb, lv = pal
    uid = cfg.get('id', 'ai')
    out = [f'<svg width="{size}" height="{size}" viewBox="0 0 1024 1024" role="img" aria-label="VeenaAI app icon">',
           f'<rect width="1024" height="1024" rx="229" fill="{bg}"/>',
           f'<circle cx="512" cy="512" r="372" fill="{rim}"/>',
           f'<circle cx="512" cy="512" r="352" fill="none" stroke="#FFFFFF" stroke-opacity=".45" stroke-width="5"/>',
           f'<circle cx="512" cy="512" r="330" fill="{bed}"/>']
    for i, ang in enumerate((-90, 30, 150)):
        a = math.radians(ang)
        cx, cy = 512 + 200 * math.cos(a), 512 + 200 * math.sin(a)
        out.append(f'<clipPath id="{uid}{i}"><circle cx="{cx:.0f}" cy="{cy:.0f}" r="92"/></clipPath>')
        out.append(f'<circle cx="{cx:.0f}" cy="{cy+6:.0f}" r="114" fill="#000" fill-opacity=".10"/>')
        out.append(f'<circle cx="{cx:.0f}" cy="{cy:.0f}" r="112" fill="{kr}" stroke="{ke}" stroke-width="6"/>')
        out.append(f'<circle cx="{cx:.0f}" cy="{cy:.0f}" r="92" fill="{kb}"/>')
        lvl = (0.55, 0.38, 0.7)[i]
        top = cy + 92 - 184 * lvl
        out.append(f'<rect clip-path="url(#{uid}{i})" x="{cx-92:.0f}" y="{top:.0f}" width="184" height="{cy+92-top:.0f}" fill="{lv}" fill-opacity=".22"/>')
        out.append(f'<line clip-path="url(#{uid}{i})" x1="{cx-92:.0f}" x2="{cx+92:.0f}" y1="{top:.0f}" y2="{top:.0f}" stroke="{lv}" stroke-opacity=".7" stroke-width="8"/>')
    out.append('</svg>')
    return ''.join(out)

if __name__ == '__main__':
    fn = {'plate': plate, 'glyph': glyph, 'ghost': ghost, 'rhythm': rhythm, 'appicon': appicon}[sys.argv[1]]
    print(fn(json.loads(sys.argv[2])))
