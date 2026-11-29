"""VeenaAI brand presentation board: ten 1920x1080 slides in one standalone HTML file.
Usage: VEENA_FONTS=<dir with AnekLatin.ttf, AnekDevanagari.ttf> python3 board.py
Writes ../kit/board/board.html. Export PNGs with: node slides.js ../kit/board/board.html ../kit/board/slides
Screens in ../kit/board/assets are real 1x renders of the product boards (design/boards)."""
import os, sys, re, base64, subprocess, tempfile, shutil
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import mark, wordmark

LOGO = os.path.abspath(os.path.join(HERE, '..'))
KIT = os.path.join(LOGO, 'kit')
OUT = os.path.join(KIT, 'board')
ASSETS = os.path.join(OUT, 'assets')
FONTS = os.environ.get('VEENA_FONTS') or os.path.abspath(os.path.join(LOGO, '..', 'fonts'))
TOTAL = 10

PEN, DEEP, PENDARK, INK, STEEL, WHITE = '#2539A6', '#18246F', '#86A8FF', '#17191A', '#ECEEEB', '#FFFFFF'


# ---------------------------------------------------------------- helpers
def b64(data, mime):
    return f'data:{mime};base64,' + base64.b64encode(data if isinstance(data, bytes) else data.encode()).decode()


def ksvg(name, variant):
    return open(os.path.join(KIT, 'svg', f'veenaai-{name}-{variant}.svg')).read()


def kimg(name, variant, h=None, w=None, style='', alt='VeenaAI'):
    size = (f' height="{h}"' if h else '') + (f' width="{w}"' if w else '')
    return f'<img src="{b64(ksvg(name, variant), "image/svg+xml")}"{size} style="display:block;{style}" alt="{alt}">'


def fimg(path, style='', alt=''):
    mime = 'image/png' if path.endswith('.png') else 'image/svg+xml'
    return f'<img src="{b64(open(path, "rb").read(), mime)}" style="display:block;{style}" alt="{alt}">'


def mk(fill, px, cut='main', tight=False, style=''):
    """Inline symbol. tight=True crops to the drawing's box instead of the 256 grid."""
    if tight:
        x0, y0, x1, y1 = mark.BBOX[cut]
        vb, w, h = f'{x0} {y0} {x1-x0} {y1-y0}', px, px * (y1 - y0) / (x1 - x0)
    else:
        vb, w, h = '0 0 256 256', px, px
    return f'<svg viewBox="{vb}" width="{w:.1f}" height="{h:.1f}" style="display:block;{style}" aria-hidden="true">{mark.mark_group(fill, cut)}</svg>'


def icon(px, variant='light', radius=True, extra=''):
    """App icon from the kit's SVG sources, with the iOS mask simulated."""
    src = os.path.join(KIT, 'app-icon', f'app-icon-{variant}.svg')
    r = f'border-radius:{px*0.2237:.1f}px;' if radius else ''
    return f'<img src="{b64(open(src).read(), "image/svg+xml")}" width="{px}" height="{px}" style="display:block;{r}{extra}" alt="VeenaAI app icon">'


def tinted_icon(px, tint='#A9C4DC', bg='#151617'):
    T = 'translate(%.2f %.2f) scale(%.4f)'
    x0, y0, x1, y1 = mark.BBOX['reversed']
    s = 1024 * 0.58 / (x1 - x0)
    t = T % (512 - s * (x0 + x1) / 2 + 6, 512 - s * (y0 + y1) / 2, s)
    return (f'<svg viewBox="0 0 1024 1024" width="{px}" height="{px}" style="display:block;border-radius:{px*0.2237:.1f}px" aria-hidden="true">'
            f'<rect width="1024" height="1024" fill="{bg}"/>{mark.mark_group(tint, "reversed", t)}</svg>')


def dark_icon(px, backdrop='#1E2022'):
    """Dark icon is transparent; iOS supplies the backdrop. Simulated here with a flat backdrop."""
    return f'<div style="width:{px}px;height:{px}px;border-radius:{px*0.2237:.1f}px;background:{backdrop};overflow:hidden">{icon(px, "dark", radius=False)}</div>'


def glyph(ch, h, fill=INK, wght=500):
    d, w, _ = wordmark.outline(ch, font='AnekDevanagari.ttf', size=1000, wght=wght, wdth=90, baseline=1000)
    x0, y0, x1, y1 = wordmark.outline.bounds
    pad = 0
    vw, vh = x1 - x0 + 2 * pad, y1 - y0 + 2 * pad
    return (f'<svg viewBox="{x0-pad:.1f} {y0-pad:.1f} {vw:.1f} {vh:.1f}" height="{h}" width="{h*vw/vh:.1f}" style="display:block" aria-hidden="true">'
            f'<path fill="{fill}" d="{d}"/></svg>')


def render_pngs(jobs):
    """jobs: list of (svg_path, size) -> dict key (basename,size) -> data URI, via render.js (Chromium)."""
    tmp = tempfile.mkdtemp()
    out = {}
    for path, size in jobs:
        subprocess.run(['node', os.path.join(HERE, 'render.js'), tmp, str(size), path], check=True, capture_output=True)
        p = os.path.join(tmp, os.path.basename(path)[:-4] + f'-{size}.png')
        out[(os.path.basename(path), size)] = b64(open(p, 'rb').read(), 'image/png')
    shutil.rmtree(tmp)
    return out


def rgb(hexv):
    h = hexv.lstrip('#')
    return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))


def slide(n, name, body, cls='', title=None, lede=None, dark=False):
    hd = (f'<div class="hd{" on-dark" if dark else ""}"><span>VeenaAI · Brand identity v1.0</span><span>{n:02d} / {TOTAL}</span></div>')
    t = f'<h1>{title}</h1>' if title else ''
    l = f'<p class="lede">{lede}</p>' if lede else ''
    return f'<section class="slide {cls}" data-name="{n:02d}-{name}">{hd}{t}{l}{body}</section>'


# ---------------------------------------------------------------- phone frame + status bar
def status(color='#17191A', time='9:41'):
    return (f'<div class="sbar" style="color:{color}"><span>{time}</span><svg width="74" height="13" viewBox="0 0 74 13" aria-hidden="true">'
            f'<g fill="{color}"><rect x="0" y="8" width="3.2" height="4.5" rx=".8"/><rect x="5" y="6" width="3.2" height="6.5" rx=".8"/>'
            f'<rect x="10" y="3.5" width="3.2" height="9" rx=".8"/><rect x="15" y="1" width="3.2" height="11.5" rx=".8"/>'
            f'<path d="M30 3.6a10 10 0 0 1 13.4 0l-1.6 1.7a7.6 7.6 0 0 0-10.2 0zM32.8 6.6a6 6 0 0 1 7.8 0l-1.6 1.7a3.6 3.6 0 0 0-4.6 0zM36.7 10.6l-1.7-1.8a2.5 2.5 0 0 1 3.4 0z"/>'
            f'<rect x="50" y="1.5" width="21" height="10" rx="3" fill="none" stroke="{color}" stroke-opacity=".45"/><rect x="52" y="3.5" width="15" height="6" rx="1.6"/>'
            f'<rect x="72" y="4.8" width="1.6" height="3.6" rx=".8" fill-opacity=".45"/></g></svg></div>')


def phone(screen_html, scale, bg='#000'):
    w, h = 390 + 22, 844 + 22
    return (f'<div class="phwrap" style="width:{w*scale:.0f}px;height:{h*scale:.0f}px"><div class="phone" style="transform:scale({scale})">'
            f'<div class="screen" style="background:{bg}">{screen_html}<div class="island"></div><div class="homebar"></div></div></div></div>')


# ---------------------------------------------------------------- CSS
CSS = """
@font-face{font-family:AnekL;src:url('FONTS/AnekLatin.ttf') format('truetype');font-weight:100 800;font-stretch:75% 125%}
@font-face{font-family:AnekD;src:url('FONTS/AnekDevanagari.ttf') format('truetype');font-weight:100 800;font-stretch:75% 125%}
:root{--ink:#17191A;--ink2:#555C59;--ink3:#666D6A;--rule:#DCE0DD;--ground:#ECEEEB;--s2:#F4F5F3;--pen:#2539A6;--deep:#18246F;--pd:#86A8FF}
*{box-sizing:border-box}
body{margin:0;background:#9AA19D;font-family:AnekL,'Anek Latin',AnekD,'Anek Devanagari',sans-serif;color:var(--ink);-webkit-font-smoothing:antialiased}
.slide{width:1920px;height:1080px;position:relative;overflow:hidden;background:var(--ground);margin:0 auto 48px;font-stretch:100%}
.hd{position:absolute;left:96px;right:96px;top:52px;display:flex;justify-content:space-between;font-size:17px;color:var(--ink2);letter-spacing:.01em}
.hd.on-dark{color:rgba(255,255,255,.62)}
h1{position:absolute;left:96px;top:102px;margin:0;font-size:56px;line-height:1.04;font-weight:600;font-stretch:90%;letter-spacing:-.012em;max-width:1240px}
.lede{position:absolute;left:96px;top:178px;margin:0;font-size:22px;line-height:1.45;color:var(--ink2);max-width:1040px}
.card{background:#fff;border-radius:22px;position:absolute}
.lab{font-size:13px;letter-spacing:.07em;text-transform:uppercase;color:var(--ink3);font-weight:500}
.cap{font-size:17px;line-height:1.4;color:var(--ink2)}
.cap b{color:var(--ink);font-weight:600}
.big{font-size:26px;line-height:1.3;font-weight:600;font-stretch:90%}
.hi{font-family:AnekD,'Anek Devanagari',sans-serif;line-height:1}
.num{display:inline-flex;align-items:center;justify-content:center;width:30px;height:30px;border-radius:50%;background:var(--pen);color:#fff;font-size:16px;font-weight:600;flex:none}
.num.w{background:#fff;color:var(--pen);box-shadow:0 0 0 1.5px var(--pen)}
.phwrap{position:relative}
.phone{width:412px;height:866px;border-radius:64px;background:#0E0F10;padding:11px;transform-origin:0 0;position:absolute;left:0;top:0;box-shadow:0 30px 60px rgba(23,25,26,.18)}
.screen{width:390px;height:844px;border-radius:53px;overflow:hidden;position:relative}
.island{position:absolute;top:11px;left:133px;width:124px;height:36px;border-radius:20px;background:#000;z-index:20}
.homebar{position:absolute;bottom:8px;left:128px;width:134px;height:5px;border-radius:3px;background:rgba(0,0,0,.85);z-index:20}
.sbar{position:absolute;top:0;left:0;right:0;height:54px;display:flex;align-items:center;justify-content:space-between;padding:4px 30px 0 44px;font-size:17px;font-weight:600;z-index:15}
.mlab{display:flex;gap:12px;align-items:baseline;font-size:18px;color:var(--ink2)}
.mlab .k{font-weight:600;color:var(--ink);font-size:20px;font-stretch:90%}
.sample{display:inline-block;font-size:12px;letter-spacing:.06em;text-transform:uppercase;color:var(--pen);border:1.5px solid var(--pen);border-radius:999px;padding:2px 9px 1px;font-weight:600;vertical-align:middle}
"""


# ---------------------------------------------------------------- slides
def s01():
    body = (f'<div style="position:absolute;left:0;top:0;width:1920px;height:1080px;background:{DEEP}"></div>'
            f'<div style="position:absolute;left:1086px;top:190px">{mk(WHITE, 700, "main")}</div>'
            f'<div style="position:absolute;left:120px;top:404px">{kimg("horizontal-bilingual", "white", h=150)}</div>'
            f'<div style="position:absolute;left:120px;top:604px;width:560px;height:1.5px;background:rgba(255,255,255,.28)"></div>'
            f'<div style="position:absolute;left:120px;top:632px;color:#fff;font-size:28px;font-weight:500;font-stretch:90%">Brand identity v1.0 · November 2026</div>'
            f'<div style="position:absolute;left:120px;top:676px;color:rgba(255,255,255,.66);font-size:20px">Logo, lockups, colour, app icon and applications</div>')
    return slide(1, 'cover', body, dark=True)


def s02():
    S = 470
    s = S / 256
    g = mark.CUTS['main']
    markers = [  # (x, y, number, style) in grid units
        (g['x1'] + 14, g['bar_y'] + g['bar_h'] / 2, 1, ''),
        (g['x0'] - 16, g['rim_y'] + g['rim_h'] / 2, 2, ''),
        (g['cx'], (g['rim_y'] + g['rim_h'] + g['level']) / 2, 3, ''),
        (g['cx'], (g['level'] + g['rim_y'] + g['ryo']) / 2 - 4, 4, ' w'),
    ]
    mh = ''.join(f'<span class="num{st}" style="position:absolute;left:{x*s-15:.0f}px;top:{y*s-15:.0f}px">{n}</span>' for x, y, n, st in markers)
    items = [
        ('The headline', 'The <span class="hi">शिरोरेखा</span>, the line every Hindi word hangs from. It is also the line the meal is measured against.'),
        ('The loop’s own rim', 'In व the loop closes under the headline with a gap. That gap is what keeps it from reading as प.'),
        ('The room left', 'The white counter: what today still has room for.'),
        ('Filled to your level', 'The solid base: the katori, filled exactly to the line your doctor set.'),
    ]
    lst = ''.join(f'<div style="display:flex;gap:16px;margin-bottom:30px"><span class="num{" w" if i == 3 else ""}">{i+1}</span>'
                  f'<div><div style="font-size:21px;font-weight:600;font-stretch:90%;margin-bottom:3px">{t}</div><div class="cap">{d}</div></div></div>'
                  for i, (t, d) in enumerate(items))
    pa = glyph('प', 150)
    va = glyph('व', 150)
    body = (
        # left: the glyph
        f'<div class="card" style="left:96px;top:300px;width:400px;height:640px">'
        f'<div class="lab" style="position:absolute;left:32px;top:30px">The letter</div>'
        f'<div style="position:absolute;left:0;right:0;top:120px;display:flex;justify-content:center">{glyph("व", 330)}</div>'
        f'<div class="cap" style="position:absolute;left:32px;right:32px;bottom:30px"><b class="hi" style="font-weight:600">व</b> (va), the first letter of <span class="hi">वीणा</span>, set in Anek Devanagari, the product’s Hindi titling face.</div></div>'
        # middle: the mark with markers
        f'<div class="card" style="left:520px;top:300px;width:640px;height:640px">'
        f'<div class="lab" style="position:absolute;left:32px;top:30px">The symbol</div>'
        f'<div style="position:absolute;left:{(640-S)/2:.0f}px;top:118px;width:{S}px;height:{S}px">{mk(PEN, S)}{mh}</div>'
        f'<div class="cap" style="position:absolute;left:32px;right:32px;bottom:30px">The same letter, drawn as a katori hanging from the headline and filled to its level.</div></div>'
        # right: meaning + pa vs va
        f'<div style="position:absolute;left:1210px;top:306px;width:614px">{lst}</div>'
        f'<div class="card" style="left:1210px;top:780px;width:614px;height:160px;display:flex;align-items:center;gap:26px;padding:0 30px">'
        f'<div style="display:flex;flex-direction:column;align-items:center;gap:6px">{glyph("प", 84, "#9AA19D")}<span class="lab">pa</span></div>'
        f'<div style="display:flex;flex-direction:column;align-items:center;gap:6px">{glyph("व", 84)}<span class="lab">va</span></div>'
        f'<div class="cap" style="font-size:16px">In <span class="hi">प</span> the bowl opens straight into the headline. In <span class="hi">व</span> the loop has its own top, below the line. The symbol keeps that gap, so Hindi readers see व at a glance.</div></div>')
    return slide(2, 'the-idea', body, title='व is a katori.',
                 lede='The first letter of वीणा, drawn as the bowl every Indian meal is served and measured in.'.replace('वीणा', '<span class="hi">वीणा</span>'))


def s03():
    g = mark.CUTS['main']
    k = 2.55
    vb_w, vb_h = 420, 270
    grid = []
    for i in range(0, 257, 8):
        c = '#D3D8D4' if i % 32 == 0 else '#E6E9E6'
        grid.append(f'<line x1="{i}" y1="0" x2="{i}" y2="256" stroke="{c}" stroke-width=".35"/><line x1="0" y1="{i}" x2="256" y2="{i}" stroke="{c}" stroke-width=".35"/>')
    guides = [42, 66, 86, 107, 150, 211, 214]
    gl = ''.join(f'<line x1="-4" y1="{y}" x2="268" y2="{y}" stroke="{INK}" stroke-width=".35" stroke-dasharray="1.6 1.4" opacity=".55"/>' for y in guides)
    dims = [(42, 66, '24', 'headline = u, the system unit'), (66, 86, '20', 'gap: the loop hangs below the line'),
            (86, 107, '21', 'the loop’s rim'), (107, 150, '43', 'room left (the white counter)'), (150, 214, '64', 'filled base; level at 150')]
    dl = []
    for a, b, v, t in dims:
        dl.append(f'<path d="M272 {a+.6}V{b-.6}M270 {a+.6}H274M270 {b-.6}H274" stroke="{PEN}" stroke-width=".55" fill="none"/>'
                  f'<text x="279" y="{(a+b)/2+2:.1f}" font-size="5.6" fill="{INK}" font-weight="600">{v}</text>'
                  f'<text x="291" y="{(a+b)/2+2:.1f}" font-size="5.2" fill="#555C59">{t}</text>')
    dl.append(f'<text x="279" y="222" font-size="5.2" fill="#555C59"><tspan font-weight="600" fill="{INK}">3</tspan>  overshoot: the round bowl (214) dips below the stem (211)</text>')
    # horizontal dims under the drawing
    hy = 226
    dl.append(f'<path d="M{g["stem_x"]+.5} {hy}H{g["stem_x"]+g["stem_w"]-.5}M{g["stem_x"]+.5} {hy-2}V{hy+2}M{g["stem_x"]+g["stem_w"]-.5} {hy-2}V{hy+2}" stroke="{PEN}" stroke-width=".55"/>'
              f'<text x="{g["stem_x"]+g["stem_w"]/2}" y="{hy+8}" font-size="5.2" text-anchor="middle" fill="#555C59"><tspan font-weight="600" fill="{INK}">25</tspan> stem</text>')
    dl.append(f'<path d="M{g["x0"]+.5} {hy+16}H{g["x1"]-.5}M{g["x0"]+.5} {hy+14}V{hy+18}M{g["x1"]-.5} {hy+14}V{hy+18}" stroke="{PEN}" stroke-width=".55"/>'
              f'<text x="128" y="{hy+23}" font-size="5.2" text-anchor="middle" fill="#555C59"><tspan font-weight="600" fill="{INK}">212</tspan> headline, x 22 to 234</text>')
    svg = (f'<svg viewBox="-6 -6 {vb_w} {vb_h+6}" width="{(vb_w)*k:.0f}" height="{(vb_h+6)*k:.0f}" style="display:block;font-family:AnekL,sans-serif" aria-label="Construction of the symbol on a 256-unit grid">'
           f'<rect x="0" y="0" width="256" height="256" fill="#fff"/>{"".join(grid)}<rect x="0" y="0" width="256" height="256" fill="none" stroke="#C4CAC6" stroke-width=".5"/>'
           f'{mark.mark_group(PEN, "main")}{gl}{"".join(dl)}</svg>')
    # small cut with 16-unit pixel grid
    pix = ''.join(f'<line x1="{i}" y1="0" x2="{i}" y2="256" stroke="#fff" stroke-width="1" opacity=".6"/><line x1="0" y1="{i}" x2="256" y2="{i}" stroke="#fff" stroke-width="1" opacity=".6"/>' for i in range(16, 256, 16))
    small = (f'<svg viewBox="0 0 256 256" width="150" height="150" style="display:block" aria-hidden="true"><rect width="256" height="256" fill="#fff"/>'
             f'{mark.mark_group(PEN, "small")}{pix}<rect width="256" height="256" fill="none" stroke="#DCE0DD" stroke-width="2"/></svg>')
    cuts = [
        (f'<div style="background:#fff;border-radius:14px;padding:12px">{mk(INK, 126, "main")}</div>', 'Main', 'Everything from 24 px up: the app, print, signage.'),
        (f'<div style="background:{INK};border-radius:14px;padding:12px">{mk(WHITE, 126, "reversed")}</div>', 'Reversed', 'Light on dark. Every stroke one unit thinner, so the mark does not bloom.'),
        (f'<div style="background:#fff;border-radius:14px;padding:0">{small}</div>', 'Small', '16 to 24 px only. Snapped to a 16-unit grid: wider gap under the headline, taller counter.'),
    ]
    rows = ''.join(f'<div style="display:flex;gap:26px;align-items:center;margin-bottom:26px">{c}<div><div class="big" style="font-size:24px;margin-bottom:6px">{t}</div><div class="cap">{d}</div></div></div>' for c, t, d in cuts)
    body = (f'<div class="card" style="left:96px;top:270px;width:1130px;height:740px;padding:24px 0 0 36px">{svg}</div>'
            f'<div style="position:absolute;left:1270px;top:276px;width:560px">{rows}'
            f'<div class="cap" style="border-top:1.5px solid var(--rule);padding-top:18px">Every measurement on this page is in grid units of a 256 square. <b>u = 24</b>, the headline’s thickness, sets spacing and clear space everywhere else.</div></div>')
    return slide(3, 'construction', body, title='Construction',
                 lede='Straight headline and stem, one half-ellipse bowl, and one counter cut at the fill level.')


def guided_horizontal(h):
    s = ksvg('horizontal', 'colour')
    vb = [float(v) for v in re.search(r'viewBox="([^"]+)"', s).group(1).split()]
    x, y, w, hh = vb
    lv = mark.CUTS['main']['level']
    pad = 30
    nvb = (x - pad, y - 18, w + 2 * pad, hh + 36)
    lines = (f'<line x1="{x-pad}" x2="{x+w+pad}" y1="{y}" y2="{y}" stroke="{PEN}" stroke-width="1.6" stroke-dasharray="7 6"/>'
             f'<line x1="{x-pad}" x2="{x+w+pad}" y1="{lv}" y2="{lv}" stroke="{PEN}" stroke-width="1.6" stroke-dasharray="7 6"/>')
    inner = s.split('</title>', 1)[1].rsplit('</svg>', 1)[0]
    scale = h / nvb[3]
    return (f'<svg viewBox="{nvb[0]:.1f} {nvb[1]:.1f} {nvb[2]:.1f} {nvb[3]:.1f}" height="{h}" width="{nvb[2]*scale:.0f}" style="display:block" aria-label="Horizontal lockup with alignment guides">'
            f'{inner}{lines}</svg>'), scale, nvb


def s04():
    gsvg, sc, nvb = guided_horizontal(250)
    top_y = (42 - nvb[1]) * sc
    lv_y = (mark.CUTS['main']['level'] - nvb[1]) * sc
    body = (
        f'<div class="card" style="left:96px;top:270px;width:1130px;height:400px">'
        f'<div class="lab" style="position:absolute;left:32px;top:28px">Horizontal · primary</div>'
        f'<div style="position:absolute;left:60px;top:84px">{gsvg}'
        f'<div style="position:absolute;right:-6px;top:{top_y-30:.0f}px;font-size:15px;color:var(--pen);font-weight:600">cap top = headline top</div>'
        f'<div style="position:absolute;right:-6px;top:{lv_y+8:.0f}px;font-size:15px;color:var(--pen);font-weight:600">baseline = fill level</div></div>'
        f'<div class="cap" style="position:absolute;left:32px;right:32px;bottom:26px">The name hangs from the same line as the symbol and sits on the katori’s fill level. Gap between symbol and name: 1.75u.</div></div>'
        f'<div class="card" style="left:1250px;top:270px;width:574px;height:400px">'
        f'<div class="lab" style="position:absolute;left:32px;top:28px">Stacked</div>'
        f'<div style="position:absolute;left:0;right:0;top:78px;display:flex;justify-content:center">{kimg("stacked", "colour", h=250)}</div></div>'
        f'<div class="card" style="left:96px;top:694px;width:660px;height:316px">'
        f'<div class="lab" style="position:absolute;left:32px;top:28px">Bilingual horizontal</div>'
        f'<div style="position:absolute;left:52px;top:96px">{kimg("horizontal-bilingual", "colour", h=150)}</div>'
        f'<div class="cap" style="position:absolute;left:32px;right:32px;bottom:22px;font-size:15px">Latin cap height = Devanagari headline height (0.639 em in Anek).</div></div>'
        f'<div class="card" style="left:780px;top:694px;width:446px;height:316px">'
        f'<div class="lab" style="position:absolute;left:32px;top:28px">Bilingual stacked</div>'
        f'<div style="position:absolute;left:0;right:0;top:64px;display:flex;justify-content:center">{kimg("stacked-bilingual", "colour", h=226)}</div></div>'
        f'<div class="card" style="left:1250px;top:694px;width:574px;height:316px">'
        f'<div class="lab" style="position:absolute;left:32px;top:28px">Wordmarks</div>'
        f'<div style="position:absolute;left:40px;top:112px;display:flex;align-items:flex-end;gap:40px">{kimg("wordmark", "colour", h=58)}{kimg("wordmark-hindi", "colour", h=76)}</div>'
        f'<div class="cap" style="position:absolute;left:32px;right:32px;bottom:22px;font-size:15px">Outlined Anek Latin 600 and Anek Devanagari 500 (OFL). Use a wordmark alone only where the symbol already appears nearby.</div></div>')
    return slide(4, 'lockups', body, title='Lockups',
                 lede='One horizontal, one stacked, each in English and bilingual. Clear space and minimum sizes are in the usage guide.')


def s05():
    sw = [('Pen', PEN, 'Symbol on light. The product’s action colour.'), ('Pen deep', DEEP, 'App icon, bands, covers.'),
          ('Pen dark', PENDARK, 'Symbol on dark backgrounds.'), ('Ink', INK, 'Wordmark and text.'),
          ('Steel', STEEL, 'Quiet backgrounds.'), ('White', WHITE, 'Reversed logo; paper.')]
    cards = ''
    for i, (n, c, role) in enumerate(sw):
        x = 96 + i * 292
        border = 'box-shadow:inset 0 0 0 1.5px #DCE0DD;' if c in (WHITE, STEEL) else ''
        r, g, b = rgb(c)
        cards += (f'<div class="card" style="left:{x}px;top:270px;width:268px;height:400px;overflow:hidden">'
                  f'<div style="height:200px;background:{c};{border}border-radius:22px 22px 0 0"></div>'
                  f'<div style="padding:20px 22px"><div class="big" style="font-size:24px">{n}</div>'
                  f'<div style="font-size:17px;margin-top:8px;font-variant-numeric:tabular-nums">{c.upper()}<br><span style="color:var(--ink2)">RGB {r} {g} {b}</span></div>'
                  f'<div class="cap" style="font-size:15px;margin-top:10px">{role}</div></div></div>')
    ex = [(WHITE, 'colour', 'Colour on white', False), (INK, 'colour-dark', 'Colour on dark', False),
          (STEEL, 'pen', 'One colour: pen, on steel', True), (DEEP, 'white', 'Reversed on pen deep', False)]
    exh = ''
    for i, (bg, v, lab, br) in enumerate(ex):
        x = 96 + i * 366
        bd = 'box-shadow:inset 0 0 0 1.5px #C4CAC6;' if br else ''
        col = 'rgba(255,255,255,.7)' if bg in (INK, DEEP) else 'var(--ink2)'
        exh += (f'<div style="position:absolute;left:{x}px;top:694px;width:342px;height:240px;border-radius:22px;background:{bg};{bd}">'
                f'<div style="position:absolute;left:0;right:0;top:78px;display:flex;justify-content:center">{kimg("horizontal", v, h=60)}</div>'
                f'<div style="position:absolute;left:24px;bottom:18px;font-size:15px;color:{col}">{lab}</div></div>')
    reserved = ''.join(f'<span style="display:inline-block;width:34px;height:34px;border-radius:9px;background:{c};margin-right:8px;vertical-align:middle;position:relative">'
                       f'<svg width="34" height="34" viewBox="0 0 34 34" style="position:absolute;left:0;top:0"><path d="M6 28L28 6" stroke="#fff" stroke-width="3" stroke-linecap="round"/></svg></span>'
                       for c in ('#1E9A5C', '#E19A0C', '#DC3B2E'))
    body = (cards + exh +
            f'<div class="card" style="left:1560px;top:694px;width:264px;height:240px;padding:24px">'
            f'<div style="margin-bottom:14px">{reserved}</div>'
            f'<div style="font-size:18px;font-weight:600;font-stretch:90%;line-height:1.25;margin-bottom:6px">Never in the logo</div>'
            f'<div class="cap" style="font-size:15px">Verdict green, amber and red belong to verdicts only, and so do the four verdict shapes.</div></div>'
            f'<div class="cap" style="position:absolute;left:96px;top:958px;font-size:15px;width:1400px">All six colours come from the product tokens (design/tokens.json). Print values: match pen and pen deep to a physical Pantone guide and proof before printing.</div>')
    return slide(5, 'colour', body, title='Colour',
                 lede='The logo uses the product’s pen blue and steel, nothing new. One colour first; colour is an addition.')


def s06():
    big = 300
    sizes = [(180, '60 pt @3x'), (120, '60 pt @2x'), (87, '29 pt @3x'), (80, '40 pt @2x'), (60, '20 pt @3x'), (58, '29 pt @2x'), (40, '20 pt @2x'), (29, '29 pt @1x')]
    ladder = ''.join(f'<div style="display:flex;flex-direction:column;align-items:center;gap:10px">{icon(s)}<span style="font-size:14px;color:var(--ink2);white-space:nowrap">{s} · {l}</span></div>' for s, l in sizes)
    body = (
        f'<div class="card" style="left:96px;top:270px;width:560px;height:440px;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:22px">'
        f'{icon(big, extra="box-shadow:0 12px 30px rgba(24,36,111,.25)")}<div class="cap"><b>Light</b> · white mark on pen deep</div></div>'
        f'<div style="position:absolute;left:680px;top:270px;width:560px;height:440px;border-radius:22px;background:#0B0C0D;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:22px">'
        f'{dark_icon(big)}<div class="cap" style="color:rgba(255,255,255,.72)"><b style="color:#fff">Dark</b> · pen-dark mark, transparent; iOS supplies the backdrop</div></div>'
        f'<div style="position:absolute;left:1264px;top:270px;width:560px;height:440px;border-radius:22px;background:#0B0C0D;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:22px">'
        f'{tinted_icon(big)}<div class="cap" style="color:rgba(255,255,255,.72)"><b style="color:#fff">Tinted</b> · delivered greyscale, shown with a sample tint</div></div>'
        f'<div class="card" style="left:96px;top:734px;width:1728px;height:276px;padding:0 44px;display:flex;align-items:center;justify-content:space-between">{ladder}</div>')
    return slide(6, 'app-icon', body, title='App icon',
                 lede='One 1024 master per appearance in the Xcode asset catalog. For iOS 26, the background and mark ship as two layers for Icon Composer.')


# ---------------------------------------------------------------- mockups
GREYS = ['#E4E6E3', '#CDD1CE', '#BBC1BD', '#D7DAD7', '#C3C8C4', '#DDE0DD', '#B4BAB6', '#CFD3D0']


def home_screen(mode='light'):
    wall = {'light': '#9C6B53', 'dark': '#3A2A22', 'tinted': '#2A2523'}[mode]
    xs = [28, 118.5, 209, 299.5]
    out = [f'<div style="position:absolute;inset:0;background:{wall}"></div>', status('#fff')]
    k = 0
    for r in range(6):
        for c in range(4):
            x, y = xs[c], 74 + r * 98
            if (r, c) == (1, 1):
                ic = icon(62) if mode == 'light' else (dark_icon(62, '#1E2022') if mode == 'dark' else tinted_icon(62))
                out.append(f'<div style="position:absolute;left:{x}px;top:{y}px">{ic}</div>'
                           f'<div style="position:absolute;left:{x-14}px;top:{y+67}px;width:90px;text-align:center;color:#fff;font-size:12px;font-weight:500;letter-spacing:.01em">VeenaAI</div>')
            else:
                col = GREYS[k % len(GREYS)] if mode == 'light' else ('#3B3E3D' if mode == 'dark' else '#1F2021')
                out.append(f'<div style="position:absolute;left:{x}px;top:{y}px;width:62px;height:62px;border-radius:14px;background:{col}"></div>'
                           f'<div style="position:absolute;left:{x+13}px;top:{y+72}px;width:36px;height:5px;border-radius:3px;background:rgba(255,255,255,.55)"></div>')
                k += 1
    out.append('<div style="position:absolute;left:150px;top:690px;width:90px;height:30px;border-radius:15px;background:rgba(255,255,255,.22);color:#fff;font-size:14px;display:flex;align-items:center;justify-content:center">Search</div>')
    out.append('<div style="position:absolute;left:12px;top:738px;width:366px;height:90px;border-radius:36px;background:rgba(255,255,255,.22)"></div>')
    for c in range(4):
        col = GREYS[(c + 3) % len(GREYS)] if mode == 'light' else ('#3B3E3D' if mode == 'dark' else '#1F2021')
        out.append(f'<div style="position:absolute;left:{xs[c]}px;top:752px;width:62px;height:62px;border-radius:14px;background:{col}"></div>')
    return ''.join(out)


def home_crop(mode, label):
    # a 2x2 cluster around the icon, at 1.35x
    return (f'<div style="display:flex;flex-direction:column;gap:10px"><div style="width:230px;height:206px;border-radius:20px;overflow:hidden;position:relative">'
            f'<div style="position:absolute;left:{-64.5*1.35:.1f}px;top:{-130*1.35:.1f}px;width:390px;height:844px;transform:scale(1.35);transform-origin:0 0">{home_screen(mode)}</div></div>'
            f'<div style="font-size:15px;color:var(--ink2)">{label}</div></div>')


def appstore():
    shots = [('today-light.png', 'Your day as a thali'), ('verdict-less-light.png', 'One answer, every condition'), ('voice-light.png', 'Say it in Hindi or English')]
    strip = ''.join(f'<div style="width:280px;height:430px;border-radius:22px;overflow:hidden;background:{DEEP}">'
                    f'<div style="height:74px;display:flex;align-items:center;justify-content:center;color:#fff;font-size:18px;font-weight:600;font-stretch:90%;padding:0 14px;text-align:center;line-height:1.15">{t}</div>'
                    f'<div style="padding:0 24px">{fimg(os.path.join(ASSETS, f), "width:232px;border-radius:20px 20px 0 0")}</div></div>' for f, t in shots)
    return (f'<div style="position:absolute;inset:0;padding:40px 44px">'
            f'<div style="display:flex;gap:28px;align-items:center">{icon(150, extra="box-shadow:0 0 0 1px rgba(23,25,26,.08)")}'
            f'<div><div style="font-size:40px;font-weight:600;font-stretch:90%;line-height:1">VeenaAI</div>'
            f'<div style="font-size:20px;color:var(--ink2);margin-top:8px">One answer for every meal <span class="sample" style="margin-left:8px">sample copy</span></div>'
            f'<div style="margin-top:18px;display:flex;gap:14px;align-items:center"><span style="background:{PEN};color:#fff;font-weight:600;font-size:17px;border-radius:999px;padding:7px 26px">Get</span>'
            f'<span style="font-size:14px;color:var(--ink3)">In-app purchases</span></div></div></div>'
            f'<div style="display:flex;gap:0;margin-top:26px;border-top:1px solid var(--rule);border-bottom:1px solid var(--rule)">'
            + ''.join(f'<div style="flex:1;padding:12px 0;text-align:center;border-left:{"0" if i == 0 else "1px solid var(--rule)"}"><div class="lab" style="font-size:11px">{a}</div><div style="font-size:17px;font-weight:600;margin-top:3px">{b}</div></div>'
                      for i, (a, b) in enumerate([('Category', 'Health & Fitness'), ('Languages', 'English, हिन्दी'), ('Devices', 'iPhone, iPad')]))
            + f'</div><div style="display:flex;gap:18px;margin-top:26px;height:430px;overflow:hidden">{strip}</div></div>')


def notes():
    note = lambda title, when, text, ts: (
        f'<div style="margin:0 12px 10px;border-radius:24px;background:rgba(242,243,241,.88);padding:13px 15px;display:flex;gap:12px;align-items:flex-start">'
        f'<div style="flex:none;margin-top:1px">{icon(38)}</div><div style="flex:1;min-width:0">'
        + (f'<div style="font-size:12px;font-weight:600;color:#6B4E16;letter-spacing:.01em;margin-bottom:1px">TIME SENSITIVE</div>' if ts else '')
        + f'<div style="display:flex;justify-content:space-between;font-size:15px;font-weight:600;color:#17191A"><span>{title}</span><span style="font-weight:400;color:#666D6A;font-size:13px">{when}</span></div>'
        f'<div style="font-size:15px;color:#17191A;line-height:1.3;margin-top:1px">{text}</div></div></div>')
    return note("Medicine reminder", "now", "Time for your 8:00 AM medicines.", True) + note("Evening summary", "Yesterday", "Your evening summary is ready.", False)


def lock_screen():
    return (f'<div style="position:absolute;inset:0;background:#46524E"></div>{status("#fff", "")}'
            f'<div style="position:absolute;top:76px;left:0;right:0;text-align:center;color:rgba(255,255,255,.92);font-size:21px;font-weight:500">Thursday 26 November</div>'
            f'<div style="position:absolute;top:96px;left:0;right:0;text-align:center;color:#fff;font-size:104px;font-weight:600;line-height:1.1;font-stretch:100%;letter-spacing:-.01em">8:00</div>'
            f'<div style="position:absolute;left:0;right:0;top:548px">{notes()}</div>'
            f'<div style="position:absolute;left:46px;bottom:52px;width:50px;height:50px;border-radius:25px;background:rgba(255,255,255,.18)"></div>'
            f'<div style="position:absolute;right:46px;bottom:52px;width:50px;height:50px;border-radius:25px;background:rgba(255,255,255,.18)"></div>')


def seg(scale=1.0, hindi=False):
    on = f'background:#fff;color:#17191A;border-radius:10px;'
    off = 'color:#fff;'
    return (f'<div style="display:inline-flex;padding:3px;border-radius:13px;background:rgba(255,255,255,.14);font-size:{15*scale:.0f}px;font-weight:600">'
            f'<span style="{off if hindi else on}padding:{7*scale:.0f}px {20*scale:.0f}px">English</span>'
            f'<span class="hi" style="{on if hindi else off}padding:{7*scale:.0f}px {20*scale:.0f}px;font-weight:500;line-height:1.2">हिन्दी</span></div>')


def welcome():
    # the real Welcome render, which already carries the white bilingual lockup (boards rebuilt with the kit)
    return fimg(os.path.join(ASSETS, 'welcome-light.png'), 'position:absolute;left:0;top:0;width:390px;height:844px')


def a4():
    row = lambda a, b: f'<div style="display:flex;justify-content:space-between;padding:7px 0;border-bottom:.75px solid #DCE0DD;font-size:11.5px"><span>{a}</span><span style="color:#555C59;text-align:right">{b}</span></div>'
    vglyph = lambda c, sh: f'<span style="display:inline-block;width:10px;height:10px;background:{c};{sh};margin-right:5px;vertical-align:-1px"></span>'
    return (f'<div style="position:absolute;inset:0;padding:42px 46px;font-size:12px;line-height:1.4;color:#17191A">'
            f'<div style="display:flex;justify-content:space-between;align-items:flex-start">{kimg("horizontal", "colour", h=30)}'
            f'<div style="text-align:right;font-size:10.5px;color:#555C59;line-height:1.45">Doctor visit summary<br>Prepared 1 December 2026</div></div>'
            f'<div style="height:1.5px;background:{PEN};margin:18px 0 20px"></div>'
            f'<div style="display:flex;justify-content:space-between;align-items:baseline"><div style="font-size:21px;font-weight:600;font-stretch:90%">Visit with Dr Mehta, nephrology</div><span class="sample" style="font-size:9px">Sample data</span></div>'
            f'<div style="color:#555C59;margin-top:2px">Wednesday, 2 December 2026, 10:30 AM</div>'
            f'<div style="margin-top:16px;background:#F4F5F3;border-radius:8px;padding:12px 14px;display:grid;grid-template-columns:1fr 1fr;gap:4px 18px;font-size:11.5px">'
            f'<div><span style="color:#555C59">Patient</span><br><b style="font-weight:600">Kamla Patel</b>, 62, Ahmedabad</div>'
            f'<div><span style="color:#555C59">Conditions</span><br>Diabetes, kidney disease, high blood pressure</div>'
            f'<div style="grid-column:1/3;margin-top:4px"><span style="color:#555C59">Medicines</span><br>Metformin 500 mg · Amlodipine 5 mg · Atorvastatin 10 mg</div></div>'
            f'<div style="font-size:13px;font-weight:600;margin:18px 0 6px">Since 12 October: 58 meals checked</div>'
            f'<div style="font-size:11.5px">{vglyph("#16794A", "border-radius:50%")}41 Go ahead &nbsp; {vglyph("#8F5300", "transform:rotate(45deg) scale(.8)")}14 Have less &nbsp; {vglyph("#B3261E", "clip-path:polygon(30% 0,70% 0,100% 30%,100% 70%,70% 100%,30% 100%,0 70%,0 30%)")}3 Skip today</div>'
            f'<div style="margin-top:12px">{row("Potassium from food", "Under budget on 41 of 47 days")}{row("Blood pressure", "Steady, around 142/88")}{row("Fasting glucose", "148 in October, 142 on 9 November")}{row("Blood potassium", "5.2 mmol/L on 9 November, above range")}</div>'
            f'<div style="font-size:13px;font-weight:600;margin:18px 0 6px">Questions for Dr Mehta</div>'
            f'<div style="font-size:11.5px;line-height:1.6">1. Is coconut water ever okay for me?<br>2. When is my next blood test?</div>'
            f'<div style="font-size:13px;font-weight:600;margin:18px 0 4px">Doctor’s notes</div>'
            + ''.join('<div style="height:26px;border-bottom:.75px solid #C4CAC6"></div>' for _ in range(5)) +
            f'<div style="position:absolute;left:46px;right:46px;bottom:30px;display:flex;justify-content:space-between;align-items:center;font-size:9.5px;color:#666D6A;border-top:.75px solid #DCE0DD;padding-top:10px">'
            f'<span>Made in VeenaAI from logged meals and readings. Targets are set by the doctor.</span><span style="display:flex;align-items:center;gap:6px">{mk(PEN, 14, "small")}Page 1 of 1</span></div></div>')


def qr(px):
    f = lambda x, y: (f'<rect x="{x}" y="{y}" width="7" height="7" fill="{INK}"/><rect x="{x+1}" y="{y+1}" width="5" height="5" fill="#fff"/><rect x="{x+2}" y="{y+2}" width="3" height="3" fill="{INK}"/>')
    return (f'<svg viewBox="0 0 25 25" width="{px}" height="{px}" style="display:block" aria-label="QR code placeholder"><rect width="25" height="25" fill="#fff"/>'
            f'{f(0,0)}{f(18,0)}{f(0,18)}<rect x="9" y="9" width="7" height="7" rx="1" fill="#E6E9E6"/>'
            f'<text x="12.5" y="13.9" font-size="2.6" text-anchor="middle" fill="#555C59" font-family="AnekL,sans-serif">QR</text></svg>')


def referral():
    W, H = 476, 308   # 85 x 55 mm at 5.6 px/mm
    front = (f'<div style="width:{W}px;height:{H}px;border-radius:16px;background:{DEEP};position:relative;box-shadow:0 18px 40px rgba(23,25,26,.16)">'
             f'<div style="position:absolute;left:0;right:0;top:88px;display:flex;justify-content:center">{kimg("horizontal-bilingual", "white", h=112)}</div></div>')
    back = (f'<div style="width:{W}px;height:{H}px;border-radius:16px;background:#fff;position:relative;box-shadow:0 18px 40px rgba(23,25,26,.12);padding:28px 30px">'
            f'<div style="display:flex;justify-content:space-between"><div>{mk(PEN, 40, "main", tight=True)}</div><span class="sample" style="font-size:10px;height:20px">sample copy</span></div>'
            f'<div style="position:absolute;left:30px;top:96px;width:250px">'
            f'<div style="font-size:21px;font-weight:600;font-stretch:90%;line-height:1.2">Check every meal against all your conditions, before you eat.</div>'
            f'<div style="margin-top:34px;font-size:15px;color:#555C59">Referred by Dr. <span style="display:inline-block;width:120px;border-bottom:1.5px solid #17191A"></span></div></div>'
            f'<div style="position:absolute;right:30px;bottom:30px;text-align:center">{qr(124)}<div style="font-size:12px;color:#555C59;margin-top:6px">Scan for the App Store</div></div></div>')
    return front, back


def katori(px):
    """Steel katori from above with the mark stamped on its base, as Indian steel vessels are engraved."""
    T = 'translate(%.2f %.2f) scale(%.4f)'
    x0, y0, x1, y1 = mark.BBOX['main']
    s = 128 / (x1 - x0)
    t = T % (256 - s * (x0 + x1) / 2, 260 - s * (y0 + y1) / 2, s)
    paths = ''.join(f'<path fill-rule="{r}" d="{d}"/>' for d, r in mark.mark_paths('main'))
    etch = (f'<g transform="{t}">'
            f'<g fill="none" stroke="#FFFFFF" stroke-width="3" opacity=".9" transform="translate(1.6 1.6)">{paths}</g>'   # light catch on the lower edge
            f'<g fill="#C2C8C4" stroke="#8F9793" stroke-width="2.2">{paths}</g></g>')                                    # frosted, matte etch
    return (f'<svg viewBox="0 0 512 512" width="{px}" height="{px}" style="display:block" aria-label="Steel katori with the symbol engraved on its base">'
            f'<defs><radialGradient id="kw" cx="50%" cy="46%" r="52%"><stop offset="0" stop-color="#F3F5F3"/><stop offset=".55" stop-color="#C9CFCB"/><stop offset=".86" stop-color="#9AA19D"/><stop offset="1" stop-color="#E9ECE9"/></radialGradient>'
            f'<radialGradient id="kb" cx="44%" cy="40%" r="70%"><stop offset="0" stop-color="#FAFBFA"/><stop offset="1" stop-color="#D3D8D4"/></radialGradient>'
            f'<linearGradient id="kr" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#FFFFFF"/><stop offset=".5" stop-color="#B9C0BC"/><stop offset="1" stop-color="#F1F3F1"/></linearGradient></defs>'
            f'<ellipse cx="256" cy="268" rx="236" ry="236" fill="#17191A" opacity=".08"/>'
            f'<circle cx="256" cy="256" r="232" fill="url(#kr)"/><circle cx="256" cy="256" r="216" fill="url(#kw)"/>'
            f'<circle cx="256" cy="256" r="128" fill="url(#kb)"/><circle cx="256" cy="256" r="128" fill="none" stroke="#B9C0BC" stroke-width="1.5"/>'
            f'{etch}</svg>')


def s07():
    body = (f'<div style="position:absolute;left:96px;top:208px">{phone(home_screen("light"), 0.92, "#000")}</div>'
            f'<div style="position:absolute;left:510px;top:226px;display:flex;flex-direction:column;gap:22px">'
            f'{home_crop("light", "Light")}{home_crop("dark", "Dark")}{home_crop("tinted", "Tinted (sample tint)")}</div>'
            f'<div class="mlab" style="position:absolute;left:96px;top:1018px"><span class="k">Home Screen</span><span>Our icon among placeholder tiles, in all three appearances</span></div>'
            f'<div class="card" style="left:860px;top:226px;width:964px;height:770px;overflow:hidden">{appstore()}</div>'
            f'<div class="mlab" style="position:absolute;left:860px;top:1018px"><span class="k">App Store product page</span><span>Simplified; screenshots are real renders of the product boards</span></div>')
    return slide(7, 'mockups-home-appstore', body, title='In use: the App Store and the Home Screen')


def s08():
    note_big = f'<div style="transform:scale(1.2);transform-origin:0 0;width:390px">{notes()}</div>'
    band = (f'<div style="width:620px;height:178px;border-radius:24px;background:{DEEP};display:flex;align-items:center;justify-content:space-between;padding:0 36px">'
            f'{kimg("horizontal-bilingual", "white", h=84)}{seg(1.15)}</div>')
    band_hi = (f'<div style="width:620px;height:178px;border-radius:24px;background:{DEEP};display:flex;align-items:center;justify-content:space-between;padding:0 36px">'
               f'{kimg("horizontal-bilingual", "white", h=84)}{seg(1.15, hindi=True)}</div>')
    body = (f'<div style="position:absolute;left:96px;top:208px">{phone(lock_screen(), 0.92)}</div>'
            f'<div style="position:absolute;left:506px;top:640px;width:468px;height:236px;border-radius:22px;background:#46524E;padding:20px 0 0 0;overflow:hidden">'
            f'<div style="position:relative;left:0">{note_big}</div></div>'
            f'<div style="position:absolute;left:508px;top:890px;font-size:15px;color:var(--ink2);width:460px">Detail at 1.2×: the icon at notification size, 38 pt.</div>'
            f'<div class="mlab" style="position:absolute;left:96px;top:1018px"><span class="k">Lock Screen</span><span>Medicine reminder, copy from the lock-screen board</span></div>'
            f'<div style="position:absolute;left:1010px;top:208px">{phone(welcome(), 0.92)}</div>'
            f'<div style="position:absolute;left:1424px;top:226px;width:400px">'
            f'<div style="transform:scale(.645);transform-origin:0 0">{band}</div>'
            f'<div style="font-size:15px;color:var(--ink2);margin-top:-46px;width:400px">Detail: the Welcome band header, with the language switch.</div>'
            f'<div style="transform:scale(.645);transform-origin:0 0;margin-top:40px">{band_hi}</div>'
            f'<div style="font-size:15px;color:var(--ink2);margin-top:-46px;width:400px">With <span class="hi">हिन्दी</span> chosen, the lockup stays the same: it is already bilingual.</div></div>'
            f'<div class="mlab" style="position:absolute;left:1010px;top:1018px"><span class="k">Welcome</span><span>The bilingual lockup in the pen-deep band</span></div>')
    return slide(8, 'mockups-lock-welcome', body, title='In use: notifications and the first screen')


def s09():
    front, back = referral()
    body = (f'<div style="position:absolute;left:96px;top:208px;width:560px;height:792px;background:#fff;box-shadow:0 20px 50px rgba(23,25,26,.14);border-radius:3px;overflow:hidden">{a4()}</div>'
            f'<div class="mlab" style="position:absolute;left:96px;top:1018px"><span class="k">Doctor-visit PDF</span><span>A4 letterhead, page 1</span></div>'
            f'<div style="position:absolute;left:720px;top:226px">{front}</div>'
            f'<div style="position:absolute;left:720px;top:560px">{back}</div>'
            f'<div class="mlab" style="position:absolute;left:720px;top:890px;width:480px"><span class="k">Clinic referral card</span><span>85 × 55 mm, front and back</span></div>'
            f'<div class="card" style="left:1260px;top:226px;width:564px;height:640px;display:flex;align-items:center;justify-content:center">{katori(480)}</div>'
            f'<div class="mlab" style="position:absolute;left:1260px;top:890px;width:564px;flex-direction:column;gap:4px"><span class="k">Steel katori</span><span>The symbol stamped on the base, the way families have their names engraved on steel</span></div>')
    return slide(9, 'mockups-pdf-card-katori', body, title='In use: the clinic and the kitchen')


def browser(px, dark):
    strip, tab, bar, txt, dim = (('#202124', '#35363A', '#35363A', '#E8EAED', '#9AA0A6') if dark else ('#DCE0DD', '#FFFFFF', '#F4F5F3', '#17191A', '#666D6A'))
    dots = ''.join(f'<span style="width:11px;height:11px;border-radius:50%;background:{dim};opacity:.45"></span>' for _ in range(3))
    edge = '' if dark else 'box-shadow:0 0 0 1.5px #DCE0DD;'
    return (f'<div style="width:486px;border-radius:12px;overflow:hidden;background:{strip};{edge}">'
            f'<div style="display:flex;align-items:flex-end;gap:8px;padding:10px 12px 0">'
            f'<div style="display:flex;gap:7px;padding:0 10px 14px 4px">{dots}</div>'
            f'<div style="display:flex;align-items:center;gap:10px;background:{tab};color:{txt};border-radius:10px 10px 0 0;padding:11px 14px;width:230px;font-size:15px">'
            f'<img src="{px[("tile-small.svg", 16)]}" width="16" height="16" alt="" style="display:block">VeenaAI<span style="margin-left:auto;color:{dim};font-size:14px">×</span></div>'
            f'<div style="display:flex;align-items:center;gap:10px;color:{dim};padding:11px 14px;font-size:15px"><span style="width:16px;height:16px;border-radius:4px;background:{dim};opacity:.5"></span>New tab</div></div>'
            f'<div style="background:{tab};padding:10px 12px"><div style="background:{bar};border-radius:999px;height:34px;display:flex;align-items:center;padding:0 16px;color:{dim};font-size:14px">veenaai.example</div></div>'
            f'<div style="background:{tab};height:56px"></div></div>')


def s10(px):
    def pixel(key, n, mag, bg='#fff'):
        return (f'<div style="background:{bg};border-radius:12px;padding:14px;display:inline-block">'
                f'<img src="{px[key]}" width="{n*mag}" height="{n*mag}" style="display:block;image-rendering:pixelated" alt=""></div>')
    def true_row(main_key_fmt, small_key_fmt, bg, fg_label):
        cells = ''
        for n in (16, 24, 32):
            k = (small_key_fmt if n < 32 else main_key_fmt)
            cells += (f'<div style="display:flex;flex-direction:column;align-items:center;gap:8px;width:70px"><div style="height:34px;display:flex;align-items:flex-end">'
                      f'<img src="{px[(k, n)]}" width="{n}" height="{n}" style="display:block" alt=""></div><span style="font-size:13px;color:{fg_label}">{n}</span></div>')
        return cells
    body = (
        f'<div class="card" style="left:96px;top:270px;width:1060px;height:440px;padding:30px 36px">'
        f'<div class="lab">16 px, magnified 12×</div>'
        f'<div style="display:flex;gap:44px;margin-top:22px;align-items:flex-start">'
        f'<div>{pixel(("veenaai-symbol-colour.svg", 16), 16, 12, "#F4F5F3")}<div class="cap" style="margin-top:12px;width:220px"><b>Main cut</b>: the gap under the headline closes to about one pixel.</div></div>'
        f'<div>{pixel(("veenaai-symbol-small-colour.svg", 16), 16, 12, "#F4F5F3")}<div class="cap" style="margin-top:12px;width:220px"><b>Small cut</b>: two clear pixels of gap, a taller counter, a 2-pixel headline.</div></div>'
        f'<div style="padding-top:4px;width:440px"><div class="big" style="margin-bottom:12px">Why a small cut</div>'
        f'<div class="cap">The difference between व and प is one gap: the loop’s own rim below the headline. At 16 px the everyday drawing loses it. The small cut is snapped to a 16-unit grid so every stroke and gap lands on whole pixels.</div>'
        f'<div class="cap" style="margin-top:14px">Use it for favicons, tab bars and any rendering under 24 px. Never above 24 px.</div></div></div></div>'
        f'<div class="card" style="left:1180px;top:270px;width:644px;height:440px;padding:30px 36px">'
        f'<div class="lab">True size: small cut at 16 and 24, main at 32</div>'
        f'<div style="display:flex;gap:10px;margin-top:30px">{true_row("veenaai-symbol-colour.svg", "veenaai-symbol-small-colour.svg", "#fff", "var(--ink2)")}</div>'
        f'<div style="display:flex;gap:10px;margin-top:22px;background:{INK};border-radius:14px;padding:16px 0 12px">{true_row("veenaai-symbol-white.svg", "veenaai-symbol-small-white.svg", INK, "rgba(255,255,255,.7)")}</div>'
        f'<div class="lab" style="margin-top:34px">Favicon tile</div>'
        f'<div style="display:flex;gap:22px;align-items:flex-end;margin-top:14px">'
        f'<img src="{px[("tile-small.svg", 16)]}" width="16" height="16" alt=""><img src="{px[("tile-small.svg", 32)]}" width="32" height="32" alt="">'
        f'<img src="{px[("tile-main.svg", 48)]}" width="48" height="48" alt=""><span class="cap" style="font-size:15px">16 and 32 use the small cut, 48 and up the main cut.</span></div></div>'
        # browser tab + settings row
        f'<div class="card" style="left:96px;top:734px;width:1060px;height:276px;padding:26px 30px">'
        f'<div class="lab" style="margin-bottom:16px">Favicon in a browser tab, light and dark</div>'
        f'<div style="display:flex;gap:28px">{browser(px, False)}{browser(px, True)}</div></div>'
        f'<div class="card" style="left:1180px;top:734px;width:644px;height:276px;padding:26px 30px">'
        f'<div class="lab" style="margin-bottom:14px">iOS Settings row, 29 pt</div>'
        f'<div style="display:flex;align-items:center;gap:14px;border-radius:12px;background:#F4F5F3;padding:12px 16px;font-size:17px">{icon(29)}<span style="flex:1">VeenaAI</span><span style="color:#9AA19D;font-size:20px">›</span></div>'
        f'<div class="cap" style="font-size:15px;margin-top:14px">The app icon is never smaller than 29 pt on iPhone, so it always uses the main cut.</div></div>')
    return slide(10, 'small-sizes', body, title='Small sizes',
                 lede='The letter survives at 16 px because the smallest sizes get their own drawing.')


# ---------------------------------------------------------------- build
def main():
    svgdir = os.path.join(KIT, 'svg')
    websrc = os.path.join(KIT, 'web', 'src')
    jobs = [(os.path.join(svgdir, 'veenaai-symbol-colour.svg'), n) for n in (16, 24, 32)]
    jobs += [(os.path.join(svgdir, 'veenaai-symbol-small-colour.svg'), n) for n in (16, 24)]
    jobs += [(os.path.join(svgdir, 'veenaai-symbol-white.svg'), 32)] + [(os.path.join(svgdir, 'veenaai-symbol-small-white.svg'), n) for n in (16, 24)]
    jobs += [(os.path.join(websrc, 'tile-small.svg'), n) for n in (16, 32)] + [(os.path.join(websrc, 'tile-main.svg'), 48)]
    px = render_pngs(jobs)
    css = CSS.replace('FONTS', os.path.relpath(FONTS, OUT))   # relative, so the committed board.html works from any checkout
    html = ('<!doctype html><html lang="en"><head><meta charset="utf-8"><title>VeenaAI brand identity</title>'
            '<meta name="viewport" content="width=1920">'
            '<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>'
            '<link href="https://fonts.googleapis.com/css2?family=Anek+Devanagari:wdth,wght@75..125,100..800&family=Anek+Latin:wdth,wght@75..125,100..800&display=swap" rel="stylesheet">'
            f'<style>{css}</style></head><body>'
            + s01() + s02() + s03() + s04() + s05() + s06() + s07() + s08() + s09() + s10(px)
            + '</body></html>')
    os.makedirs(OUT, exist_ok=True)
    open(os.path.join(OUT, 'board.html'), 'w').write(html)
    print('board.html', len(html) // 1024, 'KB')


if __name__ == '__main__':
    main()
