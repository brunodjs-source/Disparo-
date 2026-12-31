import sys
from peca import *; from marcas import *; from sinais import *; from excl import excl
from PIL import Image
PAP='#F4F4F0'
def ponto(txt): return txt.endswith('.')
def iq():
    """i da Besley 700 com ponto quadrado: contornos separados"""
    f,gs,_,_=B7; r=DecomposingRecordingPen(gs); gs[f.getBestCmap()[ord('i')]].draw(r); C=[];c=[]
    for op,a in r.value:
        c.append((op,a))
        if op in('closePath','endPath'): C.append(c); c=[]
    def bb(c): p=RecordingPen(); p.value=c; b=BoundsPen(gs); p.replay(b); return b.bounds
    C=sorted(C,key=lambda c:bb(c)[1]); return C[0],bb(C[0]),bb(C[1])
def nomeB(corpo,x,base,torre=True):
    """B: exclamacao-torre + nome. O pingo do i vira a base quadrada da torre. devolve d, bbox"""
    from logos import origens
    A=corpo*1.04; L=RX*A; x0=x+(L+0.27*corpo if torre else 0); T='O Estrategista'; tr=-0.012; pa={0:-0.03}; k=T.index('i',5); f,gs,hf,_=B7; up=f['head'].unitsPerEm; e=corpo/up
    d1,_,b1=curva(T[:k],B7,corpo,x0,base,tr,pa); o,_=origens(T,B7,corpo,x0,base,tr,pa); d2,_,b2=curva(T[k+1:],B7,corpo,o[k+1],base,tr)
    c,bc,bp=iq(); p=RecordingPen(); p.value=c; sp=SVGPathPen(None,ntos=lambda v:f'{v:.2f}'); p.replay(TransformPen(sp,(e,0,0,-e,o[k],base))); q=(bp[2]-bp[0])*0.90; cx=o[k]+(bp[0]+bp[2])/2*e; cy=base-(bp[1]+bp[3])/2*e; q*=e
    d=d1+sp.getCommands()+f'M{cx-q/2:.2f} {cy-q/2:.2f}h{q:.2f}v{q:.2f}h{-q:.2f}Z'+d2
    if torre: d+=excl(x,base-A+0.02*corpo,A,L,'b',mini=corpo<70)
    return d,[x,min(b1[1],base-A),b2[2],b1[3]]
class PB(Peca):
    def __init__(s,nome,W,H,papel=AMA): super().__init__(nome,W,H,papel); s.cor('papel',papel)
    def tit(s,n,L,corpo,x,y,ent,cor=TINTA,track=-0.018,ft=B9):
        """titulo com ponto final quadrado (a base da torre)"""
        o=[]
        for i,l in enumerate(L):
            t=l[:-1] if l.endswith('.') else l; xx=x+(0.020*corpo if l[0]=='j' else 0); d,w,b=curva(t,ft,corpo,xx,y+i*ent,track); o.append(d)
            if l.endswith('.'): q=0.155*corpo; o.append(f'M{b[2]+0.055*corpo:.1f} {y+i*ent-q:.1f}h{q:.1f}v{q:.1f}h{-q:.1f}Z'); b=[b[0],b[1],b[2]+0.055*corpo+q,b[3]]
            s.tx.append((l,round(corpo),[round(v,1) for v in b]))
        s.svg(n,P(cor,''.join(o))); return s
    def sin(s,n,q,x,y,A,cor=TINTA,mini=False,dir=False):
        d,w=sinal(q,0,0,A,mini); x=x-w if dir else x; s.svg(n,f'<path fill="{cor}" transform="translate({x:.1f} {y:.1f})" d="{d}"/>'); return x,w
    def sig(s,x=68,base=1282,corpo=40,cor=TINTA): d,b=nomeB(corpo,x,base); s.svg('assinatura',P(cor,d)); s.tx.append(('O Estrategista',corpo,[round(v,1) for v in b])); return s
def cfit(txt,W,track=-0.018,ft=B9):
    t=txt[:-1] if txt.endswith('.') else txt; b=curva(t,ft,1000,0,0,track)[2]; w=b[2]-b[0]+(210 if txt.endswith('.') else 0); return 1000*W/w
def feliz():
    p=PB('B-feliz2027',1080,1350); L=212; W=944-L-54; d1,c,b1=encaixa('20',B9,W,68,topo=68,track=-0.02); d2,c2,b2=encaixa('27',B9,W,68,topo=b1[3]+46,track=-0.02); p.svg('2027',P(TINTA,d1)+P(TINTA,d2)); p.svg('exclamacao torre',P(TINTA,excl(1012-L,68,b2[3]-68,L,'b'))); p.tx+= [('20',round(c),b1),('27',round(c2),b2)]
    p.txt('texto',['No xadrez, este sinal','marca o lance bem jogado.','Feliz ano novo.'],STX,56,66,b2[3]+112,66,TINTA); return p.sig().grava()
def capa():
    p=PB('B-capa',1080,1350); c=cfit('Lançamento',944); p.tit('titulo',['Lançamento','é xadrez.','A maioria','joga dama.'],c,62,190,c*0.93)
    y=190+3*c*0.93+92; p.sin('torre','!',1012,y,1282-y,dir=True); return p.sig().grava()
def autoridade():
    p=PB('B-autoridade',1080,1350,PAP); c=cfit('Abrir a venda',944); p.tit('titulo',['Abrir a venda','sem ouvir','quem compra'],c,63,158,c*0.95); d,w=sinal('??',0,0,560); A=560*944/w; y=158+2*c*0.95+92; p.sin('dois sinais','??',68,y,A)
    p.txt('texto',['No xadrez, dois sinais: erro grave.'],STX,52,67,y+A+94,60,TINTA); return p.sig().grava()
def frase():
    p=PB('B-frase',1080,1350,PAP); c=cfit('Você atende.',944); p.cor('casa amarela',AMA,0,945,1080,405); p.tit('titulo',['Você atende.','Eu desenho','e comando','o seu','lançamento.'],min(c,cfit('lançamento.',944)),62,190,min(c,cfit('lançamento.',944))*0.96); return p.sig().grava()
def retrato():
    p=PB('B-retrato',1080,1350); c=cfit('O dia que mais vende',944); p.tit('titulo',['O dia que mais vende','não é a abertura.'],c,64,150,c*1.02); w,h=Image.open('gr/mt-explica.png').size; W=1500; p.img('retrato meio-tom','gr/mt-explica.png',-190,1350-round(h*W/w)+70,W); return p.grava()
def comentada():
    p=PB('B-comentada',1080,1350,PAP); c=cfit('Partida comentada',944); p.tit('titulo',['Partida comentada'],c,64,152,0)
    R=[(['Vender na primeira','semana, sem aquecer'],'?'),(['Prometer sete','dígitos'],'??'),(['Ouvir quem','não comprou'],'!'),(['Plano B escrito','antes de começar'],'!!')]; y0=236; hh=229
    for i,(l,q) in enumerate(R):
        y=y0+i*hh; p.cor(f'casa {i+1}',AMA if i%2==0 else PAP,0,y,1080,hh) if i%2==0 else None; p.txt(f'lance {i+1}',l,B7,58,66,y+101,66,TINTA,-0.012); p.sin(f'sinal {i+1}',q,1012,y+(hh-146)/2,146,dir=True)
    p.cor('casa final',AMA,0,y0+4*hh,1080,1350-y0-4*hh); return p.sig().grava()
def roque():
    p=PB('B-roque',1080,1350,PAP); d,c,b=encaixa('O-O',B9,944,68,topo=68,track=-0.03); p.cor('casa amarela',AMA,0,540,1080,810); p.svg('roque',P(TINTA,d)); p.tx.append(('O-O',round(c),b))
    p.txt('nota',['É assim que se anota o roque.'],STX,52,67,b[3]+80,60,TINTA); c2=cfit('A torre joga',944)*0.94; p.tit('titulo',['Seu nome','é o rei.','A torre joga','por ele.'],c2,62,712,c2*0.93); return p.sig().grava()
def peca():
    p=PB('B-peca',1080,1350); W=1100; w,h=Image.open('gr/mt-pe.png').size; p.tit('titulo',['A peça','que lança,','não a peça','que assiste.'],120,62,164,114); p.img('homem meio-tom','gr/mt-pe.png',118,556,W); return p.sig(base=618).grava()
def miolo():
    p=PB('B-miolo',1080,1350); d,c,b=encaixa('1.',B9,430,68,topo=68); d,cc,b=encaixa('1',B9,300,68,topo=68); p.svg('numeral',P(TINTA,d)+f'<rect x="{b[2]+26}" y="{b[3]-96}" width="96" height="96" fill="{TINTA}"/>'); p.tx.append(('1.',round(cc),b)); p.sin('sinal','!',1012,68,b[3]-68,dir=True)
    p.tit('titulo',['Abertura'],150,62,b[3]+250,0); p.txt('texto',['Antes de desenhar a oferta,','eu ouço quem comprou','e quem não comprou.'],STX,56,66,b[3]+352,70,TINTA); return p.sig().grava()
def avatar():
    p=PB('B-avatar',1080,1080); A=720; p.sin('torre','!',540-RX*A/2,180,A); return p.grava()
def story():
    p=PB('B-story',1080,1920); L=212; W=944-L-54; d1,c,b1=encaixa('20',B9,W,68,topo=300,track=-0.02); d2,c2,b2=encaixa('27',B9,W,68,topo=b1[3]+46,track=-0.02); p.svg('2027',P(TINTA,d1)+P(TINTA,d2)); p.svg('exclamacao torre',P(TINTA,excl(1012-L,300,b2[3]-300,L,'b'))); p.tx+= [('20',round(c),b1),('27',round(c2),b2)]
    p.txt('texto',['No xadrez, este sinal marca','o lance bem jogado. Feliz ano novo.'],STX,56,66,b2[3]+104,66,TINTA); return p.sig(base=1480,corpo=46).grava()
if __name__=='__main__':
    F=sys.argv[1:] or ['feliz','capa','autoridade','frase','retrato','comentada','roque','peca','miolo','avatar','story']; render(*[globals()[f]().nome for f in F])
