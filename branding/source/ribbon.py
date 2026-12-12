# Source of cv-ribbon.svg: a script "cv" centreline swept by a flat nib. Each face is exact Bezier curves,
# split where the ribbon turns over (tangent parallel to the nib).
import math
P=[(108,114),[(96,90),(42,82),(28,138)],[(18,186),(50,206),(88,192)],[(142,172),(150,110),(180,112)],
   [(200,116),(186,188),(208,190)],[(232,192),(244,96),(284,54)]]
W,DEG=34,72
n=(W*math.cos(math.radians(DEG)),W*math.sin(math.radians(DEG)))
lerp=lambda a,b,t:(a[0]+(b[0]-a[0])*t,a[1]+(b[1]-a[1])*t)
def split(c,t):
    a,b,d,e=c; ab,bd,de=lerp(a,b,t),lerp(b,d,t),lerp(d,e,t); x,y=lerp(ab,bd,t),lerp(bd,de,t); m=lerp(x,y,t)
    return (a,ab,x,m),(m,y,de,e)
def at(c,t): return split(c,t)[0][3]
def side(c,t):
    a,b=at(c,max(t-1e-4,0)),at(c,min(t+1e-4,1))
    return (b[0]-a[0])*n[1]-(b[1]-a[1])*n[0]>0
runs=[]; s=P[0]
for seg in P[1:]:
    c=(s,*seg); s=seg[2]; cuts=[]
    for i in range(200):
        lo,hi=i/200,(i+1)/200
        if side(c,lo)!=side(c,hi):
            for _ in range(30):
                mid=(lo+hi)/2
                lo,hi=(mid,hi) if side(c,mid)==side(c,lo) else (lo,mid)
            cuts.append(lo)
    done=0
    for t in cuts+[1]:
        piece=split(split(c,t)[0],done/t)[1] if done else split(c,t)[0]
        face=side(piece,.5); done=t
        if runs and runs[-1][0]==face: runs[-1][1].append(piece)
        else: runs.append((face,[piece]))
f=lambda p,k:f'{p[0]+k*n[0]/2:.1f} {p[1]+k*n[1]/2:.1f}'
out=[]
for face,cs in runs:
    d='M'+f(cs[0][0],-1)+''.join('C'+' '.join(f(p,-1) for p in c[1:]) for c in cs)
    d+='L'+f(cs[-1][3],1)+''.join('C'+' '.join(f(p,1) for p in c[2::-1]) for c in reversed(cs))+'Z'
    col='#2563EB' if face else '#163A8A'
    out.append(f'<path fill="{col}" stroke="{col}" stroke-width="4" stroke-linejoin="round" d="{d}"/>')
xy=[(at((a,b,c,d),i/50)[0]+k*n[0]/2,at((a,b,c,d),i/50)[1]+k*n[1]/2) for _,cs in runs for a,b,c,d in cs for i in range(51) for k in (-1,1)]
xs,ys=zip(*xy); side_=max(max(xs)-min(xs),max(ys)-min(ys))+12
box=f'{(min(xs)+max(xs)-side_)/2:.1f} {(min(ys)+max(ys)-side_)/2:.1f} {side_:.1f} {side_:.1f}'
open('cv-ribbon.svg','w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{box}"><title>cv ribbon</title>'+''.join(out)+'</svg>\n')
