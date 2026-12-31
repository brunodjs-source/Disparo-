import sys
from peca import *; from marcas import *; from sinais import *; from excl import excl
from PIL import Image
PAP='#F4F4F0'
def curvaH(c): b=curva('V',B9,c,0,0)[2]; return b[3]-b[1]   # altura da maiuscula
def nomeB(corpo,x,base,torre=True):
    """B: exclamacao-torre + nome. O pingo do i e quadrado como a base da torre (letra Lance). devolve d, bbox"""
    A=corpo*1.04; L=(0.44 if corpo<70 else RX)*A; x0=x+(L+0.38*corpo if torre else 0); d,_,b=curva('O Estrategista',B7,corpo,x0,base,-0.012,{0:-0.03})
    if torre: d+=excl(x,base-A+0.02*corpo,A,L,'b',mini=corpo<70)
    return d,[x if torre else b[0],min(b[1],base-A) if torre else b[1],b[2],b[3]]
class PB(Peca):
    def __init__(s,nome,W,H,papel=AMA): super().__init__(nome,W,H,papel); s.cor('papel',papel)
    def tit(s,n,L,corpo,x,y,ent,cor=TINTA,track=-0.018,ft=B9):
        """titulo em Lance Black. Abaixo do corpo 115 a letra abre: o aperto do titulo gigante vira borrao no celular"""
        o=[]; fo=None
        if corpo<115 and ft is B9: track,fo=0.0,0.036
        for i,l in enumerate(L):
            xx=x+(0.095*corpo if l[0]=='j' else 0); d,w,b=curva(l,ft,corpo,xx,y+i*ent,track,folga=fo); o.append(d)
            s.tx.append((l,round(corpo),[round(v,1) for v in b]))
        s.svg(n,P(cor,''.join(o))); return s
    def sin(s,n,q,x,y,A,cor=TINTA,mini=False,dir=False):
        d,w=sinal(q,0,0,A,mini); x=x-w if dir else x; s.svg(n,f'<path fill="{cor}" transform="translate({x:.1f} {y:.1f})" d="{d}"/>'); return x,w
    def sig(s,x=68,base=1282,corpo=40,cor=TINTA): d,b=nomeB(corpo,x,base); REG[('O Estrategista',)+tuple(round(v) for v in b)]=d; s.svg('assinatura',P(cor,d)); s.tx.append(('O Estrategista',corpo,[round(v,1) for v in b])); return s
def cfit(txt,W,track=-0.018,ft=B9):
    b=curva(txt,ft,1000,0,0,track)[2]; c=1000*W/(b[2]-b[0])
    if c<115 and ft is B9: b=curva(txt,ft,1000,0,0,0.0,folga=0.036)[2]; c=min(114.9,1000*W/(b[2]-b[0]))
    return c
def feliz():
    p=PB('B-feliz2027',1080,1350); L=232; W=944-L-54; d1,c,b1=encaixa('20',B9,W,68,topo=68,track=-0.02); d2,c2,b2=encaixa('27',B9,W,68,topo=b1[3]+46,track=-0.02); p.svg('2027',P(TINTA,d1)+P(TINTA,d2)); p.svg('exclamacao torre',P(TINTA,excl(1012-L,68,b2[3]-68,L,'b'))); p.tx+= [('20',round(c),b1),('27',round(c2),b2)]
    p.txt('texto',['Feliz ano novo. No xadrez,','este sinal marca o bom lance.','Que o seu 2027 tenha vários.'],STX,56,66,b2[3]+112,66,TINTA); return p.sig().grava()
def capa():
    p=PB('B-capa',1080,1350); c=cfit('Lançamento',944); p.tit('titulo',['Lançamento','é xadrez.','A maioria','joga dama.'],c,62,190,c*1.10)
    y=190+3*c*1.10+84; p.sin('torre','!',1012,y,1282-y,dir=True); return p.sig().grava()
def autoridade():
    p=PB('B-autoridade',1080,1350,PAP); c=cfit('Abrir a venda',944); p.tit('titulo',['Abrir a venda','sem ouvir','quem compra'],c,63,158,c*0.95); d,w=sinal('??',0,0,560); A=560*944/w; y=158+2*c*0.95+92; p.sin('dois sinais','??',68,y,A)
    p.txt('texto',['No xadrez, este sinal marca','o erro grave.'],STX,52,67,y+A+94,60,TINTA); return p.sig().grava()
def frase():
    """quem atende fica em cima, na casa amarela. quem desenha e comanda, embaixo, na branca"""
    p=PB('B-frase',1080,1350,PAP); c=min(cfit('Você atende.',944),cfit('lançamento.',944)); p.cor('casa amarela',AMA,0,0,1080,405); p.tit('voce',['Você atende.'],c,62,405/2+curvaH(c)/2,0); p.tit('eu',['Eu desenho','e comando','o seu','lançamento.'],c,62,405+68+curvaH(c)+8,c*0.96); return p.sig().grava()
def retrato():
    p=PB('B-retrato',1080,1350); c=cfit('O dia que mais vende',944); p.tit('titulo',['O dia que mais vende','não é a abertura.'],c,64,150,c*1.02); w,h=Image.open('gr/mt-pensa.png').size; W=1420; p.img('retrato meio-tom','gr/mt-pensa.png',-196,1350-round(h*W/w)+96,W); return p.sig(base=376).grava()
def comentada():
    p=PB('B-comentada',1080,1350,PAP); c=cfit('Partida comentada',944); p.tit('titulo',['Partida comentada'],c,64,152,0)
    R=[(['Vender na primeira','semana, sem aquecer'],'?','Erro'),(['Prometer','faturamento'],'??','Erro grave'),(['Ouvir quem','não comprou'],'!','Bom lance'),(['Plano B escrito','antes de começar'],'!!','Lance brilhante')]; y0=236; hh=229
    for i,(l,q,e) in enumerate(R):
        y=y0+i*hh; p.cor(f'casa {i+1}',AMA if i%2==0 else PAP,0,y,1080,hh) if i%2==0 else None; p.txt(f'lance {i+1}',l,B7,58,66,y+101,66,TINTA,-0.012); p.sin(f'sinal {i+1}',q,1012,y+30,112,dir=True)
        w=curva(e,STX,38,0,0)[2][2]; p.txt(f'veredito {i+1}',[e],STX,38,1012-w,y+192,0,TINTA)
    p.cor('casa final',AMA,0,y0+4*hh,1080,1350-y0-4*hh); return p.sig().grava()
def roque():
    p=PB('B-roque',1080,1350,PAP); d,c,b=encaixa('O-O',B9,944,68,topo=62,track=-0.03); p.cor('casa amarela',AMA,0,594,1080,756); p.svg('roque',P(TINTA,d)); p.tx.append(('O-O',round(c),b))
    p.txt('nota',['O-O é o roque: o lance que protege','o rei e põe a torre em jogo.'],STX,52,67,b[3]+74,60,TINTA); c2=cfit('A torre joga',944)*0.90; p.tit('titulo',['Seu nome','é o rei.','A torre joga','por ele.'],c2,62,746,c2*0.95); return p.sig().grava()
def peca():
    p=PB('B-peca',1080,1350); p.tit('titulo',['A peça','que lança,','não a peça','que assiste.'],120,62,164,120); p.img('homem meio-tom','gr/mt-busto.png',0,560,1080); p.txt('nome',['Bruno Israel','Gonçalves'],STX,42,67,640,50,TINTA); p.txt('cargo',['Estrategista','de lançamento'],STX,42,67,764,50,TINTA); return p.sig(base=940).grava()
def miolo():
    p=PB('B-miolo',1080,1350); d,c,b=encaixa('1.',B9,430,68,topo=68); d,cc,b=encaixa('1',B9,300,68,topo=68); p.svg('numeral',P(TINTA,d)+f'<rect x="{b[2]+26}" y="{b[3]-96}" width="96" height="96" fill="{TINTA}"/>'); p.tx.append(('1.',round(cc),b)); p.sin('sinal','!',1012,68,b[3]-68,dir=True)
    p.tit('titulo',['Abertura'],150,62,b[3]+250,0); p.txt('texto',['Antes de desenhar o plano,','eu ouço quem comprou','e quem não comprou.'],STX,56,66,b[3]+352,70,TINTA); return p.sig().grava()
def avatar():
    p=PB('B-avatar',1080,1080); A=880; L=RX*A; p.svg('torre',P(TINTA,excl(540-L/2,(1080-A)/2,A,L,fresta=0.25))); return p.grava()   # fresta maior: a miniatura do perfil tem 40 px
def story():
    p=PB('B-story',1080,1920); L=232; W=944-L-54; d1,c,b1=encaixa('20',B9,W,68,topo=300,track=-0.02); d2,c2,b2=encaixa('27',B9,W,68,topo=b1[3]+46,track=-0.02); p.svg('2027',P(TINTA,d1)+P(TINTA,d2)); p.svg('exclamacao torre',P(TINTA,excl(1012-L,300,b2[3]-300,L,'b'))); p.tx+= [('20',round(c),b1),('27',round(c2),b2)]
    p.txt('texto',['Feliz ano novo. No xadrez,','este sinal marca o bom lance.','Que o seu 2027 tenha vários.'],STX,56,66,b2[3]+112,66,TINTA); return p.sig(base=1540,corpo=46).grava()
def lado():
    """a marca do cliente na frente, na cor e na letra dela. embaixo, a assinatura"""
    from a import CLI,nome_cliente
    p=PB('B-lado',1080,1350,PAP)
    for i,(c,f,*_) in enumerate(CLI):
        y=i*450; p.cor(f'campo cliente {i+1}',c,0,y,1080,450); nome_cliente(p,i,y,170)
        d,_,b=curva('Curso lançado por',STX,42,67,y+382); p.svg(f'curso lancado por {i+1}',P(f,d)); p.tx.append(('Curso lançado por',42,[round(v,1) for v in b])); x=b[2]+44; d,b=nomeB(56,x,y+382); p.svg(f'assinatura {i+1}',P(f,d)); p.tx.append(('O Estrategista',56,[round(v,1) for v in b]))
    return p.grava()
def marca():
    p=PB('B-marca',1080,1350); d,bb=nomeB(100,0,0); c=100*944/(bb[2]-bb[0]); d,bb=nomeB(c,68,330); p.svg('logotipo',P(TINTA,d)); p.tx.append(('O Estrategista',round(c),bb)); p.cor('faixa branca',PAP,0,540,1080,405)
    x=68
    for q in ('!','?','!!','??'): _,w=p.sin('sinal '+q,q,x,644,196); x+=w+(944-sum(sinal(k,0,0,196)[1] for k in ('!','?','!!','??')))/3
    p.txt('letra',['Lance'],B9,128,64,1081,0,TINTA,-0.018); p.txt('letra texto',['STIX Two Text, para ler.'],STX,42,67,1152,0,TINTA); p.cor('amostra tinta',TINTA,676,985,336,142); p.cor('amostra branco',PAP,676,1140,336,142); p.txt('codigo tinta',['15181B'],STX,38,700,1106,0,PAP); p.txt('codigo papel',['F4F4F0'],STX,38,700,1261,0,TINTA); p.txt('codigo amarelo',['F2C21A'],STX,38,67,1261,0,TINTA); return p.grava()
def cliente():
    p=PB('B-cliente',1080,1350,PAP); p.cor('casa amarela',AMA,0,0,1080,378); p.txt('documento',['Plano de lançamento'],STX,50,67,122,0,TINTA); c=cfit('Seu nome aqui.',944); p.tit('nome',['Seu nome aqui.'],c,63,290,0)
    R=[('1','Abertura','Pesquisa',''),('2','Gambito','Convite',''),('3','Meio-Jogo','Aquecimento',''),('4','Xeque-Mate','Inscrições',''),('5','Promoção','Apoio aos alunos','')]; hh=164
    for i,(n,l,t,q) in enumerate(R):
        y=378+i*hh; p.svg(f'linha {i+1}',f'<rect x="0" y="{y+hh-3}" width="1080" height="3" fill="{TINTA}"/>'); p.txt(f'numero {i+1}',[n+'.'],B9,72,68,y+106,0,TINTA); p.txt(f'lance {i+1}',[l],B7,72,166,y+106,0,TINTA,-0.014); p.txt(f'etapa {i+1}',[t],STX,40,690,y+104,0,TINTA)
        if q: p.sin(f'sinal {i+1}',q,1012,y+28,106,dir=True)
    return p.sig().grava()
if __name__=='__main__':
    F=sys.argv[1:] or ['feliz','capa','autoridade','frase','retrato','comentada','roque','peca','miolo','avatar','story','marca','cliente','lado']; render(*[globals()[f]().nome for f in F])
