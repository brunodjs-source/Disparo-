# texto em curva a partir da fonte, com kerning da propria fonte e ajustes manuais por par
from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.pens.boundsPen import BoundsPen
import os,uharfbuzz as hb
F='/tmp/claude-0/s/342089934394/scratchpad/research/fonts/'; _c={}
def fonte(arq,**ax):
    k=(arq,tuple(sorted(ax.items())))
    if k in _c: return _c[k]
    out='/tmp/claude-0/s/342089934394/scratchpad/build/inst_'+os.path.basename(arq).split('[')[0].split('.')[0]+''.join(f'_{a}{int(v)}' for a,v in sorted(ax.items()))+'.ttf'
    if not os.path.exists(out):
        f=TTFont(arq if arq.startswith('/') else F+arq); f=instantiateVariableFont(f,ax) if ax else f; f.save(out)
    f=TTFont(out); hf=hb.Font(hb.Face(open(out,'rb').read())); _c[k]=(f,f.getGlyphSet(),hf,out); return _c[k]
def curva(txt,ft,corpo,x=0,y=0,track=0.0,pares=None,feat=None):
    """devolve (d, largura, bbox) com linha de base em y. track em em. pares: {indice: ajuste em em}"""
    f,gs,hf,_=ft; up=f['head'].unitsPerEm; e=corpo/up; b=hb.Buffer(); b.add_str(txt); b.guess_segment_properties(); hb.shape(hf,b,feat or {'kern':True,'liga':False,'lnum':True})
    d=[];cx=x;order=f.getGlyphOrder(); bb=[1e9,1e9,-1e9,-1e9]
    for i,(g,p) in enumerate(zip(b.glyph_infos,b.glyph_positions)):
        n=order[g.codepoint]; pen=SVGPathPen(gs,ntos=lambda v:f'{v:.2f}'.rstrip('0').rstrip('.')); tp=TransformPen(pen,(e,0,0,-e,cx+p.x_offset*e,y-p.y_offset*e)); gs[n].draw(tp); d.append(pen.getCommands())
        bp=BoundsPen(gs); gs[n].draw(TransformPen(bp,(e,0,0,-e,cx,y))); 
        if bp.bounds: q=bp.bounds; bb=[min(bb[0],q[0]),min(bb[1],q[1],q[3]),max(bb[2],q[2]),max(bb[3],q[1],q[3])]
        cx+=p.x_advance*e+track*corpo+(pares or {}).get(i,0)*corpo
    return ''.join(d),cx-x-track*corpo,bb
def encaixa(txt,ft,W,x,topo=None,base=None,track=0.0,pares=None):
    """texto com a TINTA ocupando exatamente W a partir de x (corrige espaco lateral)"""
    _,_,b=curva(txt,ft,1000,0,0,track,pares); c=1000*W/(b[2]-b[0]); _,_,b=curva(txt,ft,c,0,0,track,pares); yb=base if base is not None else topo-b[1]
    d,_,bb=curva(txt,ft,c,x-b[0],yb,track,pares); return d,c,bb
