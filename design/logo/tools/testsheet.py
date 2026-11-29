"""HTML test sheet for the concepts (the skill's preview_sheet.py equivalent). Usage: python3 testsheet.py v4 out.html"""
import sys, base64, re
v, out = sys.argv[1], sys.argv[2]
C = [('a-kudam', 'A · Kudam'), ('b-v', 'B · V level'), ('c-va', 'C · व katori')]
def load(k): return open(f'concepts/{k}-{v}.svg').read()
def recolor(svg, col): return svg.replace('#17191A', col)
def uri(svg): return 'data:image/svg+xml;base64,' + base64.b64encode(svg.encode()).decode()
def img(svg, s, style=''): return f'<img src="{uri(svg)}" width="{s}" height="{s}" style="{style}">'
# category stand-ins (generic clichés, drawn here; not real logos)
INK = '#17191A'
def sv(body): return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 256 256">{body}</svg>'
STAND = {
 'leaf': sv(f'<path fill="{INK}" d="M60 196C40 110 100 48 206 50C210 150 150 214 60 196Z"/><path d="M70 190L170 90" stroke="#fff" stroke-width="12"/>'),
 'apple': sv(f'<path fill="{INK}" d="M128 86C96 62 44 74 44 132C44 190 88 226 128 210C168 226 212 190 212 132C212 74 160 62 128 86Z"/><path fill="{INK}" d="M128 80C126 56 140 38 164 34C166 58 152 76 128 80Z"/>'),
 'heart-pulse': sv(f'<path fill="{INK}" d="M128 220L44 136A48 48 0 0 1 128 72A48 48 0 0 1 212 136Z"/><path d="M40 140H96L112 108L136 168L152 132H216" fill="none" stroke="#fff" stroke-width="14" stroke-linejoin="round"/>'),
 'plate-fork': sv(f'<circle cx="128" cy="128" r="84" fill="none" stroke="{INK}" stroke-width="18"/><rect x="18" y="56" width="14" height="148" rx="7" fill="{INK}"/><rect x="224" y="56" width="14" height="148" rx="7" fill="{INK}"/>'),
 'ring': sv(f'<circle cx="128" cy="128" r="92" fill="none" stroke="{INK}" stroke-width="34" stroke-dasharray="430 200" transform="rotate(-90 128 128)" stroke-linecap="round"/>'),
}
css = '''body{margin:0;font:14px/1.4 -apple-system,Helvetica,Arial,sans-serif;background:#F4F5F4;color:#17191A}
h1{font-size:22px;margin:24px 32px 4px} p.s{margin:0 32px 16px;color:#5B615E}
.row{display:flex;gap:28px;align-items:center;margin:0 32px 18px;padding:18px 20px;background:#fff;border-radius:14px}
.lab{width:120px;font-weight:600}
.cell{display:flex;flex-direction:column;align-items:center;gap:6px;font-size:11px;color:#5B615E}
.box{display:flex;align-items:center;justify-content:center;width:92px;height:92px;border-radius:10px}
.tile{display:flex;align-items:center;justify-content:center;background:#17191A}
.lad{display:flex;align-items:flex-end;gap:14px}
.shelf{display:flex;gap:36px;align-items:center;flex-wrap:wrap}
'''
h = [f'<!doctype html><meta charset="utf-8"><style>{css}</style><h1>VeenaAI logo concepts · test sheet ({v})</h1><p class="s">One colour first. Category stand-ins in the shelf test are generic clichés drawn for comparison, not real logos.</p>']
for k, name in C:
    s = load(k)
    lad = ''.join(f'<div class="cell">{img(s, z)}<span>{z}</span></div>' for z in (128, 64, 48, 32, 24, 16))
    bgs = ''.join(f'<div class="cell"><div class="box" style="background:{bg}">{img(recolor(s, fg), 60)}</div><span>{n}</span></div>'
                  for bg, fg, n in (('#FFFFFF', '#17191A', 'black'), ('#ECEEEB', '#17191A', 'steel'), ('#17191A', '#FFFFFF', 'reversed'), ('#2539A6', '#FFFFFF', 'on pen')))
    tests = (f'<div class="cell">{img(s, 72, "filter:blur(5px)")}<span>squint</span></div>'
             f'<div class="cell">{img(s, 72, "transform:scaleX(-1)")}<span>mirror</span></div>'
             f'<div class="cell">{img(s, 72, "transform:rotate(180deg)")}<span>180°</span></div>')
    icons = ''.join(f'<div class="cell"><div class="tile" style="width:{z}px;height:{z}px;border-radius:{z*0.2237:.1f}px">{img(recolor(s, "#FFFFFF"), round(z*0.64))}</div><span>{z}</span></div>' for z in (120, 60, 40, 29))
    h.append(f'<div class="row"><div class="lab">{name}</div><div class="lad">{lad}</div></div>')
    h.append(f'<div class="row"><div class="lab">backgrounds · readings</div>{bgs}{tests}</div>')
    h.append(f'<div class="row"><div class="lab">app icon (greyscale)</div>{icons}</div>')
shelf = ''.join(f'<div class="cell">{img(load(k), 64)}<span>{n}</span></div>' for k, n in C)
shelf += ''.join(f'<div class="cell">{img(svg, 64)}<span>{n}</span></div>' for n, svg in STAND.items())
h.append(f'<h1>Shelf test</h1><p class="s">Ours against the category\'s usual signs, same size, one colour.</p><div class="row shelf">{shelf}</div>')
open(out, 'w').write(''.join(h))
