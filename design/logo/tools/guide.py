"""One-page logo usage guide (A4). Writes kit/guide/usage-guide.html; guide.js prints it to PDF and PNG.
Usage: python3 guide.py [kitdir]   (fonts from design/fonts, or VEENA_FONTS)"""
import os, sys, base64, copy
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import mark
K = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, '..', 'kit'))
FONTS = os.environ.get('VEENA_FONTS') or os.path.abspath(os.path.join(HERE, '..', '..', 'fonts'))
OUT = os.path.join(K, 'guide'); os.makedirs(OUT, exist_ok=True)


def uri(svg): return 'data:image/svg+xml;base64,' + base64.b64encode(svg.encode()).decode()
def kit(name): return open(os.path.join(K, 'svg', f'veenaai-{name}.svg')).read()
def img(svg, h=None, w=None, style=''):
    a = (f' height="{h}"' if h else '') + (f' width="{w}"' if w else '')
    return f'<img src="{uri(svg)}"{a} style="{style}" alt="">'
def sym(fill='#2539A6', cut='main', extra=''):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 256 256">{extra}' + mark.mark_group(fill, cut) + '</svg>')


# a "closed gap" va for the misuse panel: the loop touches the headline, which makes it pa
mark.CUTS['closed'] = dict(mark.CUTS['main'], rim_y=66, rim_h=0)
mark.BBOX['closed'] = mark.BBOX['main']
outline = sym('#2539A6').replace('<g fill="#2539A6">', '<g fill="none" stroke="#2539A6" stroke-width="5">')

DONTS = [
    (img(sym(), 46, style='transform:scaleX(1.45)'), 'Stretch or squash it'),
    (img(sym(), 46, style='transform:rotate(-14deg)'), 'Rotate it'),
    (img(sym('#16794A'), 46), 'Use verdict green, amber or red'),
    (img(sym('#2539A6', 'closed'), 46), 'Close the gap under the headline (it becomes प)'),
    (img(sym(), 46, style='filter:drop-shadow(3px 4px 2px rgba(0,0,0,.45))'), 'Add shadows, glows or gradients'),
    (img(outline, 46), 'Outline it'),
    (img(sym('#FFFFFF', 'reversed', '<circle cx="128" cy="128" r="128" fill="#16794A"/>'), 46), 'Put it in a circle or a verdict shape'),
    ('<span style="font:600 19px/1 Georgia,serif;color:#17191A">VeenaAI</span>', 'Retype the name in another font'),
]

colours = [
    ('Pen', '#2539A6', '37 57 166', 'Symbol on light. One-colour brand version.', 'Est. 78 66 0 35 · compare Pantone 2736 C, 286 C'),
    ('Pen deep', '#18246F', '24 36 111', 'App icon and brand backgrounds.', 'Est. 78 68 0 56 · compare Pantone 2747 C, 2758 C'),
    ('Pen dark', '#86A8FF', '134 168 255', 'Symbol on dark screens.', 'Screen only'),
    ('Ink', '#17191A', '23 25 26', 'The name on light.', 'K 100, or Pantone Black 6 C'),
    ('Steel', '#ECEEEB', '236 238 235', 'Calm light background.', 'Screen only; on paper use the paper'),
    ('White', '#FFFFFF', '255 255 255', 'Reversed versions.', 'Paper'),
]

versions = [
    ('horizontal-colour', 34, 'Horizontal · primary', 'App Store, website header, PDF letterhead.'),
    ('horizontal-bilingual-colour', 34, 'Horizontal, bilingual', 'Anywhere Hindi readers are expected: Welcome, print for clinics.'),
    ('stacked-colour', 56, 'Stacked', 'Square spaces: social avatars, posters.'),
    ('stacked-bilingual-colour', 62, 'Stacked, bilingual', 'Square spaces with both scripts.'),
    ('symbol-colour', 46, 'Symbol', 'App icon, favicon, small marks. Never with a different name.'),
    ('wordmark-colour', 22, 'Wordmarks', 'Only where the symbol is already present nearby.'),
]

mins = [
    ('Symbol (main drawing)', '24 px', '6 mm'),
    ('Symbol, small cut', '16–23 px', '4–6 mm'),
    ('Horizontal', '80 px wide', '20 mm wide'),
    ('Horizontal, bilingual', '96 px wide', '25 mm wide'),
    ('Stacked', '48 px wide', '14 mm wide'),
    ('Stacked, bilingual', '56 px tall', '18 mm tall'),
]

ff = ''
if FONTS:
    rel = os.path.relpath(FONTS, OUT)   # relative, so the committed HTML works from any checkout
    ff = (f'@font-face{{font-family:AnekL;src:url("{rel}/AnekLatin.ttf")}}'
          f'@font-face{{font-family:AnekD;src:url("{rel}/AnekDevanagari.ttf")}}')

css = ff + '''
@page{size:A4;margin:0}
*{box-sizing:border-box}html,body{margin:0}
body{width:794px;height:1123px;background:#fff;color:#17191A;font:9.5px/1.4 AnekL,AnekD,"Anek Latin","Anek Devanagari",-apple-system,sans-serif;font-variation-settings:"wdth" 100;overflow:hidden}
.pg{padding:30px 38px 22px;height:100%;display:flex;flex-direction:column;gap:12px}
h1{font-size:21px;line-height:1;margin:0;font-weight:600;font-variation-settings:"wdth" 90,"wght" 600}
h2{font-size:10px;letter-spacing:.06em;text-transform:uppercase;margin:0 0 7px;color:#555C59;font-weight:600}
.hd{display:flex;justify-content:space-between;align-items:flex-end;border-bottom:1.5px solid #17191A;padding-bottom:12px}
.hd .m{color:#555C59;text-align:right}.hd .m h1{color:#17191A;margin-bottom:3px}
.lead{font-size:11.5px;line-height:1.45;max-width:640px;margin:0}
.ver{display:grid;grid-template-columns:repeat(3,1fr);gap:8px}
.card{background:#F4F5F3;border-radius:8px;padding:9px 10px}
.card .a{height:70px;display:flex;align-items:center;justify-content:center;background:#fff;border-radius:5px;margin-bottom:7px}
.card b{display:block;font-size:10px;font-weight:600}
.two{display:grid;grid-template-columns:1.15fr 1fr;gap:16px}
.cs{background:#F4F5F3;border-radius:8px;padding:20px 16px 10px;display:flex;flex-direction:column;align-items:center;gap:14px}
.cs .box{position:relative;outline:1px dashed #2539A6;outline-offset:0;padding:12.3px}
.cs .lbl{font-size:8.5px;color:#2539A6;align-self:flex-start}
table{border-collapse:collapse;width:100%}td,th{text-align:left;padding:3.5px 0;border-bottom:1px solid #E1E4E1;font-weight:400}th{color:#555C59;font-size:8.5px;font-weight:600}
.cols{display:grid;grid-template-columns:repeat(6,1fr);gap:7px}
.sw{border-radius:7px;overflow:hidden;border:1px solid #E1E4E1}.sw .c{height:28px}.sw .t{padding:6px 7px}.sw b{font-weight:600}
.sw .t div{color:#555C59;font-size:8.3px}
.pair{display:grid;grid-template-columns:repeat(4,1fr);gap:7px}
.pair .p{height:48px;border-radius:7px;display:flex;align-items:center;justify-content:center;border:1px solid #E1E4E1}
.cap{font-size:8.5px;color:#555C59;margin-top:3px}
.dont{display:grid;grid-template-columns:repeat(8,1fr);gap:7px}
.dont .d{text-align:center}.dont .x{height:58px;background:#F4F5F3;border-radius:7px;display:flex;align-items:center;justify-content:center;position:relative;overflow:hidden}
.dont .x:after{content:"";position:absolute;right:6px;top:6px;width:12px;height:12px;background:linear-gradient(45deg,transparent 44%,#17191A 44%,#17191A 56%,transparent 56%),linear-gradient(-45deg,transparent 44%,#17191A 44%,#17191A 56%,transparent 56%)}
.dont .d div{font-size:8.3px;margin-top:4px;line-height:1.3}
.ft{margin-top:auto;border-top:1px solid #E1E4E1;padding-top:8px;color:#555C59;font-size:8.3px;display:flex;justify-content:space-between;gap:20px}
'''

ver = ''.join(f'<div class="card"><div class="a">{img(kit(n), h)}{"&nbsp;&nbsp;" + "&nbsp;&nbsp;" + img(kit("wordmark-hindi-colour"), 26) if n.startswith("wordmark") else ""}</div><b>{t}</b>{d}</div>' for n, h, t, d in versions)
mn = ''.join(f'<tr><td>{a}</td><td>{b}</td><td>{c}</td></tr>' for a, b, c in mins)
cl = ''.join(f'<div class="sw"><div class="c" style="background:{h}"></div><div class="t"><b>{n}</b><br>{h}<br>RGB {r}<div>{u}</div><div>{p}</div></div></div>' for n, h, r, u, p in colours)
pairs = [('#FFFFFF', 'horizontal-colour', 'White: pen symbol, ink name'), ('#ECEEEB', 'horizontal-colour', 'Steel: same as white'),
         ('#17191A', 'horizontal-colour-dark', 'Ink or dark UI: pen dark symbol, white name'), ('#18246F', 'horizontal-white', 'Pen deep: all white')]
pr = ''.join(f'<div><div class="p" style="background:{bg}">{img(kit(n), 22)}</div><div class="cap">{c}</div></div>' for bg, n, c in pairs)
dn = ''.join(f'<div class="d"><div class="x">{a}</div><div>{c}</div></div>' for a, c in DONTS)

html = f'''<!doctype html><html lang="en"><meta charset="utf-8"><title>VeenaAI logo usage</title><style>{css}</style><div class="pg">
<div class="hd">{img(kit("horizontal-colour"), 30)}<div class="m"><h1>Logo usage</h1>v1.0 · November 2026</div></div>
<p class="lead">The symbol is <b>व</b>, the first letter of वीणा, drawn as a katori hanging from the headline and filled to its level. The white is the room left. Keep the gap between the headline and the loop: without it the letter reads as प.</p>
<div><h2>Versions</h2><div class="ver">{ver}</div></div>
<div class="two">
 <div><h2>Clear space</h2><div class="cs"><div class="box">{img(kit("horizontal-colour"), 44)}</div>
  <span class="lbl">Keep 2u clear on every side (dashed line). u = the headline's thickness, about 1/7 of the symbol's height.</span></div></div>
 <div><h2>Minimum sizes</h2><table><tr><th>Version</th><th>Screen</th><th>Print</th></tr>{mn}</table>
  <div class="cap">Below 24 px use the small cut (veenaai-symbol-small-*.svg). Below 16 px, do not use the logo.</div></div>
</div>
<div><h2>Colour</h2><div class="cols">{cl}</div>
<div class="cap">CMYK values are naive estimates from RGB. Convert with the printer's profile and match a physical Pantone guide before printing. Verdict green, amber and red are never used in the logo.</div></div>
<div><h2>Approved backgrounds</h2><div class="pair">{pr}</div>
<div class="cap">On photographs, use the white version over a calm, dark area only. Never place the logo on verdict colours.</div></div>
<div><h2>Do not</h2><div class="dont">{dn}</div></div>
<div class="ft"><span>Files: design/logo/kit — svg/ (masters), png/, app-icon/ (Xcode AppIcon set, Icon Composer layers), web/ (favicon, manifest). Typeface: Anek Latin and Anek Devanagari, outlined (SIL Open Font License).</span><span>Trademark search pending before launch.</span></div>
</div></html>'''
open(os.path.join(OUT, 'usage-guide.html'), 'w').write(html)
print('wrote', os.path.relpath(os.path.join(OUT, 'usage-guide.html')))
