"""Builds the capture-surface boards (DESIGN.md 9.4): log-sheet (menu), voice, camera, barcode-scan, photos.
Writes src/<board>.body.html; build them with mk.py afterwards."""
import re, random, os

SRC = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'src')
today = open(os.path.join(SRC, 'today.body.html'), encoding='utf8').read()
behind = today[today.index('<!--sb-->') + len('<!--sb-->'):today.index('<!--acc:')]
GREY = f'<div class="greyed" aria-hidden="true">{behind.strip()}\n<!--tabs:today-->\n</div>'
SCENE = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'scene_vf.svg'), encoding='utf8').read()

def board(name, title, body, style=''):
    hdr = '<!--{"title":"%s","w":390,"h":844,"style":"%s"}-->\n' % (title, style.replace('"', '\\"'))
    open(os.path.join(SRC, name + '.body.html'), 'w', encoding='utf8').write(hdr + body)
    print('wrote', name)

def row(href, icon, label, hint):
    return (f'<a class="mrow" role="listitem" href="{href}"><span class="tile"><i class="i i-{icon} s22"></i></span>'
            f'<span class="t"><span class="bd">{label}</span><span class="s">{hint}</span></span><i class="i i-chev-r s16 chev"></i></a>')

def tool(href, icon, label):
    return (f'<a class="tool" href="{href}"><span class="tic"><i class="i i-{icon}"></i>'
            f'<span class="badge"><i class="i i-plus b"></i></span></span>{label}</a>')

DSEG_CSS = '.dseg{display:flex;gap:2px;padding:3px;margin:12px 6px 0;border-radius:12px;background:rgba(255,255,255,.08)}.dseg>span,.dseg>a{flex:1;height:36px;border-radius:9px;display:flex;align-items:center;justify-content:center;font:500 15px/1 var(--text);color:var(--dvInk2)!important}.dseg>.on{background:#3B403E;color:var(--dvInk)!important;font-weight:600}'
STOP = '<span style="width:18px;height:18px;border-radius:4px;background:currentColor;display:block"></span>'

# 1. capture menu (phase 1)
menu = f'''<main class="scr {{{{theme}}}}">
{GREY}
<!--sb-->
<section class="cpanel" aria-label="Check my lunch">
  <div class="hs between" style="align-items:baseline;padding:0 4px">
    <h1 class="t2">Check my lunch</h1>
    <span class="sub c-ink2">1:12 PM</span>
  </div>
  <p class="fn c-ink2" style="margin:12px 4px 8px">Your usual</p>
  <div class="hs g8" style="overflow:hidden;margin-right:-16px">
    <a class="chip out" href="verdict-less.dc.html">Rajma chawal, 1 katori</a>
    <a class="chip out" href="verdict-go.dc.html">Idli sambar</a>
    <span class="chip out">Dal roti</span>
  </div>
  <div class="mrows" role="list">
    {row('camera.dc.html', 'camera', 'Take a photo', 'Point at your plate or thali')}
    {row('barcode-scan.dc.html', 'barcode', 'Scan a packet', 'The barcode or the nutrition label')}
    {row('photos.dc.html', 'photo', 'From your photos', 'A photo you already took')}
    {row('voice.dc.html', 'mic', 'Say it', 'Speak in Hindi or English')}
    {row('menu.dc.html', 'menucard', 'Restaurant menu', 'Photograph the menu')}
    {row('search.dc.html', 'search', 'Search dishes', 'Type a dish name')}
  </div>
  <div class="hs between g12" style="margin-top:8px;padding-left:4px">
    <p class="fn c-ink2">1 full check left today. Safety checks always run.</p>
    <a class="xcirc" href="today.dc.html" aria-label="Close"><i class="i i-x s18 b"></i></a>
  </div>
</section>
<!--home-->
</main>
'''
board('log-sheet', 'Check my lunch: capture menu', menu, '.mrows{margin:10px -16px 0;border-top:1px solid var(--rule)}.mrow{position:relative;display:flex;align-items:center;gap:12px;min-height:56px;padding:6px 16px;color:var(--ink)!important}.mrow+.mrow::before{content:"";position:absolute;top:0;left:64px;right:0;height:1px;background:var(--rule);transform:scaleY(.6)}.mrow .t{flex:1;min-width:0}.mrow .s{display:block;font:400 14px/19px var(--text);color:var(--ink2)}.mrow .tile{width:36px;height:36px;border-radius:10px}.mrow:active{background:var(--surface2)}.i.s22{width:22px;height:22px}')

# 2. voice recorder (phase 2a)
random.seed(7)
bars = []
for k in range(64):
    t = k / 63
    amp = 6 + 46 * abs(random.gauss(0.45, 0.25)) * (0.35 + 0.65 * t)
    cls = ' class="o"' if k < 18 else ''
    bars.append(f'<i{cls} style="height:{min(54, amp):.0f}px"></i>')
live = ''.join(f'<i class="lv" style="height:{h}px;animation-delay:-{d}s"></i>' for h, d in ((30, .1), (44, .35), (22, .6), (38, .2), (26, .5)))
voice = f'''<main class="scr {{{{theme}}}}">
{GREY}
<!--sb-->
<section class="dev" aria-label="Recording. Say what you are eating. Double-tap Done when you have finished.">
  <div class="disp" style="height:318px">
    <p lang="hi" style="position:absolute;left:22px;right:22px;top:18px;color:var(--dvInk);font:500 23px/36px var(--text)"><span class="u-pen" style="animation-delay:500ms">एक कटोरी राजमा</span> और <span class="u-pen" style="animation-delay:800ms">एक कटोरी चावल</span>, <span class="u-pen" style="animation-delay:1100ms">थोड़ा सलाद</span></p>
    <p class="dcap" style="position:absolute;left:22px;top:100px;text-align:left;font-size:13px">Tap a word to fix it</p>
    <div class="wave" style="left:18px;right:50%;top:146px;height:60px;padding-right:4px">{''.join(bars)}{live}</div>
    <div class="ahead" style="left:50%;right:18px;top:176px"></div>
    <div class="ph" style="left:50%;top:132px;height:88px"></div>
    <p class="dtimer" style="position:absolute;left:0;right:0;top:232px" aria-label="6 seconds">00:0<span class="roll"><span><b>5</b><b>6</b></span></span></p>
    <p class="dcap hs center g8" style="position:absolute;left:0;right:0;top:278px"><span>Listening in Hindi</span><span class="avatar" style="width:22px;height:22px;font-size:11px;background:#2B2F2E;color:var(--dvInk);box-shadow:none">K</span></p>
  </div>
  <div class="rbtns">
    <a class="rb2" href="voice-confirm.dc.html"><span class="rbtn">{STOP}</span>Done</a>
    <button class="rb2"><span class="rbtn big"><i class="i i-pause s28 b"></i><span class="rdot"></span></span>Pause</button>
    <a class="rb2" href="log-sheet.dc.html"><span class="rbtn"><i class="i i-trash s24"></i></span>Delete</a>
  </div>
</section>
<!--home:light-->
</main>
'''
board('voice', 'Say it: recording', voice, '.wave i.lv{background:var(--dvPen);opacity:1;animation:lv 900ms ease-in-out infinite alternate}@keyframes lv{from{transform:scaleY(.35)}to{transform:scaleY(1)}}@media (prefers-reduced-motion:reduce){.wave i.lv{animation:none}}')

# 3. camera (phase 2b)
camera = f'''<main class="scr {{{{theme}}}}">
{GREY}
<!--sb-->
<section class="dev" style="top:58px" aria-label="Camera. Point at your plate.">
  <div class="disp" style="height:calc(100% - 170px)">
    {SCENE}
    <div style="position:absolute;inset:0;background:rgba(0,0,0,.18)"></div>
    <div class="guide-c" aria-hidden="true"></div>
    <p class="hpill" style="top:18px">Fit the plate inside the circle</p>
    <p class="hpill" style="bottom:18px">Keep a katori or spoon in view for size</p>
    <a class="gbtn" href="log-sheet.dc.html" aria-label="Close" style="position:absolute;left:14px;top:14px;background:rgba(18,20,19,.55);color:#fff;box-shadow:none"><i class="i i-x s18 b"></i></a>
  </div>
  <div class="dseg" role="radiogroup" aria-label="What are you photographing"><span class="on" role="radio" aria-checked="true">Dish</span><a href="barcode-scan.dc.html" role="radio" aria-checked="false">Barcode</a><a href="barcode-notfound.dc.html" role="radio" aria-checked="false">Label</a></div>
  <div class="rbtns" style="align-items:center;padding-top:12px">
    <button class="rb2"><span class="rbtn"><i class="i i-bolt s24"></i></span>Flash</button>
    <a class="rb2" href="portion.dc.html" aria-label="Take photo"><span class="shutter"></span></a>
    <a class="rb2" href="photos.dc.html"><span class="rbtn"><i class="i i-photo s24"></i></span>Photos</a>
  </div>
</section>
<!--home:light-->
</main>
'''
board('camera', 'Take a photo: camera', camera,
      '.guide-c{position:absolute;left:50%;top:50%;width:280px;height:280px;margin:-140px 0 0 -140px;border-radius:50%;border:2px dashed rgba(255,255,255,.85)}'
      '.hpill{position:absolute;left:50%;transform:translateX(-50%);white-space:nowrap;padding:7px 14px;border-radius:16px;background:rgba(18,20,19,.62);color:#fff;font:500 14px/18px var(--text)}'
      '.dev .rbtns .rb2 .rbtn{width:58px;height:58px}' + DSEG_CSS)

# 4. barcode scan (phase 2c)
bc = ''.join(f'<rect x="{x}" y="0" width="{w}" height="64" fill="#17191A"/>' for x, w in ((0,3),(5,1.5),(8,4),(14,1.5),(17,2.5),(22,1.5),(25,4),(31,2),(35,1.5),(38,3),(43,1.5),(46,4),(52,2),(56,1.5),(59,3),(64,2),(68,1.5),(71,4),(77,2),(81,1.5),(84,3),(89,2),(93,4),(99,1.5),(102,3)))
packet = f'''<svg class="vf" viewBox="0 0 360 340" width="100%" height="100%" preserveAspectRatio="xMidYMid slice" role="img" aria-label="A food packet held up to the camera, its barcode in view">
  <rect width="360" height="340" fill="#3A3530"/>
  <rect x="-20" y="210" width="400" height="160" fill="#4A433C"/>
  <g transform="rotate(-6 180 170)">
    <rect x="70" y="40" width="220" height="260" rx="10" fill="#D9C9A4"/>
    <rect x="70" y="40" width="220" height="70" rx="10" fill="#B9532E"/>
    <rect x="70" y="96" width="220" height="14" fill="#B9532E"/>
    <text x="92" y="82" fill="#F7EEDB" style="font:600 22px var(--disp)">Daily Grain</text>
    <text x="92" y="140" fill="#5A4A33" style="font:500 15px var(--text)">Masala oats, 40 g</text>
    <rect x="118" y="178" width="124" height="84" rx="4" fill="#FFFFFF"/>
    <g transform="translate(129 186)">{bc}</g>
    <text x="180" y="257" text-anchor="middle" fill="#17191A" style="font:500 9px var(--disp);letter-spacing:1px">8 901234 567890</text>
  </g>
</svg>'''
barcode = f'''<main class="scr {{{{theme}}}}">
{GREY}
<!--sb-->
<section class="dev" aria-label="Scanning a barcode">
  <a class="disp" href="barcode.dc.html" style="display:block;height:330px" aria-label="Found Daily Grain masala oats. Open the label values.">
    {packet}
    <div style="position:absolute;inset:0;background:rgba(0,0,0,.18)"></div>
    <div class="ph h" style="left:84px;right:84px;top:198px"></div>
    <div class="found"><span class="bcn" aria-label="Barcode 8 901234 567890">8 901234 56<span class="roll"><span><b>1</b><b>7</b></span></span><span class="roll"><span style="animation-delay:80ms"><b>3</b><b>8</b></span></span><span class="roll"><span style="animation-delay:160ms"><b>5</b><b>9</b></span></span><span class="roll"><span style="animation-delay:240ms"><b>2</b><b>0</b></span></span></span><span class="hs g8"><i class="i i-check s18 b" style="color:var(--dvPen)"></i>Found: Daily Grain masala oats</span></div>
    <span class="gbtn" style="position:absolute;left:14px;top:14px;background:rgba(18,20,19,.55);color:#fff;box-shadow:none" aria-hidden="true"><i class="i i-x s18 b"></i></span>
  </a>
  <div class="dseg" role="radiogroup" aria-label="What are you scanning"><a href="camera.dc.html" role="radio" aria-checked="false">Dish</a><span class="on" role="radio" aria-checked="true">Barcode</span><a href="barcode-notfound.dc.html" role="radio" aria-checked="false">Label</a></div>
  <div class="rbtns" style="padding-top:12px">
    <button class="rb2"><span class="rbtn"><i class="i i-bolt s24"></i></span>Torch</button>
    <button class="rb2"><span class="rbtn big"><i class="i i-pause s28 b"></i></span>Pause</button>
    <button class="rb2"><span class="rbtn"><i class="i i-pencil s24"></i></span>Type it</button>
  </div>
</section>
<!--home:light-->
</main>
'''
board('barcode-scan', 'Scan a packet: barcode', barcode,
      '.found{position:absolute;left:12px;right:12px;bottom:12px;display:flex;flex-direction:column;gap:2px;padding:12px 14px;border-radius:20px;background:rgba(18,20,19,.78);color:var(--dvInk);font:600 17px/22px var(--text);animation:fadeIn 260ms 600ms both}'
      '.dev .ph.h{animation:settle 700ms var(--ease) both}@keyframes settle{from{transform:translateY(-70px)}}.bcn{font:600 15px/1 var(--disp);font-stretch:90%;font-variant-numeric:tabular-nums;letter-spacing:1px;color:var(--dvInk2);margin-bottom:4px}' + DSEG_CSS)

# 5. photos (phase 2d)
def thumb(seed, sel=False):
    r = random.Random(seed)
    tones = [('#7A3B2A', '#EFE6D2', '#6E8F4E'), ('#C98A2B', '#F2E7CE', '#8A4B2F'), ('#E7D9B5', '#9C5A2C', '#5F7F45'), ('#B54A2E', '#EADFC6', '#D9B65C')]
    a, b, c = tones[seed % 4]
    bg = ['#4E4740', '#5A5148', '#463F38', '#61574C'][seed % 4]
    k = ''.join(f'<circle cx="{x}" cy="{y}" r="{rr}" fill="{col}"/>' for x, y, rr, col in ((34 + r.randint(-4, 4), 36, 15, a), (66, 40 + r.randint(-4, 4), 18, b), (52, 70, 12, c)))
    chk = '<span class="tsel"><i class="i i-check s14 b"></i></span>' if sel else ''
    lab = 'Today, 1:10 PM' if sel else 'Earlier photo'
    return (f'<span class="th{" on" if sel else ""}" role="img" aria-label="{lab}"><svg viewBox="0 0 100 100" width="100%" height="100%" aria-hidden="true">'
            f'<rect width="100" height="100" fill="{bg}"/><circle cx="50" cy="52" r="44" fill="#D5D8D5"/><circle cx="50" cy="52" r="38" fill="#ECEEEB"/>{k}</svg>{chk}</span>')
grid = ''.join(thumb(i, i == 0) for i in range(9))
photos = f'''<main class="scr {{{{theme}}}}">
{GREY}
<!--sb-->
<section class="cpanel" style="padding-bottom:18px" aria-label="From your photos">
  <div class="hs between" style="padding:0 4px">
    <a class="xcirc" href="log-sheet.dc.html" aria-label="Back to the tools"><i class="i i-chev-l s18 b"></i></a>
    <h1 class="hl">From your photos</h1>
    <a class="xcirc" href="today.dc.html" aria-label="Close"><i class="i i-x s18 b"></i></a>
  </div>
  <div class="seg" style="margin:14px 4px 12px"><span class="on">Recent</span><span>Albums</span></div>
  <div class="pgrid">{grid}</div>
  <p class="fn c-ink2" style="margin:10px 4px 12px">Photos stay on this iPhone. VeenaAI sees only the one you choose.</p>
  <a class="btn xl" href="portion.dc.html">Check this photo</a>
</section>
<!--home-->
</main>
'''
board('photos', 'From your photos: inline picker', photos,
      '.pgrid{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:4px;border-radius:20px;overflow:hidden}'
      '.th{position:relative;display:block;aspect-ratio:1/1}.th svg{display:block}'
      '.th.on::after{content:"";position:absolute;inset:0;box-shadow:inset 0 0 0 3px var(--pen)}'
      '.tsel{position:absolute;right:6px;bottom:6px;width:24px;height:24px;border-radius:12px;background:var(--pen);color:var(--onPen);display:flex;align-items:center;justify-content:center;box-shadow:0 0 0 2px #fff}')

# 6. barcode not found: recovery inside the same card (DESIGN.md 9.4, C18)
packet2 = packet.replace('Daily Grain', 'Kesar Khakhra').replace('Masala oats, 40 g', 'Methi khakhra, 200 g').replace('#B9532E', '#5E7A3A').replace('8 901234 567890', '8 906012 345678')
notfound = f'''<main class="scr {{{{theme}}}}">
{GREY}
<!--sb-->
<section class="dev" aria-label="Barcode not found">
  <div class="disp" style="height:330px">
    {packet2}
    <div style="position:absolute;inset:0;background:rgba(0,0,0,.30)"></div>
    <div class="ph h" style="left:84px;right:84px;top:150px;opacity:.5"></div>
    <div class="nf">
      <p class="hl" style="color:var(--dvInk)">We don't know this barcode yet</p>
      <p class="dcap" style="text-align:left;margin-top:2px">Many local packets aren't listed. The nutrition label works just as well.</p>
      <div class="vs g8" style="margin-top:12px">
        <a class="btn sm" href="barcode.dc.html" style="background:var(--dvPen);color:#121413!important"><i class="i i-camera s18 b"></i>Photograph the label</a>
        <button class="btn2 sm" style="background:rgba(255,255,255,.10);color:var(--dvInk)!important">Type the number</button>
      </div>
    </div>
    <span class="gbtn" style="position:absolute;left:14px;top:14px;background:rgba(18,20,19,.55);color:#fff;box-shadow:none" aria-hidden="true"><i class="i i-x s18 b"></i></span>
  </div>
  <div class="dseg" role="radiogroup" aria-label="What are you scanning"><a href="camera.dc.html" role="radio" aria-checked="false">Dish</a><span class="on" role="radio" aria-checked="true">Barcode</span><a href="barcode.dc.html" role="radio" aria-checked="false">Label</a></div>
  <div class="rbtns" style="padding-top:12px">
    <button class="rb2"><span class="rbtn"><i class="i i-bolt s24"></i></span>Torch</button>
    <button class="rb2"><span class="rbtn big"><i class="i i-play s28 b"></i></span>Scan again</button>
    <a class="rb2" href="search.dc.html"><span class="rbtn"><i class="i i-search s24"></i></span>Search</a>
  </div>
</section>
<!--home:light-->
</main>
'''
board('barcode-notfound', 'Scan a packet: barcode not found', notfound,
      '.nf{position:absolute;left:12px;right:12px;bottom:12px;padding:14px;border-radius:20px;background:rgba(18,20,19,.86);animation:fadeIn 260ms 300ms both}' + DSEG_CSS)
