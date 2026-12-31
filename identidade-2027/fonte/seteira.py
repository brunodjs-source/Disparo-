"""Seteira: fonte propria do Estrategista (Modelo Muralha).
Regra unica: a letra e um bloco de pedra; todo vazio interno e uma fresta de largura constante, como a seteira de uma torre.
Fiadas em 1/3 e 2/3 da altura: as frestas horizontais de letras vizinhas se alinham, como juntas de muralha."""
from shapely.geometry import box, Polygon, MultiPolygon
from shapely.ops import unary_union
from shapely.affinity import translate, scale as sscale
def B(x0,y0,x1,y1): return box(min(x0,x1),min(y0,y1),max(x0,x1),max(y0,y1))
# larguras relativas (multiplicam a largura base)
W=dict(I=0.42,J=0.86,L=0.88,F=0.92,E=0.96,M=1.36,W=1.36,N=1.08,T=1.0,Y=1.04,V=1.04,X=1.04,K=1.04,Q=1.0,**{'1':0.62})
def glyph(ch,w,h,s,t=None):
    """bloco w x h, y para baixo, fresta s, haste t"""
    t=w*0.34 if t is None else t; R=B(0,0,w,h); a=h/3; b=2*h/3; c=w/2; H=s/2
    hs=lambda y,x0,x1: B(x0,y-H,x1,y+H)
    vs=lambda x,y0,y1: B(x-H,y0,x+H,y1)
    cut=lambda *g: R.difference(unary_union(g))
    st=max(t*1.12,w*0.42); n=(w-st)/2; z=s*1.05     # z = degrau de canto
    k=min(w*0.30,h*0.17)   # talude: corte a 45 graus, so onde a letra precisa se distinguir (D, V, Q)
    cor=lambda *q: unary_union([{'tl':Polygon([(0,0),(k,0),(0,k)]),'tr':Polygon([(w-k,0),(w,0),(w,k)]),'bl':Polygon([(0,h),(k,h),(0,h-k)]),'br':Polygon([(w-k,h),(w,h),(w,h-k)])}[i] for i in q])
    if ch=='A': return cut(hs(a,t*0.92,w-t*0.92),vs(c,b-H,h))
    if ch=='B': return cut(hs(a*0.88,t,w-t*0.8),hs(b*1.03,t,w-t*0.8),B(w-z*1.3,h/2-H,w,h/2+H))
    if ch=='C': return cut(hs(h/2,t,w))
    if ch=='D': return cut(vs(c,h*0.2,h*0.8),cor('tr','br'))
    if ch=='E': return cut(hs(a,t,w),hs(b,t,w))
    if ch=='F': return cut(hs(a,t,w),B(t*1.12,b-H,w,h))
    if ch=='G': return cut(hs(a,t,w),B(t,a-H,t+s,b+H),hs(b,t,w-t))
    if ch=='H': return cut(vs(c,0,h*0.36),vs(c,h*0.64,h))
    if ch=='I': return R
    if ch=='J': return cut(B(0,0,w-st*1.0,h*0.56))
    if ch=='K': return cut(vs(c,0,h*0.38),vs(c,h*0.62,h),B(w*0.78,h/2-H,w,h/2+H))
    if ch=='L': return cut(B(t*1.12,0,w,b-H))
    if ch=='M': return cut(vs(w*0.335,h*0.30,h),vs(w*0.665,h*0.30,h),vs(c,0,h*0.15))
    if ch=='N': return cut(vs(w*0.36,h*0.30,h),vs(w*0.64,0,h*0.70))
    if ch=='O': return cut(vs(c,h*0.2,h*0.8))
    if ch=='P': return cut(hs(a,t,w-t),B(t*1.12,b-H,w,h))
    if ch=='Q': return cut(vs(c,h*0.2,h*0.70),vs(c+w*0.0,h*0.84,h))
    if ch=='R': return cut(hs(a*0.94,t*0.92,w-t*0.92),vs(c,b-H,h),B(w-z*1.25,h/2-H,w,h/2+H))
    if ch in 'S5': return cut(hs(a,t,w),hs(b,0,w-t))
    if ch=='T': return cut(B(0,a-H,n,h),B(w-n,a-H,w,h))
    if ch=='U': return cut(vs(c,0,h*0.68))
    if ch=='V': return cut(vs(c,0,h*0.60),Polygon([(0,h*0.66),(w*0.30,h),(0,h)]),Polygon([(w,h*0.66),(w*0.70,h),(w,h)]))
    if ch=='W': return cut(vs(w*0.335,0,h*0.70),vs(w*0.665,0,h*0.70),vs(c,h*0.85,h))
    if ch=='X': return cut(vs(c,0,h*0.34),vs(c,h*0.66,h),B(0,h/2-H,w*0.2,h/2+H),B(w*0.8,h/2-H,w,h/2+H))
    if ch=='Y': return cut(vs(c,0,h*0.42),B(0,b-H,n,h),B(w-n,b-H,w,h))
    if ch in 'Z2': return cut(hs(a,0,w-t),hs(b,t,w))
    if ch=='0': return cut(vs(c,h*0.2,h*0.8))
    if ch=='1': return cut(B(0,a-H,w*0.40,h))
    if ch=='3': return cut(hs(a,0,w-t),hs(b,0,w-t))
    if ch=='4': return cut(vs(c,0,h*0.44),B(0,b-H,w-st,h))
    if ch=='6': return cut(hs(a,t,w),hs(b,t,w-t))
    if ch=='7': return cut(B(0,a-H,w-t*1.18,h))
    if ch=='8': return cut(hs(a,t,w-t),hs(b,t,w-t),B(0,h/2-H,z*0.9,h/2+H),B(w-z*0.9,h/2-H,w,h/2+H))
    if ch=='9': return cut(hs(a,t,w-t),hs(b,0,w-t))
    raise KeyError(ch)
def path(g,ox=0,oy=0,r=2):
    ps=list(g.geoms) if g.geom_type in('MultiPolygon','GeometryCollection') else [g]; d=''
    for p in ps:
        if p.is_empty or p.geom_type!='Polygon': continue
        for ring in [p.exterior,*p.interiors]:
            c=list(ring.coords)[:-1]; d+='M'+'L'.join(f'{round(x+ox,r):g} {round(y+oy,r):g}' for x,y in c)+'Z'
    return d
def boxes(txt,x,W_,gap):
    u=sum(W.get(c,1) for c in txt); w=(W_-gap*(len(txt)-1))/u; o=[]; cx=x
    for c in txt: cw=w*W.get(c,1); o.append((c,cx,cw)); cx+=cw+gap
    return o
def line(txt,x,y,W_,h,s,gap=None,t=None):
    gap=s if gap is None else gap
    return ''.join(path(glyph(c,cw,h,s,t if t is None else min(t,cw*0.5)),cx,y) for c,cx,cw in boxes(txt,x,W_,gap))
