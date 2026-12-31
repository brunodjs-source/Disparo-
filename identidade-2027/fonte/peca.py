"""Construtor de pecas em camadas. Cada camada vira PNG transparente (PSD) e a soma vira a peca final."""
import json,os,subprocess
from tipo import *
B='/tmp/claude-0/s/342089934394/scratchpad/build/'
def colisao(s,folga=5):
    """distancia real entre letras de linhas diferentes: avisa quando for menor que a folga"""
    import pathops,tipo
    from fontTools.svgLib.path import parse_path
    def cam(d): q=pathops.Path(); parse_path(d,q.getPen(glyphSet=None)); return q
    I=[]
    for l,c,b in s.tx:
        k=(l,)+tuple(round(v) for v in b); d=tipo.REG.get(k)
        if d is None:
            d=next((v for kk,v in tipo.REG.items() if kk[0]==l and max(abs(a-z) for a,z in zip(kk[1:],b))<=1.6),None)
        if d: I.append((l,b,d))
    for i in range(len(I)):
        for j in range(i+1,len(I)):
            a,b=I[i][1],I[j][1]
            if a[0]-folga<b[2] and b[0]-folga<a[2] and a[1]-folga<b[3] and b[1]-folga<a[3]:
                A,Bb=cam(I[i][2]),cam(I[j][2]); G=pathops.Path(A); G.stroke(2*folga,pathops.LineCap.BUTT_CAP,pathops.LineJoin.MITER_JOIN,4); G.convertConicsToQuads(0.25)
                x=pathops.op(A,Bb,pathops.PathOp.INTERSECTION,fix_winding=False); y=pathops.op(G,Bb,pathops.PathOp.INTERSECTION,fix_winding=False)
                if x.bounds[2]-x.bounds[0]>0.3: q=x.bounds; print('!! TOCA',s.nome,'|',I[i][0],'|',I[j][0],[round(v) for v in q])
                elif y.bounds[2]-y.bounds[0]>0.3: q=y.bounds; print('!! perto',s.nome,'|',I[i][0],'|',I[j][0],[round(v) for v in q])
class Peca:
    def __init__(s,nome,W,H,bg): s.nome,s.W,s.H,s.bg,s.c,s.tx=nome,W,H,bg,[],[]
    def svg(s,n,inner,clip=None): s.c.append((n,f'<svg width="{s.W}" height="{s.H}" viewBox="0 0 {s.W} {s.H}" style="{f"clip-path:{clip};" if clip else ""}">{inner}</svg>')); return s
    def cor(s,n,c,x=0,y=0,w=None,h=None): return s.svg(n,f'<rect x="{x}" y="{y}" width="{w or s.W}" height="{h or s.H}" fill="{c}"/>')
    def img(s,n,arq,x,y,w,clip=None,mult=False,op=None):
        st=f'left:{x}px;top:{y}px;width:{w}px;'+(f'opacity:{op};' if op else '')
        s.c.append((n,f'<div style="width:{s.W}px;height:{s.H}px;overflow:hidden;{f"clip-path:{clip};" if clip else ""}"><img src="{arq}" style="{st}"></div>')); return s
    def txt(s,n,linhas,ft,corpo,x,y,ent,cor,track=0.0,pares=None):
        o='';W0=0
        for i,l in enumerate(linhas):
            d,w,b=curva(l,ft,corpo,x,y+i*ent,track,pares); o+=f'<path fill="{cor}" d="{d}"/>'; s.tx.append((l,round(corpo),[round(v,1) for v in b])); W0=max(W0,b[2])
        s.svg(n,o); return W0
    def grava(s):
        h=f'<!doctype html><meta charset=utf8><style>*{{margin:0;padding:0}}body{{width:{s.W}px;height:{s.H}px;position:relative;overflow:hidden;background:transparent}}.k{{position:absolute;left:0;top:0;width:{s.W}px;height:{s.H}px;overflow:hidden}}.k>*{{position:absolute;left:0;top:0}}img{{position:absolute}}</style>'
        for i,(n,x) in enumerate(s.c): h+=f'<div class="k" id="k{i}" data-n="{n}">{x}</div>'
        open(B+s.nome+'.html','w').write(h); json.dump(dict(nome=s.nome,W=s.W,H=s.H,camadas=[n for n,_ in s.c],textos=s.tx),open(B+s.nome+'.json','w'),ensure_ascii=False)
        # auditoria: margem de 40 px para todo texto
        for l,c,b in s.tx:
            if b[0]<40 or b[1]<40 or b[2]>s.W-40 or b[3]>s.H-40: print('!! margem',s.nome,l,b)
            if c<28: print('!! corpo pequeno',s.nome,l,c)
        colisao(s)
        return s
def render(*nomes,psd=False,esc=1):
    r=subprocess.run(['node','rend.js',str(int(psd)),str(esc),*nomes],cwd=B,capture_output=True,text=True); print(r.stdout[-1500:],r.stderr[-1500:])
