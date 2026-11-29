"""Renders the kit's PNG, ICO and asset-catalog files. Needs node + Playwright (render.js) and Pillow.
Usage: python3 pngs.py [kitdir]"""
import os, sys, json, subprocess, shutil, tempfile
from PIL import Image
HERE = os.path.dirname(os.path.abspath(__file__))
K = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, '..', 'kit'))
TMP = tempfile.mkdtemp()

def render(svg, size):
    subprocess.run(['node', os.path.join(HERE, 'render.js'), TMP, str(size), svg], check=True, capture_output=True)
    return os.path.join(TMP, os.path.basename(svg)[:-4] + f'-{size}.png')

def save(src, dst, rgb=False):
    os.makedirs(os.path.dirname(dst), exist_ok=True)
    im = Image.open(src)
    if rgb:                                   # App Store and apple-touch icons must have no alpha channel
        im = im.convert('RGB')
    im.save(dst, optimize=True)

# iOS asset catalog (single 1024 size; light, dark, tinted)
ai = os.path.join(K, 'app-icon')
cat = os.path.join(ai, 'AppIcon.appiconset')
save(render(os.path.join(ai, 'app-icon-light.svg'), 1024), os.path.join(cat, 'AppIcon.png'), rgb=True)
save(render(os.path.join(ai, 'app-icon-dark.svg'), 1024), os.path.join(cat, 'AppIcon-Dark.png'))
save(render(os.path.join(ai, 'app-icon-tinted.svg'), 1024), os.path.join(cat, 'AppIcon-Tinted.png'), rgb=True)
json.dump({'images': [
    {'filename': 'AppIcon.png', 'idiom': 'universal', 'platform': 'ios', 'size': '1024x1024'},
    {'appearances': [{'appearance': 'luminosity', 'value': 'dark'}], 'filename': 'AppIcon-Dark.png', 'idiom': 'universal', 'platform': 'ios', 'size': '1024x1024'},
    {'appearances': [{'appearance': 'luminosity', 'value': 'tinted'}], 'filename': 'AppIcon-Tinted.png', 'idiom': 'universal', 'platform': 'ios', 'size': '1024x1024'}],
    'info': {'author': 'xcode', 'version': 1}}, open(os.path.join(cat, 'Contents.json'), 'w'), indent=2)
save(render(os.path.join(ai, 'icon-preview-masked.svg'), 512), os.path.join(ai, 'app-icon-preview-512.png'))

# Web icons
w = os.path.join(K, 'web'); src = os.path.join(w, 'src'); os.makedirs(src, exist_ok=True)
for f in os.listdir(w):
    if f.startswith('src-'):
        shutil.move(os.path.join(w, f), os.path.join(src, f[4:]))
ico = [Image.open(render(os.path.join(src, 'tile-small.svg'), s)).convert('RGBA') for s in (16, 32)]
ico.append(Image.open(render(os.path.join(src, 'tile-main.svg'), 48)).convert('RGBA'))
ico[2].save(os.path.join(w, 'favicon.ico'), sizes=[(16, 16), (32, 32), (48, 48)], append_images=ico[:2])
save(render(os.path.join(src, 'touch.svg'), 180), os.path.join(w, 'apple-touch-icon.png'), rgb=True)
save(render(os.path.join(src, 'tile-main.svg'), 192), os.path.join(w, 'icon-192.png'))
save(render(os.path.join(src, 'tile-main.svg'), 512), os.path.join(w, 'icon-512.png'))
save(render(os.path.join(src, 'maskable.svg'), 512), os.path.join(w, 'icon-maskable-512.png'), rgb=True)

# Logo PNGs (transparent)
s = os.path.join(K, 'svg'); p = os.path.join(K, 'png')
jobs = [(f'veenaai-horizontal-{v}', '1200w') for v in ('colour', 'colour-dark', 'pen', 'black', 'white')]
jobs += [(f'veenaai-horizontal-bilingual-{v}', '1200w') for v in ('colour', 'white')]
jobs += [(f'veenaai-stacked-{v}', '800') for v in ('colour', 'white')] + [('veenaai-stacked-bilingual-colour', '900')]
jobs += [(f'veenaai-symbol-{v}', '1024') for v in ('colour', 'colour-dark', 'pen', 'black', 'white')]
jobs += [('veenaai-wordmark-black', '1200w'), ('veenaai-wordmark-hindi-black', '800w')]
for name, size in jobs:
    save(render(os.path.join(s, name + '.svg'), size), os.path.join(p, f'{name}-{size.rstrip("w")}.png'))
shutil.rmtree(TMP)
print('PNGs written:', sum(len(f) for _, _, f in os.walk(K)), 'files in kit')
