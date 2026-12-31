"""Construtor de pecas em camadas. Cada camada vira PNG transparente (PSD) e a soma vira a peca final."""
import json,os,subprocess
from tipo import *
B='/tmp/claude-0/s/342089934394/scratchpad/build/'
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
        return s
def render(*nomes,psd=False,esc=1):
    r=subprocess.run(['node','rend.js',str(int(psd)),str(esc),*nomes],cwd=B,capture_output=True,text=True); print(r.stdout[-1500:],r.stderr[-1500:])
