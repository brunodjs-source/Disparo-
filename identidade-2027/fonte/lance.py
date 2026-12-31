"""Letra do modelo B: Besley (OFL) com ponto, dois pontos, reticencias e pingos quadrados, ! em forma de torre e ? com a mesma base.
Resultado: Lance-Black.ttf e Lance-Bold.ttf. Digitar ! ja sai a torre."""
from fontTools.ttLib import TTFont
from fontTools.pens.recordingPen import DecomposingRecordingPen,RecordingPen
from fontTools.pens.ttGlyphPen import TTGlyphPen
from fontTools.pens.cu2quPen import Cu2QuPen
from fontTools.pens.boundsPen import BoundsPen
from fontTools.pens.transformPen import TransformPen
from fontTools.svgLib.path import parse_path
from excl import excl,PROP as RX
B='/tmp/claude-0/s/342089934394/scratchpad/build/'
def contornos(gs,n):
    r=DecomposingRecordingPen(gs); gs[n].draw(r); C=[];c=[]
    for op,a in r.value:
        c.append((op,a))
        if op in('closePath','endPath'): C.append(c); c=[]
    return C
def cx(gs,c): p=RecordingPen(); p.value=c; b=BoundsPen(gs); p.replay(b); return b.bounds
def faz(orig,saida,estilo,peso,q):
    f=TTFont(B+orig); gs=f.getGlyphSet(); cm=f.getBestCmap(); g=f['glyf']; hm=f['hmtx']; up=f['head'].unitsPerEm; u=lambda v:v*up
    def quad(p,x,y,s): x,y,s=map(round,(x,y,s)); p.moveTo((x,y)); p.lineTo((x,y+s)); p.lineTo((x+s,y+s)); p.lineTo((x+s,y)); p.closePath()
    def poe(n,des,larg): t=TTGlyphPen(None); des(t); g[n]=t.glyph(); g[n].recalcBounds(g); hm[n]=(round(larg),g[n].xMin)
    cap=cx(gs,sum(contornos(gs,cm[ord('E')]),[]))[3]; xh=cx(gs,sum(contornos(gs,cm[ord('x')]),[]))[3]; s=u(q); l=u(0.048); r=u(0.052)
    poe(cm[ord('.')],lambda t:quad(t,l,0,s),l+s+r); poe(cm[ord(':')],lambda t:(quad(t,l,0,s),quad(t,l,xh-s,s)),l+s+r)
    if 0x2026 in cm: poe(cm[0x2026],lambda t:[quad(t,l+k*(s+u(0.085)),0,s) for k in range(3)],l+3*s+2*u(0.085)+r)
    for ch in 'ij':
        n=cm[ord(ch)]; C=sorted(contornos(gs,n),key=lambda c:cx(gs,c)[3]); b=cx(gs,C[-1]); lado=(b[2]-b[0])*0.94; mx,my=(b[0]+b[2])/2,(b[1]+b[3])/2
        def des(t,C=C,lado=lado,mx=mx,my=my):
            for c in C[:-1]: p=RecordingPen(); p.value=c; p.replay(t)
            quad(t,mx-lado/2,my-lado/2,lado)
        poe(n,des,hm[n][0])
    A=cap*1.05
    ls=u(0.085)
    def torre(t): parse_path(excl(0,0,A,RX*A,'b'),Cu2QuPen(TransformPen(t,(1,0,0,-1,ls,A)),0.6,reverse_direction=False))
    n=cm[ord('!')]; poe(n,torre,ls+RX*A+r)
    n=cm[ord('?')]; C=sorted(contornos(gs,n),key=lambda c:-(cx(gs,c)[3]-cx(gs,c)[1])); G=cx(gs,C[0]); dh=0.50*RX*A; ds=0.66*RX*A; e=(A-dh-0.185*RX*A)/(G[3]-G[1]); w=(G[2]-G[0])*e
    # base quadrada centrada na ponta do gancho
    pts=[p for op,a in C[0] for p in a if p and p[1]<G[1]+0.10*(G[3]-G[1])]; m=(min(p[0] for p in pts)+max(p[0] for p in pts))/2
    lq=u(0.062)
    def inter(t): p=RecordingPen(); p.value=C[0]; p.replay(TransformPen(t,(e,0,0,e,lq-G[0]*e,A-G[3]*e))); quad(t,lq+(m-G[0])*e-ds/2+0.012*A,0,ds); 
    poe(n,inter,lq+w+r)
    for t in ('fpgm','prep','cvt ','gasp','DSIG','STAT','fvar'): 
        if t in f: del f[t]
    for n in g.keys():
        if hasattr(g[n],'program'): 
            try: g[n].program.fromBytecode(b'')
            except Exception: pass
    f['OS/2'].usWeightClass=peso; T={1:'Lance '+estilo if estilo!='Bold' else 'Lance',2:'Bold' if estilo=='Bold' else 'Regular',3:'Lance '+estilo+' 1.0',4:'Lance '+estilo,6:'Lance-'+estilo,16:'Lance',17:estilo}
    nm=f['name']; nm.names=[r for r in nm.names if r.nameID in(0,5,13,14)]
    for i,v in T.items(): nm.setName(v,i,3,1,0x409); nm.setName(v,i,1,0,0)
    f.save(B+saida); print(saida,'cap',cap,'xh',xh)
if __name__=='__main__': faz('inst_Besley_wght900.ttf','Lance-Black.ttf','Black',900,0.155); faz('inst_Besley_wght700.ttf','Lance-Bold.ttf','Bold',700,0.128)
