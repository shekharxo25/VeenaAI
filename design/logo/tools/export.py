"""App-icon, Icon Composer, favicon and web-manifest sources for the VeenaAI kit (SVG side; PNGs via render.js + pngs.py).
Usage: python3 export.py [outdir]"""
import os, sys, json
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import mark
OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, '..', 'kit')
PEN_DEEP, WHITE, PEN_DARK = '#18246F', '#FFFFFF', '#86A8FF'

def place(canvas, width_frac, cut='main', dx=0.0, dy=0.0):
    """Transform that puts the mark's bbox at width_frac of the canvas, centred (plus optical nudge)."""
    x0, y0, x1, y1 = mark.BBOX[cut]
    s = canvas * width_frac / (x1 - x0)
    tx = canvas / 2 - s * (x0 + x1) / 2 + dx
    ty = canvas / 2 - s * (y0 + y1) / 2 + dy
    return f'translate({tx:.2f} {ty:.2f}) scale({s:.4f})'

def svg(size, body, label='VeenaAI app icon'):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {size} {size}" width="{size}" height="{size}" role="img" aria-label="{label}">'
            f'<title>{label}</title>{body}</svg>\n')

# iOS icon: full-bleed square (the system applies the mask). Mark at 58% of the width, nudged right 6 px:
# its ink sits left of its box because the stem and headline overhang are on the right.
T = place(1024, 0.58, dx=6)
icons = {
    'app-icon-light.svg':  svg(1024, f'<rect width="1024" height="1024" fill="{PEN_DEEP}"/>' + mark.mark_group(WHITE, 'main', T)),
    'app-icon-dark.svg':   svg(1024, mark.mark_group(PEN_DARK, 'reversed', T)),                       # transparent: iOS draws the dark backdrop
    'app-icon-tinted.svg': svg(1024, '<rect width="1024" height="1024" fill="#000"/>' + mark.mark_group(WHITE, 'reversed', T)),  # greyscale: iOS tints it
    'icon-composer/background.svg': svg(1024, f'<rect width="1024" height="1024" fill="{PEN_DEEP}"/>', 'VeenaAI icon background layer'),
    'icon-composer/mark.svg': svg(1024, mark.mark_group(WHITE, 'main', T), 'VeenaAI icon mark layer'),
    'icon-preview-masked.svg': svg(1024, f'<rect width="1024" height="1024" rx="229" fill="{PEN_DEEP}"/>' + mark.mark_group(WHITE, 'main', T), 'VeenaAI app icon (preview with rounded mask)'),
}
d = os.path.join(OUT, 'app-icon')
for name, s in icons.items():
    p = os.path.join(d, name); os.makedirs(os.path.dirname(p), exist_ok=True); open(p, 'w').write(s)

# Web: rounded tile so the mark holds on light and dark browser chrome. Small cut below 32 px.
w = os.path.join(OUT, 'web'); os.makedirs(w, exist_ok=True)
def tile(cut, frac=0.66, rx=0.22, size=256):
    return svg(size, f'<rect width="{size}" height="{size}" rx="{size*rx:.1f}" fill="{PEN_DEEP}"/>' + mark.mark_group(WHITE, cut, place(size, frac, cut)), 'VeenaAI')
open(os.path.join(w, 'favicon.svg'), 'w').write(tile('small', 0.74))
open(os.path.join(w, 'src-tile-small.svg'), 'w').write(tile('small', 0.74))
open(os.path.join(w, 'src-tile-main.svg'), 'w').write(tile('main', 0.66))
open(os.path.join(w, 'src-maskable.svg'), 'w').write(svg(512, f'<rect width="512" height="512" fill="{PEN_DEEP}"/>' + mark.mark_group(WHITE, 'main', place(512, 0.52)), 'VeenaAI'))
open(os.path.join(w, 'src-touch.svg'), 'w').write(svg(180, f'<rect width="180" height="180" fill="{PEN_DEEP}"/>' + mark.mark_group(WHITE, 'main', place(180, 0.58, dx=1)), 'VeenaAI'))
json.dump({'name': 'VeenaAI', 'short_name': 'VeenaAI', 'icons': [
    {'src': '/icon-192.png', 'sizes': '192x192', 'type': 'image/png'},
    {'src': '/icon-512.png', 'sizes': '512x512', 'type': 'image/png'},
    {'src': '/icon-maskable-512.png', 'sizes': '512x512', 'type': 'image/png', 'purpose': 'maskable'}],
    'theme_color': PEN_DEEP, 'background_color': '#FFFFFF', 'display': 'standalone'}, open(os.path.join(w, 'site.webmanifest'), 'w'), indent=2)
open(os.path.join(w, 'head.html'), 'w').write(
    '<link rel="icon" href="/favicon.ico" sizes="48x48">\n<link rel="icon" href="/favicon.svg" type="image/svg+xml">\n'
    '<link rel="apple-touch-icon" href="/apple-touch-icon.png">\n<link rel="manifest" href="/site.webmanifest">\n'
    f'<meta name="theme-color" content="{PEN_DEEP}">\n')
print('icons written to', os.path.relpath(OUT))
