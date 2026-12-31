# O redesenhado para o modelo C: mais largo que o zero, haste intacta (na fonte original O e 0 sao quase iguais)
from fontTools.ttLib import TTFont
import os,tipo,uharfbuzz as hb
from marcas import SG
out='/tmp/claude-0/s/342089934394/scratchpad/build/Viga-Condensada.ttf'
def faz(dx=92):
    f=TTFont(SG[3]); g=f['glyf']; hm=f['hmtx']
    for n in ['O','Q','Oacute','Ocircumflex','Otilde','Odieresis','Ograve']:
        if n not in g.keys(): continue
        q=g[n]
        if q.isComposite():
            continue
        c=q.coordinates; xs=[p[0] for p in c]; L,R=min(xs),max(xs); mid=(L+R)/2; e=(R-L)*0.30
        for i,(x,y) in enumerate(c): c[i]=(int(round(x+dx*min(1,max(0,(x-(L+e))/((R-e)-(L+e)))))),y)
        q.recalcBounds(g); a,l=hm[n]; hm[n]=(a+dx,q.xMin); print(n,'largura',a,'->',a+dx)
    # nome proprio: licenca OFL exige nome diferente
    for r in f['name'].names:
        if r.nameID in(1,3,4,6,16): r.string={1:'Viga Condensada',3:'Viga Condensada 1.0',4:'Viga Condensada',6:'VigaCondensada-Regular',16:'Viga Condensada'}[r.nameID]
    f.save(out)
if not os.path.exists(out): faz()
_f=TTFont(out); SGO=(_f,_f.getGlyphSet(),hb.Font(hb.Face(open(out,'rb').read())),out)
