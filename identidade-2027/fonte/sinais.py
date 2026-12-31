"""Sinais do modelo B: a exclamacao e uma torre; a interrogacao da Besley ganha a mesma base quadrada. Altura A = altura do sinal."""
from tipo import *; from excl import excl; from marcas import B9
from fontTools.pens.recordingPen import DecomposingRecordingPen
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.pens.boundsPen import BoundsPen
from fontTools.pens.recordingPen import RecordingPen
import re
RX=0.30            # largura da torre / altura
def _gancho():
    f,gs,_,_=B9; g=f.getBestCmap()[ord('?')]; r=DecomposingRecordingPen(gs); gs[g].draw(r); C=[];cur=[]
    for op,a in r.value:
        cur.append((op,a)); 
        if op in('closePath','endPath'): C.append(cur); cur=[]
    def bb(c): p=RecordingPen(); p.value=c; b=BoundsPen(gs); p.replay(b); return b.bounds
    C=sorted(C,key=lambda c:-(bb(c)[3]-bb(c)[1])); return C[0],bb(C[0]),bb(C[1])
GAN,GB,PB=_gancho()
def interrog(x,y,A,mini=False):
    """devolve (d, largura). topo em y, base em y+A"""
    dh=0.185*A; ds=0.64*RX*A; hG=0.735*A   # gancho ocupa a altura do fuste da torre
    e=hG/(GB[3]-GB[1]); w=(GB[2]-GB[0])*e; p=RecordingPen(); p.value=GAN; sp=SVGPathPen(None,ntos=lambda v:f'{v:.2f}'); p.replay(TransformPen(sp,(e,0,0,-e,x-GB[0]*e,y+GB[3]*e)))
    # ponto quadrado sob a ponta do gancho
    cx=x+((PB[0]+PB[2])/2-GB[0])*e; d=sp.getCommands()+f'M{cx-ds/2:.2f} {y+A-dh:.2f}h{ds:.2f}v{dh:.2f}h{-ds:.2f}Z'; return d,w
def sinal(s,x,y,A,mini=False,esp=0.115):
    """'!', '??', '!?' ... devolve (d, largura total)"""
    d='';cx=x
    for i,c in enumerate(s):
        if c=='!': d+=excl(cx,y,A,RX*A,'b',mini); w=RX*A
        else: q,w=interrog(cx,y,A,mini); d+=q
        cx+=w+(esp*A if i<len(s)-1 else 0)
    return d,cx-x
if __name__=='__main__':
    o='';x=40
    for s in ('!','?','!!','??','!?','?!'): d,w=sinal(s,x,60,420); o+=f'<path d="{d}"/>'; x+=w+70
    x=40
    for s in ('!','?','!!','??','!?','?!'): d,w=sinal(s,x,560,72,True); o+=f'<path d="{d}"/>'; x+=w+60
    d,w,b=curva('O-O',B9,560,760,1050,-0.03); o+=f'<path d="{d}"/>'
    open('t_sin.svg','w').write(f'<svg xmlns="http://www.w3.org/2000/svg" width="2000" height="1100"><rect width="2000" height="1100" fill="#F2C21A"/><g fill="#15181B">{o}</g></svg>'); open('t.html','w').write('<body style="margin:0"><img src="t_sin.svg">'); print(x)
