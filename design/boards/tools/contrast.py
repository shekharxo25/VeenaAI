def lum(h):
    h=h.lstrip('#'); r,g,b=[int(h[i:i+2],16)/255 for i in (0,2,4)]
    f=lambda c: c/12.92 if c<=0.03928 else ((c+0.055)/1.055)**2.4
    return 0.2126*f(r)+0.7152*f(g)+0.0722*f(b)
def cr(a,b):
    la,lb=lum(a),lum(b); hi,lo=max(la,lb),min(la,lb); return (hi+0.05)/(lo+0.05)
L=dict(ground='#ECEEEB',surface='#FFFFFF',surface2='#F4F5F3',ink='#17191A',ink2='#555C59',ink3='#7C8380',rule='#DCE0DD',pen='#2539A6',penDeep='#18246F',go='#17804C',goFill='#1E9A5C',less='#8F5300',lessFill='#E19A0C',skip='#B3261E',skipFill='#DC3B2E',ask='#555C59')
D=dict(ground='#121413',surface='#1C1F1E',surface2='#252928',ink='#F2F3F1',ink2='#A7AEAA',ink3='#7E8682',rule='#2E3331',pen='#8DA0FF',penDeep='#C9D2FF',go='#5FD39A',goFill='#2FA46B',less='#F5B94F',lessFill='#C9860A',skip='#FF8A80',skipFill='#D9483D',ask='#A7AEAA')
import sys
for name,P in (('LIGHT',L),('DARK',D)):
    print(f'== {name} text on backgrounds (need 4.5)')
    for t in ['ink','ink2','ink3','pen','penDeep','go','less','skip','ask']:
        row=[f'{t:8}']
        for bg in ['ground','surface','surface2']:
            v=cr(P[t],P[bg]); row.append(f'{bg}:{v:5.2f}{"" if v>=4.5 else "*"}')
        print('  '.join(row))
    print(f'-- {name} glyph fills vs surface/ground (graphic 3:1) and symbol on fill')
    for f in ['goFill','lessFill','skipFill','ask','pen']:
        print(f'{f:9} vs surface {cr(P[f],P["surface"]):4.2f} vs ground {cr(P[f],P["ground"]):4.2f} | white on fill {cr("#FFFFFF",P[f]):4.2f} | dark #17191A on fill {cr("#17191A",P[f]):4.2f} | #121413 {cr("#121413",P[f]):4.2f}')
    print(f'white on pen (button label) {cr("#FFFFFF",P["pen"]):.2f}; ground on pen {cr(P["ground"],P["pen"]):.2f}; rule vs surface {cr(P["rule"],P["surface"]):.2f}')
if len(sys.argv)>2: print(cr(sys.argv[1],sys.argv[2]))
