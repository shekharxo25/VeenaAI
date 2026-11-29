"""Assemble a .dc.html board from a body file.

Usage: python3 -I mk.py <src/name.body.html> <out project dir>
The body file starts with a JSON header line:  <!--{"title":"Today","w":390,"h":844,"lang":"en"}-->
then the markup for the board (normally one <main class="scr {{theme}}"> ... </main>).

Directives expanded inside the body:
  <!--sb-->                 status bar + Dynamic Island (dark text);  <!--sb:light--> white text (camera, cooking)
  <!--home-->               home indicator;  <!--home:light-->
  <!--tabs:today-->         tab bar with that tab active (today|kitchen|health|family); add :hi for Hindi labels
  <!--acc:Label|href-->     Check a meal accessory with label and link (default href log-sheet.dc.html)
  <!--gen:KIND {json}-->    output of gen.py (plate | glyph | ghost | rhythm)
"""
import json, re, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import gen

FONTS = ('<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin="">'
         '<link href="https://fonts.googleapis.com/css2?family=Anek+Latin:wdth,wght@75..125,400..600&amp;family=Anek+Devanagari:wght@400..600&amp;family=Hind:wght@400;500;600&amp;display=swap" rel="stylesheet">')

TABS = {
    'en': [('today', 'Today', 'plate', 'today.dc.html'), ('kitchen', 'Kitchen', 'pan', 'kitchen.dc.html'),
           ('health', 'Health', 'health', 'health.dc.html'), ('family', 'Family', 'people', 'family.dc.html')],
    'hi': [('today', 'आज', 'plate', 'today-hi.dc.html'), ('kitchen', 'रसोई', 'pan', 'kitchen.dc.html'),
           ('health', 'सेहत', 'health', 'health.dc.html'), ('family', 'परिवार', 'people', 'family.dc.html')],
}

def sb(light=False):
    c = ' light' if light else ''
    return (f'<div class="sb{c}" aria-hidden="true"><span class="time">9:41</span>'
            '<span class="ic"><i class="s1"></i><i class="s2"></i><i class="s3"></i></span></div><div class="di" aria-hidden="true"></div>')

def tabs(active, lang='en'):
    out = ['<nav class="tabs" aria-label="Tabs">']
    for key, label, icon, href in TABS[lang]:
        on = ' on' if key == active else ''
        cur = ' aria-current="page"' if key == active else ''
        out.append(f'<a class="tab{on}" href="{href}"{cur}><i class="i i-{icon} s24"></i>{label}</a>')
    out.append('</nav>')
    return ''.join(out)

def acc(label, href='log-sheet.dc.html'):
    return f'<div class="acc"><a href="{href}"><i class="i i-viewfinder s20 b"></i>{label}</a></div>'

def expand(body):
    body = re.sub(r'<!--sb(:light)?-->', lambda m: sb(bool(m.group(1))), body)
    body = re.sub(r'<!--home(:light)?-->', lambda m: f'<div class="home{" light" if m.group(1) else ""}" aria-hidden="true"></div>', body)
    body = re.sub(r'<!--tabs:(\w+)(?::(\w+))?-->', lambda m: tabs(m.group(1), m.group(2) or 'en'), body)
    def _acc(m):
        parts = m.group(1).split('|')
        return acc(parts[0], parts[1] if len(parts) > 1 else 'log-sheet.dc.html')
    body = re.sub(r'<!--acc:(.*?)-->', _acc, body)
    def _gen(m):
        kind, js = m.group(1), m.group(2)
        return getattr(gen, kind)(json.loads(js))
    body = re.sub(r'<!--gen:(\w+) (\{.*?\})-->', _gen, body, flags=re.S)
    return body

def main(src, outdir):
    text = open(src, encoding='utf8').read()
    m = re.match(r'\s*<!--(\{.*?\})-->', text, re.S)
    meta = json.loads(m.group(1)) if m else {}
    body = expand(text[m.end():] if m else text).strip()
    w, h = meta.get('w', 390), meta.get('h', 844)
    lang = meta.get('lang', 'en')
    title = meta.get('title', os.path.basename(src))
    extra_style = meta.get('style', '')
    props = {"theme": {"editor": "enum", "options": ["light", "dark"], "default": meta.get('theme', 'light'), "section": "Appearance"},
             "$preview": {"width": w, "height": h}}
    html = f'''<!doctype html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<title>{title}</title>
<script src="./support.js"></script>
<link rel="stylesheet" href="veena.css">
</head>
<body>
<x-dc>
<helmet>
{FONTS}
<style>body{{margin:0;background:#C9CDCA}}{extra_style}</style>
</helmet>
{body}
</x-dc>
<script type="text/x-dc" data-dc-script data-props='{json.dumps(props, separators=(",", ":"))}'>
class Component extends DCLogic {{
  renderVals() {{ return {{ theme: (this.props.theme ?? '{meta.get('theme', 'light')}') === 'dark' ? 'dark' : '' }}; }}
}}
</script>
</body>
</html>
'''
    name = os.path.basename(src).replace('.body.html', '.dc.html')
    out = os.path.join(outdir, name)
    open(out, 'w', encoding='utf8').write(html)
    print('built', out, len(html), 'bytes')

if __name__ == '__main__':
    for s in sys.argv[1:-1]:
        main(s, sys.argv[-1])
