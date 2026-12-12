# Builds the logo SVGs into the current folder from ribbon.py (next to this file). Usage: build.py <Noto Sans Bold .ttf>
import pathlib, sys, pathops
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen

SRC=pathlib.Path(__file__).with_name('ribbon.py').read_text()
FONT=TTFont(sys.argv[1])
INK,FRONT,BACK='#0F172A','#2563EB','#163A8A'

def faces(width,stroke,start=None):
    g={}
    exec(SRC[:SRC.index("open('cv-ribbon.svg'")].replace('W,DEG=34,72',f'W,DEG={width},72').replace('P=[(108,114),[(96,90),(42,82)',start or 'P=[(108,114),[(96,90),(42,82)'),g)
    n=g['n']; pt=lambda p,k:(p[0]+k*n[0]/2,p[1]+k*n[1]/2); out=[]
    for front,cs in g['runs']:
        p=pathops.Path(); p.moveTo(*pt(cs[0][0],-1))
        for c in cs: p.cubicTo(*[v for q in c[1:] for v in pt(q,-1)])
        p.lineTo(*pt(cs[-1][3],1))
        for c in reversed(cs): p.cubicTo(*[v for q in c[2::-1] for v in pt(q,1)])
        p.close()
        out.append((front,union([p,outline(p,stroke)])))
    return out
def outline(p,w):
    s=pathops.Path(p); s.stroke(w,pathops.LineCap.ROUND_CAP,pathops.LineJoin.ROUND_JOIN,4); s.convertConicsToQuads(); return s
def union(ps):
    r=ps[0]
    for p in ps[1:]: r=pathops.op(r,p,pathops.PathOp.UNION)
    return r
def d(p):
    pen=SVGPathPen(None,lambda v:f'{v:.1f}'.removesuffix('.0')); p.draw(pen); return pen.getCommands()
def bounds(fs):
    b=[p.bounds for _,p in fs]
    return min(x[0] for x in b),min(x[1] for x in b),max(x[2] for x in b),max(x[3] for x in b)
def colour(fs,front,back): return ''.join(f'<path fill="{front if f else back}" d="{d(p)}"/>' for f,p in fs)
def mono(fs,col,gap=10):
    # one colour: cut a gap around whatever lies on top, so the folds still read
    shown=[]
    for i,(_,p) in enumerate(fs):
        for _,q in fs[i+1:]: p=pathops.op(p,union([q,outline(q,gap)]),pathops.PathOp.DIFFERENCE)
        shown.append(p)
    return f'<path fill="{col}" d="{d(union(shown))}"/>'
def word(text,size,x,y,col):
    cmap,gs,k=FONT.getBestCmap(),FONT.getGlyphSet(),size/FONT['head'].unitsPerEm
    pen=SVGPathPen(gs,lambda v:f'{v:.1f}'.removesuffix('.0')); at=x
    for ch in text:
        g=gs[cmap[ord(ch)]]; g.draw(TransformPen(pen,(k,0,0,-k,at,y))); at+=g.width*k
    return f'<path fill="{col}" d="{pen.getCommands()}"/>',at-x
def save(name,w,h,body,vx=0,vy=0):
    open(f'{name}.svg','w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{vx:.0f} {vy:.0f} {w:.0f} {h:.0f}"><title>jekyll-theme-resume logo</title>{body}</svg>\n')

fs=faces(34,4); x0,y0,x1,y1=bounds(fs); sw,sh=x1-x0,y1-y0
looks={'-color':lambda:colour(fs,FRONT,BACK),'-on-dark':lambda:colour(fs,'#60A5FA',FRONT),
       '-black':lambda:mono(fs,'#000'),'-white':lambda:mono(fs,'#fff')}
ink={'-color':INK,'-on-dark':'#fff','-black':'#000','-white':'#fff'}
for suf,mark in looks.items():
    m=mark(); side=max(sw,sh)+16
    save('symbol'+suf,side,side,m,x0-(side-sw)/2,y0-(side-sh)/2)
    # horizontal: wordmark sits on the ribbon's baseline
    k=200/sh; t,tw=word('jekyll-theme-resume',104,sw*k+64,28+200-14,ink[suf])
    save('horizontal'+suf,sw*k+64+tw+24,256,f'<g transform="translate({24-x0*k:.1f} {28-y0*k:.1f}) scale({k:.4f})">{m}</g><g transform="translate(24 0)">{t}</g>')
    _,tw=word('jekyll-theme-resume',56,0,0,ink[suf]); W=max(tw,sw)+48
    t,_=word('jekyll-theme-resume',56,(W-tw)/2,sh+24+86,ink[suf])
    save('stacked'+suf,W,sh+24+86+40,f'<g transform="translate({(W-sw)/2-x0:.1f} {24-y0:.1f})">{m}</g>{t}')

small=faces(36,12,'P=[(90,100),[(78,88),(42,82)'); x0,y0,x1,y1=bounds(small); side=max(x1-x0,y1-y0)+8
whole=union([p for _,p in small])
save('symbol-small',side,side,f'<path fill="{FRONT}" d="{d(whole)}"/>',x0-(side-(x1-x0))/2,y0-(side-(y1-y0))/2)
