# Builds project/veena.css: the VeenaAI design system for the HTML boards.
# Tokens mirror DESIGN.md section 3; icons are SF-Symbol-style stand-ins (DESIGN.md section 6).
import urllib.parse, os, sys

OUT = sys.argv[1] if len(sys.argv) > 1 else 'veena.css'

def svg_uri(inner, stroke='1.75', vb='0 0 24 24', fill='none'):
    svg = (f"<svg xmlns='http://www.w3.org/2000/svg' viewBox='{vb}' fill='{fill}' stroke='black' "
           f"stroke-width='{stroke}' stroke-linecap='round' stroke-linejoin='round'>{inner}</svg>")
    return "url(\"data:image/svg+xml," + urllib.parse.quote(svg, safe=" =:/'(),;-.") + "\")"

def P(d): return f"<path d='{d}'/>"
def C(cx, cy, r): return f"<circle cx='{cx}' cy='{cy}' r='{r}'/>"
def R(x, y, w, h, rx): return f"<rect x='{x}' y='{y}' width='{w}' height='{h}' rx='{rx}'/>"
CORNERS = P('M3 8V5a2 2 0 0 1 2-2h3M16 3h3a2 2 0 0 1 2 2v3M21 16v3a2 2 0 0 1-2 2h-3M8 21H5a2 2 0 0 1-2-2v-3')
BUBBLE = P('M5 3.5h14a2 2 0 0 1 2 2v10a2 2 0 0 1-2 2h-7l-4.5 3.5v-3.5H5a2 2 0 0 1-2-2v-10a2 2 0 0 1 2-2z')

ICONS = {
 'camera': P('M4 8.5h2.6l1.6-2.5h7.6l1.6 2.5H20a1.5 1.5 0 0 1 1.5 1.5v8a1.5 1.5 0 0 1-1.5 1.5H4A1.5 1.5 0 0 1 2.5 18v-8A1.5 1.5 0 0 1 4 8.5z') + C(12, 13.5, 3.6),
 'mic': R(9, 3, 6, 11, 3) + P('M5.5 11a6.5 6.5 0 0 0 13 0M12 17.5V21M9 21h6'),
 'barcode': CORNERS + P('M7.5 8v8M10.2 8v8M12.8 8v8M16.5 8v8'),
 'menucard': R(5, 3, 14, 18, 2) + P('M9 8h6M9 12h6M9 16h4'),
 'book': P('M6 3.5h11a1.5 1.5 0 0 1 1.5 1.5v15H7a2 2 0 0 1-2-2V5A1.5 1.5 0 0 1 6 3.5zM5 18a2 2 0 0 1 2-2h11.5M9.5 3.5v7l2-1.4 2 1.4v-7'),
 'qbubble': BUBBLE + P('M9.8 8.4a2.3 2.3 0 1 1 3.2 2.1c-.6.3-1 .8-1 1.5v.2M12 14.7v.05'),
 'search': C(10.5, 10.5, 6.2) + P('M15.2 15.2l5.3 5.3'),
 'speaker': P('M4 9.5h3l4.5-4v13L7 14.5H4zM15 9a4 4 0 0 1 0 6M17.6 6.4a7.6 7.6 0 0 1 0 11.2'),
 'stetho': P('M5.5 3.5H7v5a3.5 3.5 0 0 0 7 0v-5h1.5M10.5 12v3a5 5 0 0 0 10 0v-1.5') + C(20.5, 11.5, 2),
 'swap': P('M4 8h15M15 4l4 4-4 4M20 16H5M9 12l-4 4 4 4'),
 'pills': P('M10.6 4.9a4 4 0 0 1 5.7 5.7l-5.7 5.7a4 4 0 0 1-5.7-5.7zM7.8 7.7l5.7 5.7') + C(18, 18, 3.2) + P('M15.8 20.2l4.4-4.4'),
 'testtube': P('M6.5 3v13.5a2.5 2.5 0 0 0 5 0V3M5.5 3h7M6.5 10h5M15 3v10a2.5 2.5 0 0 0 5 0V3M14 3h7'),
 'clipboard': R(5, 4.5, 14, 16.5, 2) + P('M9 3h6v3H9zM8.8 11h.4M12 11h4M8.8 15h.4M12 15h4'),
 'doc': P('M14 3H7a2 2 0 0 0-2 2v14a2 2 0 0 0 2 2h10a2 2 0 0 0 2-2V8zM14 3v5h5M9 13h6M9 17h6'),
 'ecg': P('M2.5 12h4l2-5 3.5 10 2.5-7 1.5 2h5.5'),
 'docscan': CORNERS + P('M9 7.5h4l2.5 2.5v6.5H9z'),
 'bell': P('M6 16v-5a6 6 0 0 1 12 0v5l1.5 2h-15zM10 20.5a2 2 0 0 0 4 0'),
 'moon': P('M20 14.5A8 8 0 1 1 9.5 4a6.5 6.5 0 0 0 10.5 10.5z'),
 'timer': C(12, 13.5, 7.5) + P('M12 9.5v4l2.5 2M9.5 2.8h5'),
 'calendar': R(3.5, 5, 17, 15.5, 2.5) + P('M3.5 10h17M8 3v4M16 3v4'),
 'basket': P('M3 10h18l-1.8 9a1.5 1.5 0 0 1-1.5 1.2H6.3a1.5 1.5 0 0 1-1.5-1.2zM7.5 10l3-6M16.5 10l-3-6M9 13.5v3.5M12 13.5v3.5M15 13.5v3.5'),
 'share': P('M12 3v11.5M8 7l4-4 4 4M8.5 10H6.5A1.5 1.5 0 0 0 5 11.5v8A1.5 1.5 0 0 0 6.5 21h11a1.5 1.5 0 0 0 1.5-1.5v-8a1.5 1.5 0 0 0-1.5-1.5h-2'),
 'lang': BUBBLE + P('M8.6 14l3.4-8 3.4 8M9.8 11.3h4.4'),
 'textsize': P('M3 18l4-11 4 11M4.5 14.2h5M13.5 18l3-8 3 8M14.6 15.4h3.8'),
 'faceid': CORNERS + P('M9 9.5v1.5M15 9.5v1.5M12 9.5v4h-1M9 16a4.5 4.5 0 0 0 6 0'),
 'lockshield': P('M12 3l7 3v5.5c0 4.5-3 7.8-7 9.5-4-1.7-7-5-7-9.5V6z') + R(9.3, 11, 5.4, 4.2, .8) + P('M10.5 11V9.8a1.5 1.5 0 0 1 3 0V11'),
 'books': P('M4 4h4v16H4zM8 4h4v16H8zM14.2 5.2l3.4-.9 3.6 15.4-3.4.9z'),
 'phone': P('M5 3.5h3l1.5 4.5-2 1.5a12 12 0 0 0 7 7l1.5-2 4.5 1.5v3a2 2 0 0 1-2 2A17 17 0 0 1 3 5.5a2 2 0 0 1 2-2z'),
 'wifislash': P('M2.5 9a14 14 0 0 1 19 0M5.5 12.5a9.5 9.5 0 0 1 13 0M8.8 15.8a5 5 0 0 1 6.4 0M12 19.4v.1M3.5 3.5l17 17'),
 'warn': P('M10.3 4.2L2.6 18a2 2 0 0 0 1.7 3h15.4a2 2 0 0 0 1.7-3L13.7 4.2a2 2 0 0 0-3.4 0zM12 9.5v4.5M12 17.4v.1'),
 'chev-r': P('M9 5l7 7-7 7'),
 'chev-l': P('M15 5l-7 7 7 7'),
 'chev-d': P('M5 9l7 7 7-7'),
 'chev-u': P('M5 15l7-7 7 7'),
 'x': P('M6 6l12 12M18 6L6 18'),
 'plus': P('M12 5v14M5 12h14'),
 'check': P('M5 12.5l4.5 4.5L19 7.5'),
 'minus': P('M5 12h14'),
 'viewfinder': CORNERS + C(12, 12, 3.2),
 'plate': C(12, 12, 9) + C(12, 12, 4.5),
 'pan': C(9.5, 13.5, 6.5) + P('M14.4 8.6l6.1-6.1'),
 'health': R(3, 3, 18, 18, 4.5) + P('M12 17l-4.2-4.1a2.6 2.6 0 0 1 4.2-3 2.6 2.6 0 0 1 4.2 3z'),
 'people': C(9, 8, 3.5) + P('M2.5 20c.6-3.6 3.3-5.5 6.5-5.5s5.9 1.9 6.5 5.5M16 4.6a3.4 3.4 0 0 1 0 6.6M18.5 14.8c1.7.8 2.8 2.5 3.1 5.2'),
 'person': C(12, 8, 4) + P('M4.5 21c.7-4 3.7-6.5 7.5-6.5s6.8 2.5 7.5 6.5'),
 'personplus': C(10, 8, 4) + P('M2.5 21c.7-4 3.7-6.5 7.5-6.5 2 0 3.8.7 5 2M19 13v6M16 16h6'),
 'gear': C(12, 12, 3) + C(12, 12, 7) + P('M12 2.5v2.5M12 19v2.5M2.5 12H5M19 12h2.5M5.3 5.3l1.8 1.8M16.9 16.9l1.8 1.8M5.3 18.7l1.8-1.8M16.9 7.1l1.8-1.8'),
 'info': C(12, 12, 9) + P('M12 11v5.5M12 7.7v.1'),
 'pencil': P('M15.5 4.5l4 4L8.5 19.5l-5 1 1-5zM13.5 6.5l4 4'),
 'trash': P('M4 6.5h16M9.5 6.5v-2h5v2M6 6.5l1 13a1.5 1.5 0 0 0 1.5 1.4h7a1.5 1.5 0 0 0 1.5-1.4l1-13M10 10.5v6M14 10.5v6'),
 'bolt': P('M13 2.5L5 13.5h6l-1 8 8-11h-6z'),
 'photo': R(3, 5, 18, 14, 2.5) + P('M3 16l5-5 4 4 3-3 6 6') + C(16, 9.5, 1.5),
 'clock': C(12, 12, 9) + P('M12 7v5l3 2'),
 'heart': P('M12 20l-7.5-7.4a4.6 4.6 0 0 1 7.5-5.3 4.6 4.6 0 0 1 7.5 5.3z'),
 'drop': P('M12 3.5c3.5 4.3 6 7.6 6 10.5a6 6 0 0 1-12 0c0-2.9 2.5-6.2 6-10.5z'),
 'walk': C(13, 4.5, 1.8) + P('M9.5 21l2.7-6.2 2.8 2.2v4M8 12.2l2.6-4.4 4 1.4 2.4 3.6M12.2 14.8l-1.6-7'),
 'stop': R(6.5, 6.5, 11, 11, 2),
 'play': P('M8 5v14l11-7z'),
 'pause': P('M9 5v14M15 5v14'),
 'menu3': P('M4 7h16M4 12h16M4 17h16'),
 'arrow-ur': P('M7 17L17 7M9 7h8v8'),
 'arrow-r': P('M4 12h15M14 6l6 6-6 6'),
 'arrow-l': P('M20 12H5M10 6l-6 6 6 6'),
 'undo': P('M9 14L4 9l5-5M4 9h10.5a5.5 5.5 0 0 1 0 11H11'),
 'wave': P('M4 10v4M8 7v10M12 4v16M16 7v10M20 10v4'),
 'link': P('M10 14a4 4 0 0 0 5.7 0l3-3a4 4 0 0 0-5.7-5.7l-1 1M14 10a4 4 0 0 0-5.7 0l-3 3a4 4 0 0 0 5.7 5.7l1-1'),
 'printer': P('M7 9V3.5h10V9M7 17H5a2 2 0 0 1-2-2v-4a2 2 0 0 1 2-2h14a2 2 0 0 1 2 2v4a2 2 0 0 1-2 2h-2M7 14h10v6.5H7z'),
 'export': P('M14 3H7a2 2 0 0 0-2 2v14a2 2 0 0 0 2 2h10a2 2 0 0 0 2-2V8zM14 3v5h5M12 11v6M9.5 14.5L12 17l2.5-2.5'),
 'fork': P('M7 3v8M5 3v5a2 2 0 0 0 4 0V3M7 11v10M16.5 3c-1.8 0-3 2.3-3 5.5s1 4.5 3 4.5v8M16.5 3v18'),
 'eye': P('M2.5 12S6 5.5 12 5.5 21.5 12 21.5 12 18 18.5 12 18.5 2.5 12 2.5 12z') + C(12, 12, 3),
 'eyeslash': P('M2.5 12S6 5.5 12 5.5c1.6 0 3 .4 4.3 1M21.5 12s-1.5 2.8-4.3 4.7M9.9 14.1a3 3 0 0 1 4.2-4.2M3.5 3.5l17 17'),
 'bed': P('M3 6.5v13M3 15h18v4.5M21 15v-2.5a3 3 0 0 0-3-3h-7.5V15') + C(6.8, 12, 1.6),
 'sunrise': P('M4 17h16M7 17a5 5 0 0 1 10 0M12 4v4M5.6 9.6l1.6 1.6M18.4 9.6l-1.6 1.6M2.5 20.5h19'),
 'sun': C(12, 12, 4) + P('M12 2.5v2M12 19.5v2M2.5 12h2M19.5 12h2M5.3 5.3l1.4 1.4M17.3 17.3l1.4 1.4M5.3 18.7l1.4-1.4M17.3 6.7l1.4-1.4'),
 'leafless': '',
 'drag': P('M9 6h.1M15 6h.1M9 12h.1M15 12h.1M9 18h.1M15 18h.1'),
 'ellipsis': P('M6 12h.1M12 12h.1M18 12h.1'),
 'flash': P('M13 2.5L5 13.5h6l-1 8 8-11h-6z'),
 'cart': P('M3 4h2l2.4 11h10.4l2-8H6.3') + C(9, 19.5, 1.4) + C(17, 19.5, 1.4),
 'sliders': P('M4 7h10M18 7h2M4 17h4M12 17h8') + C(16, 7, 2) + C(10, 17, 2),
 'grid': R(4, 4, 7, 7, 1.5) + R(13, 4, 7, 7, 1.5) + R(4, 13, 7, 7, 1.5) + R(13, 13, 7, 7, 1.5),
 'scale': P('M5 20h14l-1.5-10h-11zM9.5 10a2.5 2.5 0 0 1 5 0'),
 'shield': P('M12 3l7 3v5.5c0 4.5-3 7.8-7 9.5-4-1.7-7-5-7-9.5V6z'),
 'questionmark': P('M8.8 8.6a3.3 3.3 0 1 1 4.6 3c-.9.4-1.4 1.1-1.4 2.1v.6M12 18v.1'),
 'mappin': P('M12 21s-6.5-6.1-6.5-11a6.5 6.5 0 0 1 13 0c0 4.9-6.5 11-6.5 11z') + C(12, 10, 2.3),
 'hand': P('M8 13V5.5a1.5 1.5 0 0 1 3 0V11M11 5V3.8a1.5 1.5 0 0 1 3 0V11M14 5.5a1.5 1.5 0 0 1 3 0V12M17 8.5a1.5 1.5 0 0 1 3 0V14a7 7 0 0 1-7 7h-1.2a6 6 0 0 1-4.6-2.2L3.6 15.4a1.6 1.6 0 0 1 2.4-2.1L8 15'),
}
ICONS.pop('leafless')
THICK = {'ellipsis': '2.8', 'drag': '2.6'}

STATUS = {
 'sig': "<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 18 12'><rect x='0' y='8' width='3' height='4' rx='1'/><rect x='5' y='5.5' width='3' height='6.5' rx='1'/><rect x='10' y='3' width='3' height='9' rx='1'/><rect x='15' y='0' width='3' height='12' rx='1'/></svg>",
 'wifi': "<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 16 12'><path d='M8 2.2c2.3 0 4.4.9 6 2.4l1.3-1.4A10.3 10.3 0 0 0 8 .3 10.3 10.3 0 0 0 .7 3.2L2 4.6a8.4 8.4 0 0 1 6-2.4zm0 3.6c1.3 0 2.5.5 3.4 1.3l1.3-1.4A6.8 6.8 0 0 0 8 3.9a6.8 6.8 0 0 0-4.7 1.8l1.3 1.4A4.9 4.9 0 0 1 8 5.8zM8 9.2l2.1-2.1A3.1 3.1 0 0 0 8 6.3c-.8 0-1.5.3-2.1.8z'/></svg>",
 'bat': "<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 27 13'><rect x='.5' y='.5' width='23' height='12' rx='3.8' fill='none' stroke='black' stroke-opacity='.4'/><rect x='2' y='2' width='18' height='9' rx='2.5'/><path d='M25 4.5v4c.8-.3 1.4-1.1 1.4-2s-.6-1.7-1.4-2z' fill-opacity='.45'/></svg>",
}

def raw_uri(svg):
    return "url(\"data:image/svg+xml," + urllib.parse.quote(svg, safe=" =:/'(),;-.") + "\")"

# Verdict glyph backgrounds (small, 24 box) per theme. Colours from DESIGN.md 3.1/3.2.
def glyph_svg(kind, fill, edge, sym, vb=24):
    s = vb / 24
    if kind == 'go':
        shape = f"<circle cx='12' cy='12' r='11' fill='{fill}' stroke='{edge}' stroke-width='1.2'/>"
        mark = f"<path d='M7.2 12.4l3.2 3.2 6.4-6.8' fill='none' stroke='{sym}' stroke-width='2.6' stroke-linecap='round' stroke-linejoin='round'/>"
    elif kind == 'less':
        shape = f"<rect x='4.2' y='4.2' width='15.6' height='15.6' rx='2' transform='rotate(45 12 12)' fill='{fill}' stroke='{edge}' stroke-width='1.2'/>"
        mark = f"<path d='M7.8 12h8.4' stroke='{sym}' stroke-width='2.6' stroke-linecap='round'/>"
    elif kind == 'skip':
        shape = f"<path d='M8.1 1h7.8L23 8.1v7.8L15.9 23H8.1L1 15.9V8.1z' fill='{fill}' stroke='{edge}' stroke-width='1.2' stroke-linejoin='round'/>"
        mark = f"<path d='M8.4 8.4l7.2 7.2M15.6 8.4l-7.2 7.2' stroke='{sym}' stroke-width='2.5' stroke-linecap='round'/>"
    else:
        shape = f"<rect x='1' y='1' width='22' height='22' rx='5.6' fill='{fill}' stroke='{edge}' stroke-width='1.2'/>"
        mark = (f"<path d='M9.3 9.4a2.8 2.8 0 1 1 3.9 2.6c-.7.3-1.2.9-1.2 1.7v.4' fill='none' stroke='{sym}' stroke-width='2.3' stroke-linecap='round'/>"
                f"<circle cx='12' cy='17.3' r='1.35' fill='{sym}'/>")
    return f"<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24'>{shape}{mark}</svg>"

G_LIGHT = {'go': ('#1E9A5C', '#16794A', '#FFFFFF'), 'less': ('#E19A0C', '#8F5300', '#17191A'),
           'skip': ('#DC3B2E', '#B3261E', '#FFFFFF'), 'ask': ('#555C59', '#555C59', '#FFFFFF')}
G_DARK = {'go': ('#2FA46B', '#5FD39A', '#121413'), 'less': ('#C9860A', '#F5B94F', '#121413'),
          'skip': ('#D9483D', '#FF8A80', '#121413'), 'ask': ('#A7AEAA', '#A7AEAA', '#121413')}

WAVY = "<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 100 6' preserveAspectRatio='none'><path d='M1 4.2C14 3.4 26 3.9 38 3.1S62 2.6 74 2.2 92 1.9 99 1.6' fill='none' stroke='black' stroke-width='1.6' stroke-linecap='round' vector-effect='non-scaling-stroke'/></svg>"

CSS = r"""
/* VeenaAI design system for design boards. Generated by tools/build_css.py. Source of truth: DESIGN.md. */
/* Body: Martel Sans, a humanist sans with calligraphic stress and a matching Devanagari (Dan Reynolds, OFL).
   It has no medium, so the roles map one step up: 500 -> SemiBold, 600 -> Bold, 700 -> ExtraBold.
   Hand: Kalam (Indian Type Foundry, OFL), only where a person's hand is the meaning. */
@font-face{font-family:'VText';src:url(fonts/MartelSans-Regular.woff2) format('woff2');font-weight:400;font-display:swap}
@font-face{font-family:'VText';src:url(fonts/MartelSans-SemiBold.woff2) format('woff2');font-weight:500;font-display:swap}
@font-face{font-family:'VText';src:url(fonts/MartelSans-Bold.woff2) format('woff2');font-weight:600;font-display:swap}
@font-face{font-family:'VText';src:url(fonts/MartelSans-ExtraBold.woff2) format('woff2');font-weight:700;font-display:swap}
@font-face{font-family:'VHand';src:url(fonts/Kalam-Regular.woff2) format('woff2');font-weight:400;font-display:swap}
.scr{
 --ground:#ECEEEB;--surface:#FFFFFF;--surface2:#F4F5F3;--ink:#17191A;--ink2:#555C59;--ink3:#666D6A;--rule:#DCE0DD;--ruleStrong:#C4CAC6;
 --pen:#2539A6;--penDeep:#18246F;--onPen:#FFFFFF;--penWash:rgba(37,57,166,.10);
 --go:#16794A;--goFill:#1E9A5C;--less:#8F5300;--lessFill:#E19A0C;--skip:#B3261E;--skipFill:#DC3B2E;--ask:#555C59;
 --onGo:#FFFFFF;--onLess:#17191A;--onSkip:#FFFFFF;--onAsk:#FFFFFF;
 --broth:rgba(23,25,26,.15);--brothNear:rgba(23,25,26,.20);--brothOver:rgba(23,25,26,.30);--sos:#D70015;--recDot:#FF3B30;
 --plateRim:#DADEDA;--plateHi:#FAFBFA;--plateEdge:#C4CAC6;--bowl:#EDEFEC;
 --fillSeg:rgba(118,124,121,.14);--fillTog:rgba(118,124,121,.22);--tabSel:rgba(118,124,121,.15);
 --glass:rgba(250,251,250,.80);--glassEdge:0 0 0 .5px rgba(23,25,26,.10),0 8px 28px rgba(23,25,26,.10);
 --scrim:rgba(18,20,19,.30);
 --disp:'Anek Latin','Anek Devanagari',system-ui,sans-serif;--text:'VText','Anek Devanagari',system-ui,sans-serif;--hand:'VHand','VText',cursive;
 --sys:-apple-system,BlinkMacSystemFont,'SF Pro Text','Hind',system-ui,sans-serif;
 --ease:cubic-bezier(.23,1,.32,1);--easeNav:cubic-bezier(.32,.72,0,1);
 position:relative;width:390px;height:844px;overflow:hidden;background:var(--ground);color:var(--ink);
 font:400 17px/25px var(--text);-webkit-font-smoothing:antialiased;-moz-osx-font-smoothing:grayscale;text-rendering:optimizeLegibility;
 box-sizing:border-box;
}
.scr.dark{
 --ground:#121413;--surface:#1C1F1E;--surface2:#252928;--ink:#F2F3F1;--ink2:#A7AEAA;--ink3:#8B938F;--rule:#2E3331;--ruleStrong:#434A47;
 --pen:#86A8FF;--penDeep:#C9D6FF;--onPen:#121413;--penWash:rgba(134,168,255,.18);
 --go:#5FD39A;--goFill:#2FA46B;--less:#F5B94F;--lessFill:#C9860A;--skip:#FF8A80;--skipFill:#D9483D;--ask:#A7AEAA;
 --onGo:#121413;--onLess:#121413;--onSkip:#121413;--onAsk:#121413;
 --broth:rgba(242,243,241,.14);--brothNear:rgba(242,243,241,.22);--brothOver:rgba(242,243,241,.32);--sos:#D70015;--recDot:#FF453A;
 --plateRim:#262A29;--plateHi:#3A3F3D;--plateEdge:#4A514E;--bowl:#202423;
 --fillSeg:rgba(118,124,121,.24);--fillTog:rgba(118,124,121,.34);--tabSel:rgba(160,166,163,.16);
 --glass:rgba(32,35,34,.78);--glassEdge:0 0 0 .5px rgba(255,255,255,.10),0 8px 28px rgba(0,0,0,.40);
 --scrim:rgba(0,0,0,.50);
}
.scr *,.scr *::before,.scr *::after{box-sizing:border-box}
:where(.scr) :where(h1,h2,h3,h4,p,ul,ol,figure){margin:0;padding:0}
:where(.scr) :where(ul,ol){list-style:none}
:where(.scr) a{color:var(--pen);text-decoration:none}
:where(.scr) button{font:inherit;color:inherit;background:none;border:0;padding:0;cursor:pointer}
.scr a:focus-visible,.scr button:focus-visible{outline:3px solid var(--pen);outline-offset:2px;border-radius:12px}
:where(.scr) :where(p,.pretty,.r .t,.r .s,.sub,.fn,.co){text-wrap:pretty}
.hs.sub>span:not(.vg){text-wrap:balance}
/* the photographed lab report is someone else's printout: it prints in Arial, not in the app's faces (app overlays keep theirs) */
.paper,.paper *:not(.pb){font-family:Arial,'Helvetica Neue',Helvetica,'Noto Sans Devanagari',sans-serif!important;font-stretch:normal!important}
.hand *{font-family:inherit!important;font-weight:inherit!important;font-stretch:normal!important}
:where(.scr) :where(h1,h2,.balance){text-wrap:balance}
.bg-surface{background:var(--surface)!important}
.bg-black{background:#000!important}

/* type */
.lt{font:600 34px/38px var(--disp);font-stretch:90%;letter-spacing:-.4px}
.t1{font:600 28px/32px var(--disp);font-stretch:90%;letter-spacing:-.3px}
.t2{font:600 22px/27px var(--disp);font-stretch:90%;letter-spacing:-.2px}
.fig{font:600 52px/52px var(--disp);font-stretch:90%;letter-spacing:-.6px;font-variant-numeric:tabular-nums}
.hl{font:600 17px/23px var(--text)}
.bd{font:400 17px/25px var(--text)}
.bde{font:500 17px/25px var(--text)}
.co{font:400 16px/23px var(--text)}
.sub{font:400 15px/21px var(--text)}
.fn{font:400 13px/18px var(--text)}
.cap{font:500 12px/16px var(--text);letter-spacing:.1px}
.num{font-family:var(--disp);font-weight:500;font-stretch:90%;font-variant-numeric:tabular-nums}
.num6{font-family:var(--disp);font-weight:600;font-stretch:90%;font-variant-numeric:tabular-nums}
.w5{font-weight:500}.w6{font-weight:600}
.c-ink{color:var(--ink)!important}.c-ink2{color:var(--ink2)!important}.c-ink3{color:var(--ink3)!important}.c-pen{color:var(--pen)!important}
.c-go{color:var(--go)!important}.c-less{color:var(--less)!important}.c-skip{color:var(--skip)!important}.c-ask{color:var(--ask)!important}
.scr.hi .bd,.scr.hi .bde{line-height:30px}.scr.hi .co{line-height:28px}.scr.hi .sub{line-height:25px}
.scr.hi .fn{line-height:22px}.scr.hi .cap{line-height:19px}.scr.hi .hl{line-height:28px}
.scr.hi .dateline{line-height:25px}.scr.hi .r .s{line-height:25px}.scr.hi .sh{line-height:25px}.scr.hi .lt{line-height:46px}.scr.hi .t1{line-height:38px}.scr.hi .t2{line-height:32px}

/* layout helpers */
.vs{display:flex;flex-direction:column}.hs{display:flex;align-items:center}.grow{flex:1;min-width:0}.none{flex:none}
.g4{gap:4px}.g8{gap:8px}.g12{gap:12px}.g16{gap:16px}.g20{gap:20px}.g24{gap:24px}
.mx16{margin-left:16px;margin-right:16px}.px16{padding-left:16px;padding-right:16px}
.between{justify-content:space-between}.center{justify-content:center}.wrap{flex-wrap:wrap}
.content{position:absolute;left:0;right:0;top:54px;bottom:0;overflow:hidden}

/* system chrome: status bar, island, home indicator */
.sb{position:absolute;top:0;left:0;right:0;height:54px;z-index:95;pointer-events:none;color:var(--ink)}
.sb .time{position:absolute;left:0;width:150px;top:19px;text-align:center;font:600 17px/22px var(--sys);letter-spacing:-.2px}
.sb .ic{position:absolute;right:30px;top:22px;display:flex;gap:6px;align-items:center}
.sb .ic i{display:block;background:currentColor}
.sb .ic .s1{width:18px;height:12px;-webkit-mask:var(--sig) center/contain no-repeat;mask:var(--sig) center/contain no-repeat}
.sb .ic .s2{width:16px;height:12px;-webkit-mask:var(--wifi) center/contain no-repeat;mask:var(--wifi) center/contain no-repeat}
.sb .ic .s3{width:27px;height:13px;-webkit-mask:var(--bat) center/contain no-repeat;mask:var(--bat) center/contain no-repeat}
.sb.light{color:#fff}
.di{position:absolute;top:11px;left:50%;width:124px;height:36px;margin-left:-62px;border-radius:18px;background:#000;z-index:96}
.home{position:absolute;bottom:8px;left:50%;width:138px;height:5px;margin-left:-69px;border-radius:3px;background:var(--ink);z-index:90;opacity:.9}
.home.light{background:#fff}

/* navigation */
.nb{position:absolute;top:54px;left:0;right:0;height:52px;display:flex;align-items:center;padding:0 16px;gap:8px;z-index:20}
.nb .ttl{position:absolute;left:96px;right:96px;text-align:center;font:600 17px/22px var(--text);white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.nb .end{margin-left:auto;display:flex;gap:8px}
.gbtn{width:44px;height:44px;border-radius:22px;background:var(--glass);-webkit-backdrop-filter:blur(20px) saturate(170%);backdrop-filter:blur(20px) saturate(170%);box-shadow:var(--glassEdge);display:flex;align-items:center;justify-content:center;color:var(--ink);flex:none}
.gcap{height:44px;padding:0 16px 0 12px;border-radius:22px;background:var(--glass);-webkit-backdrop-filter:blur(20px) saturate(170%);backdrop-filter:blur(20px) saturate(170%);box-shadow:var(--glassEdge);display:flex;align-items:center;gap:6px;color:var(--ink);font:500 15px/1 var(--text);flex:none;white-space:nowrap}
.gcap.pen{background:var(--pen);color:var(--onPen);font-weight:600}
.ltwrap{padding:0 16px}
.dateline{font:400 15px/21px var(--text);color:var(--ink2)}

/* tab bar + Check a meal accessory (iOS 26 Liquid Glass) */
.tabs{position:absolute;left:20px;right:20px;bottom:20px;height:64px;border-radius:32px;background:var(--glass);-webkit-backdrop-filter:blur(22px) saturate(170%);backdrop-filter:blur(22px) saturate(170%);box-shadow:var(--glassEdge);display:flex;padding:4px;z-index:40}
.tab{flex:1;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:2px;border-radius:28px;font:500 12px/14px var(--text);color:var(--ink);text-decoration:none!important}
.tab.on{color:var(--pen);background:var(--tabSel);font-weight:600}
.tabs a.tab{color:var(--ink)}.tabs a.tab.on{color:var(--pen)}
.acc{position:absolute;left:20px;right:20px;bottom:92px;height:56px;border-radius:28px;background:var(--pen);box-shadow:0 6px 18px rgba(23,25,26,.12);padding:0;z-index:40}
.acc a,.acc .accbtn{display:flex;height:56px;border-radius:28px;background:var(--pen);color:var(--onPen)!important;align-items:center;justify-content:center;gap:8px;font:600 17px/1 var(--text);text-decoration:none;transition:transform 160ms var(--ease)}
.acc a:active{transform:scale(.96)}
.fade-bottom{position:absolute;left:0;right:0;bottom:0;height:200px;background:linear-gradient(to bottom,transparent,var(--ground) 30%);pointer-events:none;z-index:30}

/* buttons */
.btn,.btn2,.btnp,.btnk{display:flex;align-items:center;justify-content:center;gap:8px;height:50px;padding:0 20px;border-radius:12px;font:600 17px/1 var(--text);text-decoration:none!important;border:0;white-space:nowrap;transition:transform 160ms var(--ease),background-color 160ms var(--ease)}
.btn{background:var(--pen);color:var(--onPen)!important}
.btn2{background:var(--penWash);color:var(--pen)!important}
.btnp{background:none;color:var(--pen)!important;height:44px;font-weight:500;padding:0 8px}
.btnk{background:var(--ink);color:var(--surface)!important}
.btn.xl,.btn2.xl,.btnk.xl{height:56px}
.btn.sm,.btn2.sm{height:44px;font-size:15px;padding:0 14px}
.btn:active,.btn2:active,.btnk:active{transform:scale(.96)}.btn:active{background:var(--penDeep)}
.btn.dis{background:var(--surface2);color:var(--ink3)!important}
.bordered{display:inline-flex;align-items:center;justify-content:center;gap:6px;height:36px;padding:0 12px;border-radius:12px;background:var(--penWash);color:var(--pen);font:600 15px/1 var(--text);white-space:nowrap;position:relative}
.bordered::after{content:"";position:absolute;inset:-4px -2px}

/* grouped lists */
.sh{font:600 15px/21px var(--text);color:var(--ink2);margin:24px 20px 8px}
.sh.first{margin-top:8px}
.sf{font:400 13px/18px var(--text);color:var(--ink2);margin:8px 20px 0}
.grp{background:var(--surface);border-radius:20px;overflow:hidden;margin:0 16px}
.r{position:relative;display:flex;align-items:center;gap:12px;min-height:52px;padding:10px 16px;color:var(--ink)!important;text-decoration:none!important}
.r.tight{min-height:44px}
.r+.r::before{content:"";position:absolute;top:0;left:16px;right:0;height:1px;background:var(--rule);transform:scaleY(.6);transform-origin:top}
.r.ti+.r::before{left:60px}
.r .t{flex:1;min-width:0}
.r .s{display:block;font:400 15px/21px var(--text);color:var(--ink2)}
.r .v{color:var(--ink2);font:400 17px/22px var(--text);white-space:nowrap}
.dish-t{width:40px;height:40px;border-radius:11px;background:var(--surface2);display:flex;align-items:center;justify-content:center;flex:none}
.dish .ds-food{fill:var(--surface);stroke:var(--ink2);stroke-width:1.3;stroke-linejoin:round}
.dish .ds-thin{fill:none;stroke:var(--ink2);stroke-width:.9;stroke-linecap:round;opacity:.85}
.dish .ds-dot{fill:var(--ink2)}
.dish .ds-line{fill:none;stroke:var(--ink2);stroke-width:1.3;stroke-linecap:round;stroke-linejoin:round}
.tile{width:32px;height:32px;border-radius:8px;background:var(--surface2);display:flex;align-items:center;justify-content:center;flex:none;color:var(--ink)}
.chev{color:var(--ink3);flex:none}

/* chips, segmented, toggle, stepper */
.chip{display:inline-flex;align-items:center;gap:6px;height:36px;padding:0 14px;border-radius:18px;background:var(--surface2);font:500 15px/1 var(--text);color:var(--ink);white-space:nowrap;flex:none;position:relative}
.chip::after{content:"";position:absolute;inset:-4px 0}
.scr a.sub.w5{position:relative;white-space:nowrap}.scr a.sub.w5::after{content:"";position:absolute;inset:-12px -8px}
.th,.thumb{outline:1px solid oklch(0 0 0 / .1);outline-offset:-1px}.scr.dark .th,.scr.dark .thumb{outline-color:oklch(1 0 0 / .1)}
.chip.out{background:var(--surface);box-shadow:inset 0 0 0 1px var(--ruleStrong)}
.chip.on{background:var(--penWash);color:var(--pen);box-shadow:none}
.seg{display:flex;padding:3px;border-radius:12px;background:var(--fillSeg);gap:2px}
.seg>span,.seg>a{flex:1;height:36px;border-radius:9px;display:flex;align-items:center;justify-content:center;font:500 15px/1 var(--text);color:var(--ink);white-space:nowrap;padding:0 6px}
.seg>.on{background:var(--surface);box-shadow:0 1px 3px rgba(0,0,0,.10),0 0 0 .5px rgba(0,0,0,.05);font-weight:600}
.scr.dark .seg>.on{background:#3B403E}
.tg{position:relative;width:51px;height:31px;border-radius:16px;background:var(--fillTog);flex:none;transition:background-color 200ms var(--ease)}
.tg::after{content:"";position:absolute;top:2px;left:2px;width:27px;height:27px;border-radius:50%;background:#fff;box-shadow:0 2px 6px rgba(0,0,0,.18),0 0 0 .5px rgba(0,0,0,.04);transition:transform 280ms var(--ease)}
.tg.on{background:var(--pen)}.tg.on::after{transform:translateX(20px)}
.scr.dark .tg.on::after{background:#121413}
.portion{display:flex;gap:6px}
.portion>span{flex:1;height:44px;border-radius:12px;background:var(--surface2);display:flex;align-items:center;justify-content:center;font:500 17px/1 var(--disp);font-stretch:90%;color:var(--ink)}
.portion>.on{background:var(--penWash);color:var(--pen);font-weight:600;box-shadow:inset 0 0 0 1.5px var(--pen)}
.field{display:flex;align-items:center;gap:8px;height:44px;padding:0 12px;border-radius:12px;background:var(--fillSeg);color:var(--ink3);font:400 17px/1 var(--text)}
.field.filled{color:var(--ink)}

/* cards and wells */
.card{background:var(--surface);border-radius:20px;padding:16px;margin:0 16px}
.well{background:var(--surface2);border-radius:12px;padding:12px}
.banner{display:flex;gap:10px;align-items:flex-start;background:var(--surface2);border-radius:12px;padding:12px;font:400 15px/21px var(--text);color:var(--ink)}
.toast{position:absolute;top:60px;left:50%;transform:translateX(-50%);height:44px;border-radius:22px;background:var(--surface);box-shadow:0 0 0 .5px var(--ruleStrong),0 8px 24px rgba(0,0,0,.12);display:flex;align-items:center;gap:10px;padding:0 6px 0 16px;font:500 15px/1 var(--text);white-space:nowrap;z-index:55}
.sk{background:var(--surface2);border-radius:6px}

/* sheets */
.scrim{position:absolute;inset:0;background:var(--scrim);z-index:70}
.sheet{position:absolute;left:8px;right:8px;bottom:8px;background:var(--surface);border-radius:36px;z-index:71;overflow:hidden;box-shadow:0 -1px 0 rgba(0,0,0,.02)}
.sheet.full{left:0;right:0;bottom:0;top:62px;border-radius:38px 38px 0 0}
.grabber{width:36px;height:5px;border-radius:3px;background:var(--ruleStrong);margin:6px auto 0}
.behind{position:absolute;inset:0;transform:scale(.94);transform-origin:50% 0;border-radius:38px;overflow:hidden;top:10px;filter:saturate(.9)}

/* icons (SF Symbols stand-ins; production uses the named symbol) */
.i{display:inline-block;width:22px;height:22px;background:currentColor;-webkit-mask:var(--m) center/contain no-repeat;mask:var(--m) center/contain no-repeat;flex:none;vertical-align:middle}
.i.s14{width:14px;height:14px}.i.s16{width:16px;height:16px}.i.s18{width:18px;height:18px}.i.s20{width:20px;height:20px}.i.s24{width:24px;height:24px}.i.s28{width:28px;height:28px}.i.s32{width:32px;height:32px}
.i.b{--sw:2}

/* verdict glyphs: small (background images) */
.vg{display:inline-block;width:24px;height:24px;background:center/contain no-repeat;flex:none;vertical-align:middle}
.vg.s16{width:16px;height:16px}.vg.s18{width:18px;height:18px}.vg.s20{width:20px;height:20px}.vg.s28{width:28px;height:28px}.vg.s32{width:32px;height:32px}.vg.s40{width:40px;height:40px}.vg.s48{width:48px;height:48px}.vg.s64{width:64px;height:64px}
.vw{font-weight:600}
.vw-go{color:var(--go)}.vw-less{color:var(--less)}.vw-skip{color:var(--skip)}.vw-ask{color:var(--ask)}

/* verdict glyph: hero (inline svg, animated once) */
.vgh{display:block;overflow:visible;flex:none}
.vgh .shg{transform-box:view-box;transform-origin:32px 32px;animation:vgIn 400ms var(--ease) both}
.vgh .sy{fill:none;stroke-linecap:round;stroke-linejoin:round;stroke-dasharray:40;stroke-dashoffset:40;animation:draw 220ms 80ms ease-out forwards}
.vgh.go .sh{fill:var(--goFill);stroke:var(--go);stroke-width:1.5}.vgh.go .sy{stroke:var(--onGo)}
.vgh.less .sh{fill:var(--lessFill);stroke:var(--less);stroke-width:1.5}.vgh.less .sy{stroke:var(--onLess)}
.vgh.skip .sh{fill:var(--skipFill);stroke:var(--skip);stroke-width:1.5;stroke-linejoin:round}.vgh.skip .sy{stroke:var(--onSkip)}
.vgh.ask .sh{fill:var(--ask);stroke:var(--ask);stroke-width:1.5}.vgh.ask .sy{stroke:var(--onAsk)}.vgh.ask .dot{fill:var(--onAsk);animation:fadeIn 200ms 200ms both}
.vgh.serious .shg{animation:fadeIn 300ms both}
.reveal{animation:rise 400ms var(--ease) both}
.reveal.d1{animation-delay:60ms}.reveal.d2{animation-delay:130ms}.reveal.d3{animation-delay:210ms}.reveal.d4{animation-delay:300ms}
.serious-in{animation:fadeIn 300ms both}
@keyframes vgIn{from{transform:scale(.9);opacity:0}to{transform:none;opacity:1}}
@keyframes draw{to{stroke-dashoffset:0}}
@keyframes rise{from{opacity:0;transform:translateY(8px)}to{opacity:1;transform:none}}
@keyframes fadeIn{from{opacity:0}to{opacity:1}}
@media (prefers-reduced-motion:reduce){
 .vgh .shg,.reveal{animation:fadeIn 200ms both}
 .vgh .sy{animation:none;stroke-dashoffset:0}
 .rh-full{animation:fadeIn 200ms both}
 .scr *{transition-duration:0ms!important}
}
@media (prefers-reduced-transparency:reduce){
 .tabs,.acc,.gbtn,.gcap{background:var(--surface);-webkit-backdrop-filter:none;backdrop-filter:none}
}

/* plate + katori (classes used by the generated inline SVG) */
.pl-rim{fill:url(#plRim)}
.pl-edge{fill:none;stroke:var(--plateEdge);stroke-width:1}
.pl-bed{fill:url(#plBed)}
.stop-s{stop-color:var(--surface)}.stop-w{stop-color:var(--bowl)}
.pl-beat{fill:none;stroke:#fff;stroke-width:1;opacity:.9}.scr.dark .pl-beat{stroke:rgba(255,255,255,.09)}
.pl-bedline{fill:none;stroke:var(--rule);stroke-width:1}
.k-rim{fill:var(--plateHi);stroke:var(--plateEdge);stroke-width:1.5}
.k-rim.over{stroke:var(--ink);stroke-width:2.5}
.k-rim.nobudget{stroke-dasharray:3 3}
.k-bowl{fill:var(--bowl)}
.k-shadow{fill:rgba(23,25,26,.07)}.scr.dark .k-shadow{fill:rgba(0,0,0,.45)}
.k-hi{fill:none;stroke:#fff;stroke-width:1.3;stroke-linecap:round}.scr.dark .k-hi{stroke:rgba(255,255,255,.16)}
.pl-lip{fill:none;stroke:#fff;stroke-width:1.2}.scr.dark .pl-lip{stroke:rgba(255,255,255,.07)}
.pl-lathe{fill:none;stroke:var(--rule);stroke-width:.7;opacity:.8}
.pl-spun{fill:none;stroke:var(--rule);stroke-width:.5;opacity:.55}
.pl-glint{fill:none;stroke:#fff;stroke-width:2.6;stroke-linecap:round;opacity:.95}.scr.dark .pl-glint{stroke:rgba(255,255,255,.22)}
.pl-glint.warm{stroke:#FFF4E2}.scr.dark .pl-glint.warm{stroke:rgba(255,226,180,.24)}
.pl-warm{fill:#F7E7CC;opacity:.32;filter:blur(10px)}.scr.dark .pl-warm{fill:#E8B56A;opacity:.07}
.k-g{stroke-width:1.5;stroke-dasharray:2 2}.k-g.go,.k-g.ask{stroke:var(--ink2)}.k-g.less,.k-g.skip{stroke:var(--ink);stroke-width:2}
.k-f0{fill:var(--broth)}.k-f1{fill:var(--brothNear)}.k-f2{fill:var(--brothOver)}
.k-m0{stroke:none}.k-m1{stroke:var(--ink);stroke-width:2.5}.k-m2{stroke:var(--ink);stroke-width:2.5}
.k-name{fill:var(--ink2);font:500 12px var(--text);paint-order:stroke;stroke:var(--bowl);stroke-width:3.5px;stroke-linejoin:round}
.k-name.on{fill:var(--ink);stroke:none}.k-name.out{stroke:none}.k-name.dec{fill:var(--ink);font-weight:600}
.k-tag{fill:var(--plateHi);stroke:var(--plateEdge);stroke-width:.75}
.k-val{fill:var(--ink);font:600 15px var(--disp);font-stretch:90%;font-variant-numeric:tabular-nums}
.p-fig{fill:var(--ink);font:650 46px var(--disp);font-stretch:75%;font-variant-numeric:tabular-nums;letter-spacing:-.2px}
.k-val.dec{font-weight:700}
/* stamped figures: the one typographic signature, used only for hero numbers */
.fig{font-family:var(--disp);font-weight:650;font-stretch:75%;font-variant-numeric:tabular-nums;line-height:1;letter-spacing:-.2px;color:var(--ink)}
.fig-u{font:500 15px/1.2 var(--text);color:var(--ink2)}
.room{display:flex;align-items:baseline;gap:6px;margin-top:6px}.room .fig{font-size:44px}
.room-rest{margin-top:6px;font-size:15px;line-height:1.35;color:var(--ink2)}
.p-unit{fill:var(--ink2);font:500 15px var(--text)}
.p-cap{fill:var(--ink2);font:400 13px var(--text)}
.hatch line{stroke-width:1.25}
.hatch.go line,.hatch.ask line{stroke:var(--ink2)}.hatch.less line,.hatch.skip line{stroke:var(--ink);stroke-width:1.6}
.stop-a{stop-color:var(--plateHi)}.stop-b{stop-color:var(--plateRim)}
.fillrise{animation:fillRise 600ms var(--ease) both}
@keyframes fillRise{from{transform:translateY(var(--from,0px))}to{transform:none}}

/* rhythm bowls */
.rh-full{fill:var(--ink2);transform-box:fill-box;transform-origin:50% 0;animation:rhFill 420ms var(--ease) both}
@keyframes rhFill{from{transform:scaleY(.05);opacity:.2}}
.rh-empty{fill:none;stroke:var(--ruleStrong);stroke-width:1.5}
.rh-rim{stroke:var(--ink2);stroke-width:1.5}
.rh-rim-e{stroke:var(--ruleStrong);stroke-width:1.5}
.rh-lid{stroke:var(--ink2);stroke-width:1.5;fill:none}

/* range band */
.rb{position:relative;height:12px;border-radius:6px;background:var(--surface2);box-shadow:inset 0 0 0 1px var(--rule)}
.rb .z{position:absolute;top:0;bottom:0;background:var(--broth);box-shadow:inset 0 0 0 1px var(--ruleStrong);border-radius:6px}
.rb .z.dr{box-shadow:inset 0 0 0 1.5px var(--pen)}
.rb .m{position:absolute;top:-7px;width:3px;height:26px;margin-left:-1.5px;background:var(--ink);border-radius:2px}
.rb .m::before{content:"";position:absolute;top:-4px;left:-3px;width:9px;height:9px;border-radius:50%;background:var(--ink)}
.rb.mini{height:8px;border-radius:4px}.rb.mini .z{border-radius:4px}
.rb.mini .m{top:-4px;height:16px;width:2px;margin-left:-1px}.rb.mini .m::before{display:none}

/* pen edits on the recipe card */
.ed{position:relative;display:grid;grid-template-columns:64px 1fr;column-gap:12px;padding:10px 0}
.ed+.ed{border-top:1px solid var(--rule)}
.ed .q{font-family:var(--disp);font-weight:500;font-stretch:90%;font-variant-numeric:tabular-nums;text-align:right;color:var(--ink)}
.ed.edited::before{content:"";position:absolute;left:-12px;top:12px;bottom:12px;width:2px;border-radius:1px;background:var(--pen)}
.old{position:relative;display:inline-block;color:var(--ink2)}
.old::after{content:"";position:absolute;left:-3px;right:-3px;top:50%;height:7px;margin-top:-3px;background:var(--pen);-webkit-mask:var(--wavy) center/100% 100% no-repeat;mask:var(--wavy) center/100% 100% no-repeat;transform-origin:left;animation:strike 320ms var(--ease) both}
.new{color:var(--pen);font-weight:500;display:block}
.edcap{color:var(--pen);font:400 16px/20px var(--hand);display:block;margin-top:1px}
.hand{font-family:var(--hand)!important;font-weight:400!important;font-size:1.14em;letter-spacing:0}
.q.old-q{color:var(--ink2)}
@keyframes strike{from{transform:scaleX(0)}to{transform:none}}


/* capture surface (DESIGN.md 9.4): one container from the Check a meal button to the logged row */
.greyed{position:absolute;inset:0;filter:grayscale(1) brightness(.95);opacity:.88;pointer-events:none;animation:greyIn 380ms var(--easeNav) both}
.scr.dark .greyed{filter:grayscale(1) brightness(.8);opacity:.8}
@keyframes greyIn{from{filter:none;opacity:1}}
.cpanel{position:absolute;left:8px;right:8px;bottom:8px;background:var(--surface);border-radius:40px;padding:20px 16px 14px;z-index:72;box-shadow:0 0 0 .5px var(--ruleStrong),0 24px 60px rgba(23,25,26,.22);animation:panelIn 420ms var(--easeNav) both}
.scr.dark .cpanel{box-shadow:0 0 0 .5px rgba(255,255,255,.10),0 24px 60px rgba(0,0,0,.6)}
.cpanel>*{animation:fadeIn 220ms 170ms both}
@keyframes panelIn{from{clip-path:inset(82% 4% 0 4% round 28px);background:var(--pen)}55%{background:var(--surface)}to{clip-path:inset(0 round 40px)}}
.tools{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:2px 6px}
.tool{display:flex;flex-direction:column;align-items:center;gap:8px;padding:12px 4px 10px;border-radius:20px;color:var(--ink)!important;text-align:center;font:500 14px/18px var(--text);transition:transform 160ms var(--ease),background-color 160ms}
.tool:active{transform:scale(.96);background:var(--surface2)}
.tool .tic{position:relative;width:40px;height:40px;display:flex;align-items:center;justify-content:center}
.tool .tic .i{width:34px;height:34px}
.badge{position:absolute;right:-3px;bottom:-1px;width:17px;height:17px;border-radius:50%;background:var(--surface);box-shadow:inset 0 0 0 1.6px var(--ink);display:flex;align-items:center;justify-content:center}
.badge .i{width:11px!important;height:11px!important}
.xcirc{width:44px;height:44px;border-radius:22px;background:var(--surface2);display:flex;align-items:center;justify-content:center;color:var(--ink);flex:none}
/* the dark device card used by camera, barcode and voice */
.dev{--dv:#121413;--dvDisp:#1D2120;--dvInk:#F2F3F1;--dvInk2:#A7AEAA;--dvPen:#86A8FF;
 position:absolute;left:8px;right:8px;bottom:8px;background:var(--dv);border-radius:40px;padding:10px 10px 18px;z-index:72;color:var(--dvInk);
 box-shadow:inset 0 1px 0 rgba(255,255,255,.07),0 24px 60px rgba(0,0,0,.32);animation:devIn 460ms var(--easeNav) both}
.scr.dark .dev{--dv:#0A0B0B;--dvDisp:#181B1A;box-shadow:inset 0 0 0 .5px rgba(255,255,255,.10),0 24px 60px rgba(0,0,0,.7)}
@keyframes devIn{from{clip-path:inset(45% 0 0 0 round 40px);background:#FFFFFF}40%{background:var(--dv)}to{clip-path:inset(0 round 40px)}}
.dev>*{animation:fadeIn 240ms 200ms both}
.disp{position:relative;background:var(--dvDisp);border-radius:30px;overflow:hidden;box-shadow:inset 0 0 0 1px rgba(255,255,255,.05),inset 0 3px 10px rgba(0,0,0,.45)}
.ph{position:absolute;width:3px;margin-left:-1.5px;background:var(--dvPen);border-radius:2px}
.ph::before,.ph::after{content:"";position:absolute;left:-3px;width:9px;height:9px;border-radius:50%;background:var(--dvPen)}
.ph::before{top:-4px}.ph::after{bottom:-4px}
.ph.h{height:3px;width:auto;margin:-1.5px 0 0 0}
.ph.h::before,.ph.h::after{top:-3px;bottom:auto}.ph.h::before{left:-4px}.ph.h::after{left:auto;right:-4px}
.ahead{position:absolute;height:0;border-top:1.5px dotted rgba(242,243,241,.28)}
.wave{position:absolute;display:flex;align-items:center;justify-content:flex-end;gap:2px;overflow:hidden}
.wave i{display:block;width:2px;border-radius:1px;background:var(--dvInk);opacity:.85;flex:none}
.wave i.o{opacity:.45}
.dtimer{font:600 40px/44px var(--disp);font-stretch:90%;font-variant-numeric:tabular-nums;letter-spacing:-.4px;color:var(--dvInk);text-align:center}
.dcap{font:400 15px/21px var(--text);color:var(--dvInk2);text-align:center}
.rbtns{display:flex;justify-content:space-around;align-items:flex-start;padding:16px 6px 0}
.rb2{display:flex;flex-direction:column;align-items:center;gap:6px;color:var(--dvInk)!important;font:500 13px/16px var(--text);text-decoration:none!important}
.rbtn{width:66px;height:66px;border-radius:33px;display:flex;align-items:center;justify-content:center;color:var(--dvInk);position:relative;
 background:linear-gradient(#2B2F2E,#1E2221);box-shadow:inset 0 1px 0 rgba(255,255,255,.09),0 3px 8px rgba(0,0,0,.55),0 0 0 1px rgba(0,0,0,.6);transition:transform 160ms var(--ease)}
.rb2:active .rbtn{transform:scale(.95)}
.rbtn.big{width:78px;height:78px;border-radius:39px}
.rbtn .rdot{position:absolute;bottom:9px;left:50%;width:5px;height:5px;margin-left:-2.5px;border-radius:50%;background:var(--recDot)}
.shutter{width:78px;height:78px;border-radius:39px;box-shadow:inset 0 0 0 4px var(--dvInk);display:flex;align-items:center;justify-content:center}
.shutter::after{content:"";width:62px;height:62px;border-radius:31px;background:var(--dvInk)}
.u-pen{background-image:linear-gradient(var(--dvPen),var(--dvPen));background-size:100% 2px;background-position:0 100%;background-repeat:no-repeat;padding-bottom:2px;animation:uDraw 360ms var(--ease) both}
@keyframes uDraw{from{background-size:0 2px}}
.dev .k-name{fill:var(--dvInk2)}
@media (prefers-reduced-motion:reduce){.cpanel,.dev,.greyed{animation:fadeIn 200ms both}.u-pen{animation:none}}


/* emergency call (system convention, urgent help only) */
.btnsos{display:flex;align-items:center;justify-content:center;gap:8px;height:56px;padding:0 20px;border-radius:12px;font:600 17px/1 var(--text);background:var(--sos);color:#fff!important;text-decoration:none!important}
/* household-measure stepper (DESIGN.md 8.3) */
.stp{display:flex;align-items:center;height:56px;border-radius:12px;background:var(--surface);box-shadow:inset 0 0 0 1px var(--rule)}
.stp .sb2b{width:56px;height:56px;display:flex;align-items:center;justify-content:center;color:var(--pen);flex:none}
.stp .sv{flex:1;text-align:center;font:600 22px/1 var(--disp);font-stretch:90%;font-variant-numeric:tabular-nums;color:var(--ink)}
.stp .sv small{font:500 15px/1 var(--text);color:var(--ink2);margin-left:4px}
.units{display:flex;gap:8px 6px;flex-wrap:wrap}
.units>span{position:relative}.units>span::after{content:"";position:absolute;inset:-4px 0}
.units>span{height:36px;padding:0 12px;border-radius:18px;display:inline-flex;align-items:center;gap:4px;font:500 15px/1 var(--text);background:var(--surface);color:var(--ink);box-shadow:inset 0 0 0 1px var(--ruleStrong)}
.units>.on{background:var(--penWash);color:var(--pen);box-shadow:inset 0 0 0 1.5px var(--pen)}
/* rolling digits: a column that rolls up once (timer, barcode number) */
.roll{display:inline-block;height:1em;line-height:1em;overflow:hidden;vertical-align:top}
.roll>span{display:block;animation:rollUp 520ms var(--ease) both}
.roll>span>b{display:block;height:1em;font-weight:inherit}
@keyframes rollUp{from{transform:translateY(0)}to{transform:translateY(-50%)}}
@media (prefers-reduced-motion:reduce){.roll>span{animation:none;transform:translateY(-50%)}}
/* provenance line: who set it and when */
.prov{display:block;font:400 13px/18px var(--text);color:var(--pen)}
/* hand-drawn pen annotation */
.anno{position:absolute;color:var(--pen);font:500 14px/18px var(--text);white-space:nowrap}
.anno svg{position:absolute;overflow:visible}

svg.ghost{overflow:visible}
/* misc */
.avatar{width:36px;height:36px;border-radius:50%;background:var(--surface2);color:var(--ink);display:flex;align-items:center;justify-content:center;font:600 15px/1 var(--disp);font-stretch:90%;flex:none;box-shadow:inset 0 0 0 1px var(--rule)}
.hairline{height:1px;background:var(--rule)}
.veena{display:inline-block;width:20px;height:20px;background:currentColor;-webkit-mask:var(--veena) center/contain no-repeat;mask:var(--veena) center/contain no-repeat;flex:none;vertical-align:middle}
.sample{position:absolute;right:12px;bottom:6px;font:500 10px/12px var(--text);color:var(--ink3);z-index:80;opacity:.0}
"""

VEENA = ("<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24' fill='none' stroke='black' stroke-width='1.6' stroke-linecap='round' stroke-linejoin='round'>"
         "<path d='M3.5 13h17a8.5 7 0 0 1-17 0z'/><path d='M9 20.2h6'/><path d='M9.5 9.5c-1-1.2.8-2 0-3.5M14.5 9.5c-1-1.2.8-2 0-3.5'/></svg>")

out = [CSS]
out.append(".btn .i,.btn2 .i,.btnk .i,.acc .i,.bordered .i,.tab.on .i,.rem .i,.i.b{-webkit-mask-image:var(--mb);mask-image:var(--mb)}")
out.append(".scr{--sig:%s;--wifi:%s;--bat:%s;--wavy:%s;--veena:%s}" % (raw_uri(STATUS['sig']), raw_uri(STATUS['wifi']), raw_uri(STATUS['bat']), raw_uri(WAVY), raw_uri(VEENA)))
for name, inner in ICONS.items():
    # stroke matches the text beside it: 1.5 next to regular text, 2 next to semibold (DESIGN.md section 6)
    out.append(".i-%s{--m:%s;--mb:%s}" % (name, svg_uri(inner, THICK.get(name, '1.5')), svg_uri(inner, THICK.get(name, '2'))))
for k, (f, e, s) in G_LIGHT.items():
    out.append(".vg-%s{background-image:%s}" % (k, raw_uri(glyph_svg(k, f, e, s))))
for k, (f, e, s) in G_DARK.items():
    out.append(".scr.dark .vg-%s{background-image:%s}" % (k, raw_uri(glyph_svg(k, f, e, s))))
open(OUT, 'w').write("\n".join(out) + "\n")
print('wrote', OUT, os.path.getsize(OUT), 'bytes,', len(ICONS), 'icons')
