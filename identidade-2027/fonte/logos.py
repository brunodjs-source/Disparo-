"""Logotipos em curva. Cada funcao devolve (d, bbox) para uma cor so, pronto para SVG, PSD e recorte."""
import numpy as np, uharfbuzz as hb
from tipo import *; from marcas import *
f2=lambda v:f'{v:.2f}'.rstrip('0').rstrip('.')
def origens(txt,ft,corpo,x,y,track=0.0,pares=None):
    f,gs,hf,_=ft; e=corpo/f['head'].unitsPerEm; b=hb.Buffer(); b.add_str(txt); b.guess_segment_properties(); hb.shape(hf,b,{'kern':True,'liga':False,'lnum':True}); o=[]; cx=x
    for i,p in enumerate(b.glyph_positions): o.append(cx); cx+=p.x_advance*e+track*corpo+(pares or {}).get(i,0)*corpo
    return o,e
def aLaco(q,xi,Y=-700,t=88,yc=60,xc=905):
    """o ultimo a, redesenhado: pe sai reto, da meia volta e vira a linha da assinatura. q(u,v) leva unidades da fonte ao papel; xi = inicio da linha"""
    s=lambda u,v:' '.join(map(f2,q(u,v))); R=(yc-Y)/2; cy=(yc+Y)/2; ro,ri=R+t/2,R-t/2; k=0.5523; X=lambda p:'C'+' '.join(s(*v) for v in p)
    Q=[[(269,-21)],[(172,-21),(60,105),(60,214)],[(60,362),(285,540),(524,582)],'L',(524,727),[(524,861),(485,953),(427,953)],[(368,953),(299,882),(299,820)],[(299,798),(306,753),(306,732)],[(306,675),(243,600),(196,600)],[(150,600),(92,675),(92,735)],[(92,797),(158,921),(217,970)],[(342,1069),(517,1069)],[(602,1069),(707,1018),(734,970)],[(752,933),(770,815),(770,705)]]
    d='M'+s(269,-21); 
    def quad(ps):   # sequencia TrueType: pontos de controle com medios implicitos
        o='';c=ps[:-1];e=ps[-1]
        for i,p in enumerate(c): f=e if i==len(c)-1 else ((p[0]+c[i+1][0])/2,(p[1]+c[i+1][1])/2); o+='Q'+s(*p)+' '+s(*f)
        return o
    for it in Q[1:]:
        if it=='L': continue
        d+=('L'+s(*it)) if isinstance(it,tuple) else quad(it)
    top=yc+t/2; bot=yc-t/2
    d+='L'+s(770,262)+X([(770,168),(822,top),(xc,top)])+X([(xc+k*ro,top),(xc+ro,cy+k*ro),(xc+ro,cy)])+X([(xc+ro,cy-k*ro),(xc+k*ro,cy-ro),(xc,cy-ro)])
    d+='L'+f2(xi)+' '+f2(q(0,cy-ro)[1])+'L'+f2(xi)+' '+f2(q(0,cy-ri)[1])+'L'+s(xc,cy-ri)+X([(xc+k*ri,cy-ri),(xc+ri,cy-k*ri),(xc+ri,cy)])+X([(xc+ri,cy+k*ri),(xc+k*ri,bot),(xc,bot)])
    d+=X([(836,bot),(792,-21),(705,-21)])+quad([(628,-21),(547,57),(535,136)])+'L'+s(529,136)+quad([(470,56),(342,-21),(269,-21)])+'Z'
    d+='M'+s(414,167)+quad([(447,167),(503,195),(524,223)])+'L'+s(524,489)+quad([(447,470),(360,422),(325,351),(325,295)])+quad([(325,167),(414,167)])+'Z'
    return d,xc+ro,cy-ro
def nomeA(W,x,base,txt='O Estrategist',Y=-700,t=88):
    """assinatura do modelo A. W = largura total da tinta (nome + volta). devolve d, bbox, corpo"""
    tr=-0.004
    def monta(c,x0,yb):
        d,_,bb=curva(txt,LC,c,x0,yb,tr,PAR_LC); o,e=origens(txt+'a',LC,c,x0,yb,tr,PAR_LC); ox=o[-1]; q=lambda u,v:(ox+u*e,yb-v*e); da,rx,ry=aLaco(q,bb[0],Y,t); return d+da,[bb[0],bb[1],ox+rx*e,yb-ry*e]
    _,b=monta(1000,0,0); c=1000*W/(b[2]-b[0]); _,b=monta(c,0,0); d,b=monta(c,x-b[0],base); return d,b,c
if __name__=='__main__':
    d,b,c=nomeA(1500,100,520); d2,b2,c2=nomeA(336,100,820); d3,b3,_=nomeA(180,600,810)
    open('t_logoA.svg','w').write(f'<svg xmlns="http://www.w3.org/2000/svg" width="1700" height="960"><rect width="1700" height="960" fill="{OSSO}"/><path d="{d}" fill="{PET}"/><path d="{d2}" fill="{PET}"/><path d="{d3}" fill="{PET}"/></svg>'); print(b,c,c2)
