"""One-image concept overview (the skill's concept_sheet.py equivalent). Usage: python3 conceptsheet.py v4 out.html"""
import sys, base64, os
v, out = sys.argv[1], sys.argv[2]
FONTS = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..', 'fonts'))
def uri(svg): return 'data:image/svg+xml;base64,' + base64.b64encode(svg.encode()).decode()
def load(n): return open(f'concepts/{n}-{v}.svg').read()
def rec(svg, c): return svg.replace('#17191A', c)
C = [
 ('A', 'a-kudam', 'Kudam', 'Pictorial symbol', 'The veena’s bowl is called the kudam, a pot. Ours is filled exactly to your level.',
  'Reads as a pot, never a letter. Could be taken for a fishbowl or a cauldron at a glance.', 'a-kudam-lockup'),
 ('B', 'b-v', 'V level', 'Letterform (Latin)', 'A V whose inside is filled flat to a line: the name’s first letter, measured.',
  'The most generic of the three. The level notch disappears below 48 px, leaving a plain V.', 'b-v-lockup'),
 ('C', 'c-va', 'व katori', 'Letterform (Devanagari)', 'व, the first letter of वीणा, drawn as a katori hanging from the headline and filled to its level.',
  'English-only readers see a bowl under a line, not a letter. At 16 px the gap under the headline needs a small-size cut.', 'c-va-lockup-bi'),
]
css = f'''@font-face{{font-family:Anek;src:url(file://{FONTS}/AnekLatin.ttf)}}
@font-face{{font-family:AnekD;src:url(file://{FONTS}/AnekDevanagari.ttf)}}
*{{box-sizing:border-box}} body{{margin:0;background:#F4F5F4;color:#17191A;font:15px/1.45 Anek,AnekD,sans-serif;font-variation-settings:"wdth" 100}}
.wrap{{padding:44px 48px 40px}}
h1{{font-size:34px;line-height:1.1;margin:0;font-weight:600;font-variation-settings:"wdth" 90,"wght" 600;letter-spacing:-.01em}}
.sub{{color:#5B615E;margin:6px 0 28px;font-size:16px}}
.grid{{display:grid;grid-template-columns:repeat(3,1fr);gap:22px}}
.col{{background:#fff;border-radius:18px;padding:26px 26px 24px;position:relative;border:1.5px solid transparent}}
.col.rec{{border-color:#17191A}}
.pill{{position:absolute;top:22px;right:22px;font-size:12px;font-weight:600;letter-spacing:.02em;background:#17191A;color:#fff;border-radius:999px;padding:4px 10px}}
.k{{font-size:13px;color:#5B615E;letter-spacing:.04em;text-transform:uppercase}}
h2{{margin:2px 0 0;font-size:26px;font-weight:600;font-variation-settings:"wdth" 90,"wght" 600}}
.big{{display:flex;justify-content:center;padding:22px 0 18px}}
.lock{{height:84px;display:flex;align-items:center;justify-content:center;border-top:1px solid #E6E8E6;border-bottom:1px solid #E6E8E6;margin-bottom:16px}}
.sizes{{display:flex;align-items:flex-end;gap:18px;margin-bottom:16px}}
.sz{{display:flex;flex-direction:column;align-items:center;gap:4px;font-size:11px;color:#5B615E}}
.tile{{width:64px;height:64px;border-radius:14.3px;background:#17191A;display:flex;align-items:center;justify-content:center}}
.idea{{font-size:16px;margin:0 0 8px}} .risk{{font-size:13.5px;color:#5B615E;margin:0}}
.risk b{{color:#17191A;font-weight:600}}
.hint{{display:flex;gap:10px;align-items:center;margin-top:14px;font-size:12px;color:#5B615E}}
.foot{{margin-top:22px;color:#5B615E;font-size:13px}}
'''
cols = []
for L, k, name, typ, idea, risk, lk in C:
    s = load(k)
    rec_ = L == 'C'
    sizes = ''.join(f'<div class="sz"><img src="{uri(s)}" width="{z}" height="{z}"><span>{z}</span></div>' for z in (64, 32, 16))
    sizes += f'<div class="sz"><div class="tile"><img src="{uri(rec(s, "#FFFFFF"))}" width="41" height="41"></div><span>icon</span></div>'
    hint = ''
    if rec_:
        hint = (f'<div class="hint"><div class="tile" style="background:#18246F;width:44px;height:44px;border-radius:9.8px"><img src="{uri(rec(s, "#FFFFFF"))}" width="28" height="28"></div>'
                f'<img src="{uri(rec(s, "#2539A6"))}" width="36" height="36"><span>Colour hint: pen #2539A6 and pen deep #18246F, from the product.</span></div>')
    cols.append(f'''<div class="col{' rec' if rec_ else ''}">{'<div class="pill">Recommended</div>' if rec_ else ''}
<div class="k">{L} · {typ}</div><h2>{name}</h2>
<div class="big"><img src="{uri(s)}" width="230" height="230"></div>
<div class="lock"><img src="{uri(load(lk))}" height="{70 if lk.endswith('bi') else 58}"></div>
<div class="sizes">{sizes}</div>
<p class="idea">{idea}</p><p class="risk"><b>Risk:</b> {risk}</p>{hint}</div>''')
html = f'''<!doctype html><meta charset="utf-8"><style>{css}</style><div class="wrap">
<h1>VeenaAI · logo concepts</h1><div class="sub">Round 1 · one colour, greyscale · each mark sits in a 256 grid; 64, 32 and 16 are true-size renders</div>
<div class="grid">{''.join(cols)}</div>
<div class="foot">Common to all three: Anek Latin wordmark, outlined (OFL licence allows logo use). Verdict colours and shapes stay reserved. A professional trademark search is still needed.</div></div>'''
open(out, 'w').write(html)
