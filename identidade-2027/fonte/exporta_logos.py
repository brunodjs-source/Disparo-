"""Logotipos e simbolos em vetor puro (SVG sem recorte, sem fonte viva) e PNG transparente."""
import os,re,json,subprocess
import pathops
from fontTools.svgLib.path import parse_path
from fontTools.pens.svgPathPen import SVGPathPen
from tipo import *; from marcas import *; from logos import nomeA; from letraO import SGO
from b import nomeB; from sinais import sinal; from excl import excl
os.makedirs('logos',exist_ok=True)
def cam(d): p=pathops.Path(); parse_path(d,p.getPen(glyphSet=None)); return p
def dsvg(p): s=SVGPathPen(None,ntos=lambda v:f'{v:.2f}'.rstrip('0').rstrip('.')); p.draw(s); return s.getCommands()
def limpa(d): p=cam(d); p.simplify(fix_winding=True,keep_starting_points=False); return p
def ret(x,y,w,h): return cam(f'M{x} {y}H{x+w}V{y+h}H{x}Z')
op=lambda a,b,o: pathops.op(a,b,o)
I,U,D=pathops.PathOp.INTERSECTION,pathops.PathOp.UNION,pathops.PathOp.DIFFERENCE
L=[]
def salva(nome,formas,titulo,resp=0.0,fundo=None):
    """formas=[(cor,Path)]"""
    b=[1e9,1e9,-1e9,-1e9]
    for _,p in formas: q=p.bounds; b=[min(b[0],q[0]),min(b[1],q[1]),max(b[2],q[2]),max(b[3],q[3])]
    r=resp; x,y,w,h=b[0]-r,b[1]-r,b[2]-b[0]+2*r,b[3]-b[1]+2*r
    s=f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{x:.2f} {y:.2f} {w:.2f} {h:.2f}" role="img"><title>{titulo}</title>'+(f'<rect x="{x:.2f}" y="{y:.2f}" width="{w:.2f}" height="{h:.2f}" fill="{fundo}"/>' if fundo else '')+''.join(f'<path fill="{c}" d="{dsvg(p)}"/>' for c,p in formas)+'</svg>'
    open(f'logos/{nome}.svg','w').write(s); L.append((nome,w/h)); return b
T='O Estrategista'
# ---------- A
d,b,c=nomeA(2000,0,0); a=limpa(d)
for n,k in (('petroleo',PET),('osso',OSSO)): salva(f'A-logotipo-{n}',[(k,a)],T)
S=1000; _,_,q=curva('O',LC,1000,0,0); c=0.70*S/((q[3]-q[1])/1000); w=(q[2]-q[0])*c/1000; d,_,_=curva('O',LC,c,S/2-w/2-q[0]*c/1000,S/2+(q[3]-q[1])*c/2000-q[3]*c/1000); O=limpa(d)
esq=op(ret(0,0,S/2,S),O,D); dr=op(O,ret(S/2,0,S/2,S),I); uma=op(esq,dr,U)
salva('A-simbolo-petroleo',[(PET,uma)],T+' (simbolo)'); salva('A-simbolo-osso',[(OSSO,uma)],T+' (simbolo)'); salva('A-simbolo-casa',[(OSSO,ret(0,0,S,S)),(PET,uma)],T+' (simbolo)')
# ---------- B
d,b=nomeB(300,0,0); a=limpa(d)
for n,k in (('tinta',TINTA),('branco','#F4F4F0')): salva(f'B-logotipo-{n}',[(k,a)],T)
from b import RX
A=1000; t=limpa(excl(0,0,A,RX*A,'b')); salva('B-simbolo-tinta',[(TINTA,t)],T+' (simbolo)'); salva('B-simbolo-casa',[(AMA,ret(RX*A/2-750,-250,1500,1500)),(TINTA,t)],T+' (simbolo)')
for q_,n in (('!','lance-bom'),('?','erro'),('!!','lance-brilhante'),('??','erro-grave')): d,w=sinal(q_,0,0,1000); salva(f'B-sinal-{n}',[(TINTA,limpa(d))],n.replace('-',' '))
# ---------- C
d,_,_=curva(T,SGO,300,0,0); a=limpa(d)
for n,k in (('cobalto',COB),('branco',BRA)): salva(f'C-logotipo-{n}',[(k,a)],T)
def simb(A):
    t=A*0.31; g=A*0.135; q=A-t-g; return cam(f'M0 0H{A}V{A}H{A-t}V{t}H0Z'),cam(f'M0 {A-q}H{q}V{A}H0Z')
v,q_=simb(1000); salva('C-simbolo-cobalto',[(COB,v),(COB,q_)],T+' (simbolo)'); salva('C-simbolo-branco',[(BRA,v),(BRA,q_)],T+' (simbolo)'); salva('C-simbolo-casa',[(COB,ret(-500,-500,2000,2000)),(BRA,v),(BRA,q_)],T+' (simbolo)')
d,_,bb=curva(T,SGO,300,0,0); m=230; Wv=bb[2]+m+560; esp=560; y0=bb[1]-(esp-(bb[3]-bb[1]))/2+18; viga=cam(f'M{-m} {y0}H{Wv}V{y0+esp*2.05}H{Wv-esp}V{y0+esp}H{-m}Z'); salva('C-viga-cobalto',[(COB,op(viga,a,D))],T); salva('C-viga-branco',[(BRA,op(viga,a,D))],T)
json.dump(L,open('logos/lista.json','w'))
h='<body style="margin:0;background:#8a8f94;display:flex;flex-wrap:wrap;gap:30px;padding:30px;width:1940px">'+''.join(f'<div style="font:20px sans-serif"><img src="logos/{n}.svg" style="height:{150 if r>2 else 240}px;display:block">{n}</div>' for n,r in L)
open('t.html','w').write(h)
