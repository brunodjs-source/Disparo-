# texto em curva a partir da fonte, com kerning da propria fonte e ajustes manuais por par
from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.pens.boundsPen import BoundsPen
import os,uharfbuzz as hb
REG={}
F='/tmp/claude-0/s/342089934394/scratchpad/research/fonts/'; _c={}
def fonte(arq,**ax):
    k=(arq,tuple(sorted(ax.items())))
    if k in _c: return _c[k]
    out='/tmp/claude-0/s/342089934394/scratchpad/build/inst_'+os.path.basename(arq).split('[')[0].split('.')[0]+''.join(f'_{a}{int(v)}' for a,v in sorted(ax.items()))+'.ttf'
    if not os.path.exists(out):
        f=TTFont(arq if arq.startswith('/') else F+arq); f=instantiateVariableFont(f,ax) if ax else f; f.save(out)
    f=TTFont(out); hf=hb.Font(hb.Face(open(out,'rb').read())); _c[k]=(f,f.getGlyphSet(),hf,out); return _c[k]
# ---- distancia minima entre letras, medida no desenho (apertado sem encostar)
FOLGA={'inst_Lance-Black':0.021,'inst_Lance-Bold':0.018,'inst_LibreCaslonCondensed_wght700':0.014,'inst_STIXTwoText_wght600':0.012}; MEDE=[]; _pf={}
from fontTools.pens.recordingPen import DecomposingRecordingPen
def perfil(ft,n):
    """por faixa de altura, o ponto mais a esquerda e o mais a direita do glifo"""
    k=(ft[3],n)
    if k in _pf: return _pf[k]
    f,gs,_,_=ft; up=f['head'].unitsPerEm; R=up/100; rp=DecomposingRecordingPen(gs); gs[n].draw(rp); o={}; p0=ini=(0,0)
    def pt(x,y): r=int(y//R); a=o.get(r); o[r]=(x,x) if a is None else (min(a[0],x),max(a[1],x))
    def lin(a,b): k_=max(1,int(max(abs(a[0]-b[0]),abs(a[1]-b[1]))/(R/2))); [pt(a[0]+(b[0]-a[0])*i/k_,a[1]+(b[1]-a[1])*i/k_) for i in range(k_+1)]
    for op,a in rp.value:
        if op=='moveTo': p0=ini=a[0]
        elif op=='lineTo': lin(p0,a[0]); p0=a[0]
        elif op=='closePath': lin(p0,ini); p0=ini
        elif op=='curveTo':
            q=[p0,*a]; L=[tuple(sum(c*v[j] for c,v in zip(((1-t)**3,3*t*(1-t)**2,3*t*t*(1-t),t**3),q)) for j in (0,1)) for t in [i/24 for i in range(25)]]; [lin(L[i],L[i+1]) for i in range(24)]; p0=a[-1]
        elif op=='qCurveTo':
            P=list(a); 
            if P[-1] is None: P=P[:-1]+[((P[0][0]+P[-2][0])/2,(P[0][1]+P[-2][1])/2)]; p0=P[-1]
            for i in range(len(P)-1):
                c=P[i]; e=P[i+1] if i==len(P)-2 else ((P[i][0]+P[i+1][0])/2,(P[i][1]+P[i+1][1])/2); L=[tuple((1-t)**2*p0[j]+2*t*(1-t)*c[j]+t*t*e[j] for j in (0,1)) for t in [k_/16 for k_ in range(17)]]; [lin(L[k_],L[k_+1]) for k_ in range(16)]; p0=e
    _pf[k]=o; return o
def vao(ft,a,b,passo):
    """menor distancia horizontal entre dois glifos vizinhos, em unidades da fonte"""
    A,B=perfil(ft,a),perfil(ft,b); m=1e9
    for r,(x0,_) in B.items():
        d=[A[k][1] for k in (r-1,r,r+1) if k in A]
        if d: m=min(m,passo+x0-max(d))
    return m
def curva(txt,ft,corpo,x=0,y=0,track=0.0,pares=None,feat=None,folga=None):
    """devolve (d, largura, bbox) com linha de base em y. track em em. pares: {indice: ajuste em em}"""
    f,gs,hf,_=ft; up=f['head'].unitsPerEm; e=corpo/up; b=hb.Buffer(); b.add_str(txt); b.guess_segment_properties(); hb.shape(hf,b,feat or {'kern':True,'liga':False,'lnum':True})
    d=[];cx=x;order=f.getGlyphOrder(); bb=[1e9,1e9,-1e9,-1e9]
    for i,(g,p) in enumerate(zip(b.glyph_infos,b.glyph_positions)):
        n=order[g.codepoint]; pen=SVGPathPen(gs,ntos=lambda v:f'{v:.2f}'.rstrip('0').rstrip('.')); tp=TransformPen(pen,(e,0,0,-e,cx+p.x_offset*e,y-p.y_offset*e)); gs[n].draw(tp); d.append(pen.getCommands())
        bp=BoundsPen(gs); gs[n].draw(TransformPen(bp,(e,0,0,-e,cx,y))); 
        if bp.bounds: q=bp.bounds; bb=[min(bb[0],q[0]),min(bb[1],q[1],q[3]),max(bb[2],q[2]),max(bb[3],q[1],q[3])]
        ps=p.x_advance+(track+(pares or {}).get(i,0))*up
        if i+1<len(b.glyph_infos) and not txt[i:i+2].count(' ') and len(b.glyph_infos)==len(txt):
            v=vao(ft,n,order[b.glyph_infos[i+1].codepoint],ps); fo=(FOLGA.get(os.path.basename(ft[3])[:-4],0) if folga is None else folga)*up; ps+=max(0,fo-v); MEDE.append((round(v/up,3),txt[i:i+2],os.path.basename(ft[3])[:-4]))
        if txt[i:i+2]=='A ' and 'LibreCaslon' in ft[3]: ps+=0.052*up   # o A largo engole o espaco nesta letra
        if txt[i:i+2]==' j' and 'Lance' in ft[3]: ps+=0.055*up   # a cauda do j avanca sobre o espaco
        cx+=ps*e
    REG[(txt,)+tuple(round(v) for v in bb)]=''.join(d)
    return ''.join(d),cx-x-track*corpo,bb
def encaixa(txt,ft,W,x,topo=None,base=None,track=0.0,pares=None):
    """texto com a TINTA ocupando exatamente W a partir de x (corrige espaco lateral)"""
    _,_,b=curva(txt,ft,1000,0,0,track,pares); c=1000*W/(b[2]-b[0]); _,_,b=curva(txt,ft,c,0,0,track,pares); yb=base if base is not None else topo-b[1]
    d,_,bb=curva(txt,ft,c,x-b[0],yb,track,pares); return d,c,bb

def corridas(ft,n,passo=0.02):
    """trechos de tinta de um glifo por linha horizontal (y em em), em unidades da fonte"""
    k=('c',ft[3],n)
    if k in _pf: return _pf[k]
    f,gs,_,_=ft; up=f['head'].unitsPerEm; rp=DecomposingRecordingPen(gs); gs[n].draw(rp); S=[]; p0=ini=(0,0)
    for op,a in rp.value:
        if op=='moveTo': p0=ini=a[0]
        elif op=='lineTo': S.append((p0,a[0])); p0=a[0]
        elif op=='closePath': S.append((p0,ini)); p0=ini
        elif op=='curveTo':
            q=[p0,*a]; L=[tuple(sum(c*v[j] for c,v in zip(((1-t)**3,3*t*(1-t)**2,3*t*t*(1-t),t**3),q)) for j in (0,1)) for t in [i/12 for i in range(13)]]; S+=list(zip(L,L[1:])); p0=a[-1]
        elif op=='qCurveTo':
            P=list(a)
            if P[-1] is None: P=P[:-1]+[((P[0][0]+P[-2][0])/2,(P[0][1]+P[-2][1])/2)]; p0=P[-1]
            for i in range(len(P)-1):
                c=P[i]; e=P[i+1] if i==len(P)-2 else ((P[i][0]+P[i+1][0])/2,(P[i][1]+P[i+1][1])/2); L=[tuple((1-t)**2*p0[j]+2*t*(1-t)*c[j]+t*t*e[j] for j in (0,1)) for t in [k_/8 for k_ in range(9)]]; S+=list(zip(L,L[1:])); p0=e
    o=[]
    for r in range(int(-0.3/passo),int(1.0/passo)):
        y=(r+0.37)*passo*up; xs=sorted(((a[0]+(y-a[1])*(b[0]-a[0])/(b[1]-a[1]),1 if b[1]>a[1] else -1) for a,b in S if (a[1]<=y)!=(b[1]<=y))); v=0; 
        for x,d in xs:
            if v==0: x0=x
            v+=d
            if v==0: o.append((r,x0,x))
    _pf[k]=o; return o
def lascas(txt,ft,corpo,x,X,track=0.0,minimo=6.0,pares=None):
    """quantas linhas de letra ficam com fio de menos de `minimo` px de um dos lados da vertical X"""
    f,gs,hf,_=ft; up=f['head'].unitsPerEm; e=corpo/up; b=hb.Buffer(); b.add_str(txt); b.guess_segment_properties(); hb.shape(hf,b,{'kern':True,'liga':False,'lnum':True}); cx=x; order=f.getGlyphOrder(); n_=0
    for i,(g,p) in enumerate(zip(b.glyph_infos,b.glyph_positions)):
        n=order[g.codepoint]
        for r,a,c in corridas(ft,n):
            a_,c_=cx+a*e,cx+c*e
            n_+=sum(1 for q in (a_,c_) if 0.8<abs(q-X)<minimo)
        ps=p.x_advance+(track+(pares or {}).get(i,0))*up
        if i+1<len(b.glyph_infos) and not txt[i:i+2].count(' ') and len(b.glyph_infos)==len(txt): v=vao(ft,n,order[b.glyph_infos[i+1].codepoint],ps); fo=FOLGA.get(os.path.basename(ft[3])[:-4],0)*up; ps+=max(0,fo-v)
        if txt[i:i+2]=='A ' and 'LibreCaslon' in ft[3]: ps+=0.052*up
        cx+=ps*e
    return n_
def melhor_track(txt,ft,corpo,x,X,track=0.0,ampl=0.010):
    """menor ajuste de espacamento que tira as lascas da divisao"""
    T=sorted((i*0.0005 for i in range(-int(ampl/0.0005),int(ampl/0.0005)+1)),key=abs); R=[(lascas(txt,ft,corpo,x,X,track+t),abs(t),t) for t in T]; m=min(r[0] for r in R); return track+min(r for r in R if r[0]<=m)[2],R[0][0],m
