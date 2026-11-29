"""Story boards: the core loop as one 11-second scene (check a meal, one answer, the plate fills).
Writes src/story.body.html (1440 x 900, copy beside the phone) and src/story-compact.body.html (390 x 844).

Every moving part runs on one 11 s timeline, played once, and holds the payoff. The base CSS of every
element is its FINAL state, so Reduce Motion, a thumbnail or a screenshot shows the result (the poster).
Times below are in milliseconds; P() turns them into keyframe percentages.

Usage: python3 tools/story_boards.py
"""
import json, os

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, '..', 'src')
D = 11000


def P(ms):
    return f'{ms / D * 100:.2f}%'


EASE = 'cubic-bezier(.2,0,0,1)'

# finger (iOS touch indicator): positions in screen points
ACC, SHUTTER, LOG = (195, 724), (195, 764), (195, 724)


def finger_keys():
    def k(t, xy, s, o):
        return f'{P(t)}{{transform:translate({xy[0]-22}px,{xy[1]-22}px) scale({s});opacity:{o}}}'
    return ''.join([
        k(0, ACC, 1, 0), k(600, ACC, 1, 1), k(1050, ACC, 1, 1), k(1150, ACC, .82, 1), k(1300, ACC, 1, 1), k(1500, ACC, 1, 0),
        k(1900, SHUTTER, 1, 0), k(2100, SHUTTER, 1, 1), k(2550, SHUTTER, .82, 1), k(2700, SHUTTER, 1, 1), k(2900, SHUTTER, 1, 0),
        k(5300, LOG, 1, 0), k(5550, LOG, 1, 1), k(6000, LOG, .82, 1), k(6150, LOG, 1, 1), k(6350, LOG, 1, 0), k(D, LOG, 1, 0)])


ACC_CLIP = 'inset(576px 12px 84px 12px round 28px)'   # the accessory's rect inside the capture panel
FULL_CLIP = 'inset(0 0 0 0 round 36px)'

STYLE = f"""
.story-stage{{position:absolute;inset:0;background:var(--ground)}}
.lg-d{{display:none}}.scr.dark .lg-l{{display:none}}.scr.dark .lg-d{{display:inline}}
.device{{position:absolute;width:414px;height:868px;padding:12px;border-radius:60px;background:#101112;box-shadow:0 0 0 1px rgba(23,25,26,.10),0 30px 60px -10px rgba(23,25,26,.28)}}
.device>.scr{{border-radius:48px}}
.fb{{display:block;height:9px;border-radius:5px;background:var(--rule)}}
.pfig{{position:absolute;left:0;right:0;text-align:center;pointer-events:none}}
.pfig .fig{{font-size:46px}}
.pfig .u{{display:block;font:500 15px/20px var(--text);color:var(--ink2);margin-top:4px}}
.pfig .c{{display:block;font:400 13px/18px var(--text);color:var(--ink2)}}
.rl{{display:inline-block;height:1em;overflow:hidden;vertical-align:top;line-height:1}}
.rl>span{{display:block;transform:translateY(-50%);animation:stRoll {D}ms linear both}}
.rl>span>b{{display:block;height:1em;font-weight:inherit}}
@keyframes stRoll{{0%,{P(7100)}{{transform:translateY(0);animation-timing-function:{EASE}}}{P(7650)},100%{{transform:translateY(-50%)}}}}
.newrow{{max-height:76px;overflow:hidden;animation:stRow {D}ms linear both}}
@keyframes stRow{{0%,{P(6750)}{{max-height:0;opacity:0;animation-timing-function:{EASE}}}{P(7000)}{{opacity:.2}}{P(7250)},100%{{max-height:76px;opacity:1}}}}
.story .k-rise{{animation:stRise {D}ms linear both}}
@keyframes stRise{{0%,{P(7000)}{{transform:translateY(var(--dy));animation-timing-function:{EASE}}}{P(7900)},100%{{transform:none}}}}
.acc a{{animation:stPress {D}ms linear both}}
@keyframes stPress{{0%,{P(1050)}{{transform:none}}{P(1150)}{{transform:scale(.96)}}{P(1300)},100%{{transform:none}}}}
.cap{{position:absolute;left:8px;right:8px;top:120px;bottom:8px;z-index:60;background:#161717;clip-path:{ACC_CLIP};opacity:0;overflow:hidden;animation:stCap {D}ms linear both}}
@keyframes stCap{{0%{{clip-path:{ACC_CLIP};opacity:0}}{P(1290)}{{clip-path:{ACC_CLIP};opacity:0}}{P(1300)}{{clip-path:{ACC_CLIP};opacity:1;animation-timing-function:{EASE}}}{P(1800)}{{clip-path:{FULL_CLIP};opacity:1}}{P(2950)}{{clip-path:{FULL_CLIP};opacity:1}}{P(3250)},100%{{clip-path:{FULL_CLIP};opacity:0}}}}
.cap-in{{position:absolute;inset:0;animation:stCapIn {D}ms linear both}}
@keyframes stCapIn{{0%,{P(1400)}{{opacity:0}}{P(1700)},100%{{opacity:1}}}}
.cap .vf{{position:absolute;inset:0}}
.cap .ring{{position:absolute;left:50%;top:38%;width:250px;height:250px;margin:-125px 0 0 -125px;border-radius:50%;box-shadow:0 0 0 1.5px rgba(255,255,255,.7)}}
.cap .shut{{position:absolute;left:50%;bottom:36px;width:72px;height:72px;margin-left:-36px;border-radius:50%;box-shadow:inset 0 0 0 4px #fff}}
.cap .shut::after{{content:"";position:absolute;inset:8px;border-radius:50%;background:#fff;animation:stShut {D}ms linear both}}
@keyframes stShut{{0%,{P(2500)}{{transform:none}}{P(2600)}{{transform:scale(.9)}}{P(2750)},100%{{transform:none}}}}
.flash{{position:absolute;left:8px;right:8px;top:120px;bottom:8px;border-radius:36px;background:#fff;z-index:61;opacity:0;pointer-events:none;animation:stFlash {D}ms linear both}}
@keyframes stFlash{{0%,{P(2700)}{{opacity:0}}{P(2760)}{{opacity:.45}}{P(3000)},100%{{opacity:0}}}}
.vs{{position:absolute;left:8px;right:8px;bottom:8px;height:600px;border-radius:36px;background:var(--surface);z-index:62;box-shadow:0 -10px 30px rgba(23,25,26,.10);transform:translateY(106%);animation:stSheet {D}ms linear both;padding:10px 20px 0}}
@keyframes stSheet{{0%,{P(3000)}{{transform:translateY(106%);animation-timing-function:{EASE}}}{P(3450)}{{transform:none}}{P(6350)}{{transform:none;animation-timing-function:cubic-bezier(.4,0,1,1)}}{P(6700)},100%{{transform:translateY(106%)}}}}
.vs .grabber{{margin:0 auto 14px}}
.vs .vgh *{{animation:none!important;stroke-dashoffset:0!important}}
.vs-b{{position:absolute;left:20px;right:20px;bottom:24px;display:flex;flex-direction:column;gap:10px}}
.up{{animation:stUp {D}ms linear both}}
@keyframes stUp{{0%,{P(3150)}{{opacity:0;transform:translateY(8px);animation-timing-function:{EASE}}}{P(3500)},100%{{opacity:1;transform:none}}}}
.up.d1{{animation-delay:100ms}}.up.d2{{animation-delay:200ms}}.up.d3{{animation-delay:300ms}}.up.d4{{animation-delay:400ms}}
.story .toast{{animation:stToast {D}ms linear both}}
@keyframes stToast{{0%,{P(7200)}{{opacity:0;transform:translateX(-50%) translateY(-20px);animation-timing-function:{EASE}}}{P(7550)},100%{{opacity:1;transform:translateX(-50%)}}}}
.finger{{position:absolute;left:0;top:0;width:44px;height:44px;border-radius:50%;background:rgba(150,156,153,.42);box-shadow:inset 0 0 0 1.5px rgba(255,255,255,.85),0 2px 10px rgba(0,0,0,.25);z-index:90;opacity:0;pointer-events:none;animation:stFinger {D}ms linear both}}
@keyframes stFinger{{{finger_keys()}}}
.steps{{list-style:none;margin:0;padding:0;display:flex;flex-direction:column;gap:26px}}
.step{{display:flex;gap:16px;align-items:flex-start;color:var(--ink3)}}
.step .n{{flex:none;width:32px;height:32px;border-radius:50%;display:flex;align-items:center;justify-content:center;font:600 16px/1 var(--disp);font-variant-numeric:tabular-nums;background:var(--surface2);color:var(--ink3)}}
.step .h{{font:600 22px/28px var(--disp);font-stretch:90%;color:inherit}}
.step .s{{font:400 16px/23px var(--text);color:inherit;margin-top:4px;max-width:440px}}
.step.on{{color:var(--ink)}}.step.on .n{{background:var(--pen);color:var(--onPen)}}.step.on .s{{color:var(--ink2)}}
.st1{{animation:stOn1 {D}ms linear both}}.st1 .n{{animation:stOn1n {D}ms linear both}}
.st2{{animation:stOn2 {D}ms linear both}}.st2 .n{{animation:stOn2n {D}ms linear both}}
@keyframes stOn1{{0%,{P(2900)}{{color:var(--ink)}}{P(3200)},100%{{color:var(--ink3)}}}}
@keyframes stOn1n{{0%,{P(2900)}{{background:var(--pen);color:var(--onPen)}}{P(3200)},100%{{background:var(--surface2);color:var(--ink3)}}}}
@keyframes stOn2{{0%,{P(2900)}{{color:var(--ink3)}}{P(3200)},{P(6300)}{{color:var(--ink)}}{P(6600)},100%{{color:var(--ink3)}}}}
@keyframes stOn2n{{0%,{P(2900)}{{background:var(--surface2);color:var(--ink3)}}{P(3200)},{P(6300)}{{background:var(--pen);color:var(--onPen)}}{P(6600)},100%{{background:var(--surface2);color:var(--ink3)}}}}
.st3{{animation:stOn3 {D}ms linear both}}.st3 .n{{animation:stOn3n {D}ms linear both}}
@keyframes stOn3{{0%,{P(6300)}{{color:var(--ink3)}}{P(6600)},100%{{color:var(--ink)}}}}
@keyframes stOn3n{{0%,{P(6300)}{{background:var(--surface2);color:var(--ink3)}}{P(6600)},100%{{background:var(--pen);color:var(--onPen)}}}}
.cap1,.cap2,.cap3{{position:absolute;left:0;right:0;top:0;text-align:center;font:600 20px/26px var(--disp);font-stretch:90%;color:var(--ink)}}
.cap1{{opacity:0;animation:stC1 {D}ms linear both}}.cap2{{opacity:0;animation:stC2 {D}ms linear both}}.cap3{{animation:stC3 {D}ms linear both}}
@keyframes stC1{{0%,{P(2900)}{{opacity:1}}{P(3200)},100%{{opacity:0}}}}
@keyframes stC2{{0%,{P(2900)}{{opacity:0}}{P(3200)},{P(6300)}{{opacity:1}}{P(6600)},100%{{opacity:0}}}}
@keyframes stC3{{0%,{P(6300)}{{opacity:0}}{P(6600)},100%{{opacity:1}}}}
@media (prefers-reduced-motion:reduce){{.story *{{animation:none!important}}}}
"""

# today before lunch -> after lunch (the logged board's values)
KATORIS = [('Carbs', .41, .67), ('Sodium', .43, .68), ('Fluid', .47, .60), ('Protein', .40, .62), ('Potassium', .28, .44)]
plate = {'size': 330, 'id': 'st', 'hour': 13.2, 'nameSize': 12,
         'label': "Today's plate after lunch. 1,120 milligrams of potassium left of 2,000 today.",
         'katoris': [dict(name=n, val='', frac=b, riseFrom=a, state=0, **({'deciding': True} if n == 'Potassium' else {})) for n, a, b in KATORIS]}
ghost = {'id': 'sg', 'size': 50, 'gap': 12, 'items': [
    {'name': 'Carbs', 'frac': .41, 'add': .29, 'kind': 'ask', 'label': '+52 g'},
    {'name': 'Sodium', 'frac': .43, 'add': .27, 'kind': 'ask', 'label': '+410 mg'},
    {'name': 'Fluid', 'frac': .47, 'add': .13, 'kind': 'ask', 'label': '+0.2 L'},
    {'name': 'Protein', 'frac': .40, 'add': .31, 'kind': 'ask', 'label': '+14 g'},
    {'name': 'Potassium', 'frac': .28, 'add': .28, 'kind': 'less', 'label': '+560 mg'}]}   # the dish as photographed

FIG = ('<div class="pfig" style="top:120px" aria-hidden="true"><span class="fig">1,'
       '<span class="rl"><span><b>4</b><b>1</b></span></span><span class="rl"><span><b>4</b><b>2</b></span></span>0</span>'
       '<span class="u">mg potassium</span><span class="c">left of 2,000 today</span></div>')

BAR_ROW = ('<div class="r"><span class="dish-t"><!--gen:dish {{"kind":"{k}"}}--></span><span class="t"><span class="fb" style="width:{w1}px"></span>'
           '<span class="fb" style="width:{w2}px;margin-top:9px;opacity:.7"></span></span><i class="vg vg-go s16"></i></div>')

PHONE = f"""<div class="scr {{{{theme}}}}" role="img" aria-label="VeenaAI. Kamla checks her lunch, rajma chawal. The answer is Have less, decided by kidney health. She logs the swap, and the plate shows 1,120 milligrams of potassium left of 2,000 today.">
<!--sb-->
<div class="content" aria-hidden="true">
  <div class="hs between ltwrap" style="padding-top:10px;align-items:flex-start">
    <div><h1 class="lt">Today</h1><p class="dateline" style="margin-top:2px">Thursday, 26 November</p></div>
    <span class="gbtn" style="margin-top:-2px"><span class="num6" style="font-size:17px;color:var(--ink)">K</span></span>
  </div>
  <section class="card" style="margin-top:14px;padding:10px 8px 10px;position:relative">
    <div class="hs center"><!--gen:plate {json.dumps(plate, separators=(',', ':'))}--></div>
    {FIG}
  </section>
  <h2 class="sh">Logged today</h2>
  <div class="grp">
    <div class="newrow"><div class="r"><span class="dish-t"><!--gen:dish {{"kind":"rajma"}}--></span>
      <span class="t"><span class="bd">Lunch, 1:14 PM</span><span class="s">Rajma chawal, with the swap</span></span>
      <span class="hs g4"><i class="vg vg-go s16"></i><span class="fn vw vw-go">Go ahead</span></span></div></div>
    {BAR_ROW.format(k='chana', w1=150, w2=110)}
    {BAR_ROW.format(k='idli', w1=130, w2=150)}
  </div>
</div>
<div class="fade-bottom"></div>
<!--acc:Check my lunch-->
<!--tabs:today-->
<div class="cap" aria-hidden="true"><div class="cap-in">{{SCENE}}<span class="ring"></span><span class="shut"></span></div></div>
<div class="flash"></div>
<div class="vs" aria-hidden="true">
  <div class="grabber"></div>
  <span class="fb up" style="width:110px"></span>
  <p class="t2 up" style="margin-top:8px">Rajma chawal</p>
  <span class="fb up" style="width:180px;margin-top:10px;opacity:.7"></span>
  <div class="hs g16 up d1" style="margin-top:20px"><!--gen:glyph {{"kind":"less","size":56}}--><div><p class="lt c-less">Have less</p><p class="hl" style="margin-top:2px">Decided by kidney health</p></div></div>
  <div class="up d2" style="margin-top:22px"><!--gen:ghost {json.dumps(ghost, separators=(',', ':'))}--></div>
  <div class="well up d3" style="margin-top:14px;padding:12px 14px"><p class="fn c-ink2">Try instead</p><p class="hd" style="margin-top:2px">½ katori rajma, soaked and boiled twice, with 1 katori rice</p>
    <p class="hs g4" style="margin-top:6px"><i class="vg vg-go s16"></i><span class="fn"><span class="vw vw-go">Go ahead</span> for every condition</span></p></div>
  <div class="vs-b up d4"><span class="btn xl">Log the swap</span><span class="btn2">Log as it is</span></div>
</div>
<div class="toast" aria-hidden="true">Lunch logged<span class="btnp">Undo</span></div>
<span class="finger" aria-hidden="true"></span>
<!--home-->
</div>"""

STEPS = [('Check my lunch', 'Point the camera at the plate before eating.'),
         ('Have less, decided by kidney health', 'One answer for every condition at once, with a swap that works for all of them.'),
         ('Log the swap', 'The plate shows what is left of the day.')]


def desktop():
    steps = ''.join(f'<li class="step st{i+1}{" on" if i == 2 else ""}"><span class="n">{i+1}</span><div><p class="h">{h}</p><p class="s">{s}</p></div></li>'
                    for i, (h, s) in enumerate(STEPS))
    body = f"""<main class="scr {{{{theme}}}} story" style="width:1440px;height:900px">
<div class="story-stage"></div>
<section style="position:absolute;left:120px;top:150px;width:560px" aria-label="The core loop">
  <span class="lg-l"><!--gen:logo {{"art":"horizontal","variant":"colour","h":34}}--></span><span class="lg-d"><!--gen:logo {{"art":"horizontal","variant":"colour-dark","h":34}}--></span>
  <h1 style="margin-top:40px;font:600 46px/52px var(--disp);font-stretch:90%;letter-spacing:-.6px;color:var(--ink)">One answer for every meal, checked against all your conditions.</h1>
  <ol class="steps" style="margin-top:44px">{steps}</ol>
  <p class="fn c-ink2" style="margin-top:44px">Kamla is a sample person. Values are illustrative.</p>
</section>
<div class="device" style="left:860px;top:96px">{PHONE}</div>
</main>"""
    return {'title': 'Story: check before you eat', 'w': 1440, 'h': 900, 'style': STYLE}, body


def compact():
    caps = ''.join(f'<p class="cap{i+1}">{h}</p>' for i, (h, _) in enumerate(STEPS))
    body = f"""<main class="scr {{{{theme}}}} story" style="width:390px;height:844px">
<div class="story-stage"></div>
<div style="position:absolute;left:16px;right:16px;top:40px;height:26px" aria-hidden="true">{caps}</div>
<p class="fn c-ink2" style="position:absolute;left:0;right:0;top:74px;text-align:center">Kamla is a sample person. Values are illustrative.</p>
<div class="device" style="left:50%;top:116px;margin-left:-207px;transform:scale(.86);transform-origin:50% 0">{PHONE}</div>
</main>"""
    return {'title': 'Story, compact', 'w': 390, 'h': 844, 'style': STYLE}, body


if __name__ == '__main__':
    scene = open(os.path.join(HERE, 'scene_vf.svg'), encoding='utf8').read()
    for name, fn in (('story', desktop), ('story-compact', compact)):
        head, body = fn()
        body = body.replace('{SCENE}', scene)
        open(os.path.join(SRC, f'{name}.body.html'), 'w', encoding='utf8').write('<!--' + json.dumps(head, ensure_ascii=False) + '-->\n' + body + '\n')
        print('wrote', name)
