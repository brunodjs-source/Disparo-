# O redesenhado para o modelo C: mais largo que o zero, haste intacta (na fonte original O e 0 sao quase iguais)
from fontTools.ttLib import TTFont
import os,tipo,uharfbuzz as hb
from marcas import SG
out='/tmp/claude-0/s/342089934394/scratchpad/build/Viga-Condensada.ttf'
def faz(dx=92,peso=0.12):
    f=TTFont(SG[3]); g=f['glyf']; hm=f['hmtx']
    for n in ['O','Q','Oacute','Ocircumflex','Otilde','Odieresis','Ograve']:
        if n not in g.keys(): continue
        q=g[n]
        if q.isComposite():
            continue
        c=q.coordinates; xs=[p[0] for p in c]; L,R=min(xs),max(xs); mid=(L+R)/2; e=(R-L)*0.30
        for i,(x,y) in enumerate(c): c[i]=(int(round(x+dx*min(1,max(0,(x-(L+e))/((R-e)-(L+e)))))),y)
        # o O e mais largo que as outras letras: laterais 12% mais grossas, so para dentro, senao ele parece mais leve que o nome
        ends=q.endPtsOfContours; ini=[0]+[v+1 for v in ends[:-1]]; B=[(min(c[i][0] for i in range(u,v+1)),max(c[i][0] for i in range(u,v+1)),u,v) for u,v in zip(ini,ends)]; ext=max(B,key=lambda v:v[1]-v[0])
        for x0,x1,u,v in B:
            if (u,v)==ext[2:] or not (x0>ext[0] and x1<ext[1]) or x1-x0<0.2*(ext[1]-ext[0]): continue
            h=(x0-ext[0]+ext[1]-x1)/2; k=1-2*peso*h/(x1-x0); m_=(x0+x1)/2; print(n,'haste',round(h),'->',round(h*(1+peso)))
            for i in range(u,v+1): c[i]=(int(round(m_+(c[i][0]-m_)*k)),c[i][1])
        q.recalcBounds(g); a,l=hm[n]; hm[n]=(a+dx,q.xMin); print(n,'largura',a,'->',a+dx)
    # nome proprio: licenca OFL exige nome diferente
    for r in f['name'].names:
        if r.nameID in(1,3,4,6,16): r.string={1:'Viga Condensada',3:'Viga Condensada 1.0',4:'Viga Condensada',6:'VigaCondensada-Regular',16:'Viga Condensada'}[r.nameID]
    f.save(out)
if not os.path.exists(out): faz()
_f=TTFont(out); SGO=(_f,_f.getGlyphSet(),hb.Font(hb.Face(open(out,'rb').read())),out)
