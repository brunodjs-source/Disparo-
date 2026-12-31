import sys
from peca import *; from marcas import *; from logos import nomeA
class PA(Peca):
    """Modelo A. casas=[(x,y,w,h,'n'|'p')]: n = escura (petroleo), p = clara (osso). Tudo que atravessa inverte."""
    def __init__(s,nome,W,H,casas):
        super().__init__(nome,W,H,OSSO); s.casas=casas; s.cor('fundo osso',OSSO)
        n=[c for c in casas if c[4]=='n']; s.svg('casas petroleo',''.join(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{PET}"/>' for x,y,w,h,_ in n))
        f=lambda k:"path('"+' '.join(f'M{x} {y}h{w}v{h}h{-w}Z' for x,y,w,h,t in casas if t==k)+"')"; s.cn,s.cp=f('n'),f('p'); s.tn=any(c[4]=='n' for c in casas); s.tp=any(c[4]=='p' for c in casas)
    def d2(s,n,inner):   # inner(cor)
        if s.tp: s.svg(n+' em casa clara',inner(PET),s.cp)
        if s.tn: s.svg(n+' em casa escura',inner(OSSO),s.cn)
        return s
    def g2(s,tag,x,y,w,n='gravura'):
        if s.tp: s.img(n+' fundo claro',f'gr/{tag}-fpos.png',x,y,w,s.cp); s.img(n+' positiva',f'gr/{tag}-pos.png',x,y,w,s.cp)
        if s.tn: s.img(n+' fundo escuro',f'gr/{tag}-fneg.png',x,y,w,s.cn); s.img(n+' negativa',f'gr/{tag}-neg.png',x,y,w,s.cn)
        return s
    def t2(s,n,L,ft,corpo,x,y,ent,track=0.0,pares=None):
        o=[]; 
        for i,l in enumerate(L): d,w,b=curva(l,ft,corpo,x,y+i*ent,track,pares); o.append(d); s.tx.append((l,round(corpo),[round(v,1) for v in b]))
        return s.d2(n,lambda c: P(c,''.join(o)))
    def sig(s,x,base,W=336):
        d,b,c=nomeA(W,x,base); s.tx.append(('O Estrategista',round(c),[round(v,1) for v in b])); return s.d2('assinatura',lambda k: P(k,d))
def corpo_para(txt,ft,W,track=0.0): return encaixa(txt,ft,W,0,base=0,track=track)[1]
def feliz():
    S=405; p=PA('A-feliz2027',1080,1350,[(0,0,S,1350,'n'),(S,0,1080-S,1350,'p')]); d,c,b=encaixa('2027',LC,944,68,topo=66,track=0.004); p.d2('2027',lambda k:P(k,d)); p.tx.append(('2027',round(c),b))
    p.g2('base',404-687,364,1380,'retrato'); p.t2('texto',['Feliz ano novo.','Que o seu nome','só assine o que','tem plano.'],STX,39,676,588,49); p.sig(676,832); return p.grava()
def autoridade():
    S=648; p=PA('A-autoridade',1080,1350,[(0,0,S,1350,'p'),(S,0,1080-S,1350,'n')]); c=corpo_para('Faltam dez dias?',LC,944,-0.006)
    p.t2('titulo',['Faltam dez dias?','Eu digo não.'],LC,c,64,176,c*0.94,-0.006); p.g2('pe',S-605,404,1040,'retrato'); p.sig(68,520,296); return p.grava()
def capa():
    S=902; p=PA('A-capa',1080,1350,[(0,0,S,1350,'n'),(S,0,1080-S,1350,'p')]); h=1560; w=round(h*2220/3000); p.g2('torre-g',S-w//2,30,w,'torre'); c=corpo_para('Lançamento',LC,506,-0.006)
    p.t2('titulo',['Lançamento','é xadrez.','A maioria','joga dama.'],LC,c,65,150,c*1.10,-0.006); p.sig(68,1264,296); return p.grava()
def miolo():
    S=270; p=PA('A-miolo',1080,1350,[(0,0,S,1350,'p'),(S,0,1080-S,1350,'n')]); d,c,b=encaixa('1',LC,262,139,topo=68); p.d2('numeral',lambda k:P(k,d)); p.tx.append(('1',round(c),b))
    p.t2('titulo',['Abertura'],LC,150,324,884,0,-0.006); p.t2('texto',['Antes de desenhar a oferta,','eu ouço quem comprou','e quem não comprou.'],STX,46,327,968,62); p.sig(676,1264); return p.grava()
def frase():
    S=405; p=PA('A-frase',1080,1350,[(0,0,S,1350,'n'),(S,0,1080-S,1350,'p')]); c=corpo_para('lançamento.',LC,944,-0.008); L=['Você atende.','Eu desenho','e comando','o seu','lançamento.']
    p.t2('titulo',L,LC,c,62,214,c*0.90,-0.008); p.sig(676,1264); return p.grava()
def olhos():
    p=PA('A-olhar',1080,1350,[(0,0,540,760,'n'),(540,0,540,760,'p'),(0,760,540,590,'p'),(540,760,540,590,'n')]); p.g2('olhos',0,0,1080,'olhar')
    c=corpo_para('quem não comprou.',LC,944,-0.006); p.t2('titulo',['Eu começo','ouvindo','quem não comprou.'],LC,c,64,888,c*0.93,-0.006); p.sig(676,1264); return p.grava()
def maos():
    S=594; p=PA('A-maos',1080,1350,[(0,0,S,810,'p'),(S,0,1080-S,810,'n'),(0,810,S,540,'n'),(S,810,1080-S,540,'p')]); p.g2('maos',0,0,1080,'maos')
    c=corpo_para('não a peça que assiste.',LC,944,-0.006); p.t2('titulo',['A peça que lança,','não a peça que assiste.'],LC,c,66,956,c*1.0,-0.006); p.sig(676,1264); return p.grava()
def recusas():
    b=270; p=PA('A-recusas',1080,1350,[(0,i*b,1080,b,'n' if i%2==0 else 'p') for i in range(5)]); c=corpo_para('O que eu não assino.',LC,944,-0.006); p.t2('titulo',['O que eu não assino.'],LC,c,66,174,0,-0.006)
    for i,l in enumerate([['Lançamento com a venda','em dez dias.'],['Campanha sem ouvir','quem compra.'],['Promessa de','sete dígitos.']]): p.t2(f'recusa {i+1}',l,LC,86,67,b*(i+1)+124,86,-0.004)
    p.sig(676,1234); return p.grava()
def reel():
    p=PA('A-reel',1080,1350,[(0,0,1080,540,'p'),(0,540,1080,810,'n')]); p.g2('explica',-13,404,1240,'retrato'); c=corpo_para('O dia que mais vende',LC,944,-0.006); p.t2('titulo',['O dia que mais vende','não é a abertura.'],LC,c,65,168,c*0.96,-0.006); return p.grava()
def roque():
    S=540; p=PA('A-roque',1080,1350,[(0,0,S,1350,'p'),(S,0,1080-S,1350,'n')]); c=corpo_para('A torre joga por ele.',LC,944,-0.006); p.t2('titulo',['Seu nome é o rei.','A torre joga por ele.'],LC,c,65,168,c*0.96,-0.006)
    from PIL import Image; r=Image.open('gr/rei-m-pos.png').size; t=Image.open('gr/torreq-pos.png').size; chao=1298; p.g2('torreq',270-t[0]//2,round(chao-0.9462*t[1]),t[0],'torre'); p.g2('rei-m',810-r[0]//2,round(chao-0.984*r[1]),r[0],'rei'); p.sig(68,520,296); return p.grava()
def avatar():
    p=PA('A-avatar',1080,1080,[(0,0,540,1080,'n'),(540,0,540,1080,'p')]); p.g2('rosto',0,0,1080,'retrato'); return p.grava()
def story():
    S=405; p=PA('A-story',1080,1920,[(0,0,S,1920,'n'),(S,0,1080-S,1920,'p')]); d,c,b=encaixa('2027',LC,944,68,topo=300,track=0.004); p.d2('2027',lambda k:P(k,d)); p.tx.append(('2027',round(c),b))
    W=1560; p.g2('pensa',S-776,1920-1279+20,W,'retrato'); p.t2('texto',['Feliz ano novo.','Que o seu nome','só assine o que','tem plano.'],STX,46,702,870,56); p.sig(702,1150,310); return p.grava()
def oSplit(p,x,y,A,n='simbolo'):
    """simbolo do modelo A: o O da assinatura atravessado pela linha que inverte. A = lado da casa"""
    h=A/2; p.svg(n+' campo',f'<rect x="{x}" y="{y}" width="{h}" height="{A}" fill="{PET}"/><rect x="{x+h}" y="{y}" width="{h}" height="{A}" fill="{OSSO}"/>'); _,_,b=curva('O',LC,1000,0,0); c=0.70*A/((b[3]-b[1])/1000); w=(b[2]-b[0])*c/1000; d,_,bb=curva('O',LC,c,x+h-w/2-b[0]*c/1000,y+A/2+(b[3]-b[1])*c/2000-b[3]*c/1000)
    p.svg(n+' O claro',P(OSSO,d),f'inset({y}px {p.W-x-h}px {p.H-y-A}px {x}px)'); p.svg(n+' O escuro',P(PET,d),f'inset({y}px {p.W-x-A}px {p.H-y-A}px {x+h}px)')
def marca():
    S=540; p=PA('A-marca',1080,1350,[(0,0,S,540,'n'),(S,0,540,540,'p'),(0,540,S,405,'p'),(S,540,540,405,'n'),(0,945,1080,405,'p')]); p.sig(68,300,944)
    oSplit(p,68+0,608,270); 
    from PIL import Image
    w,h=Image.open('gr/torre-v-neg.png').size; p.g2('torre-v',S+270-w//2,558,w,'vinheta')
    p.t2('letra',['Libre Caslon','Condensed'],LC,84,66,1050,80,-0.004); p.t2('letra texto',['STIX Two Text, para ler.'],STX,40,67,1232,0); p.cor('amostra petroleo',PET,676,1003,336,132); p.cor('amostra osso',OSSO,676,1151,336,132); p.svg('fio amostra',f'<rect x="677" y="1152" width="334" height="130" fill="none" stroke="{PET}" stroke-width="2"/>'); d,_,b=curva('12303A',STX,38,700,1115); p.svg('codigo 1',P(OSSO,d)); p.tx.append(('12303A',38,b)); d,_,b=curva('E5E8E2',STX,38,700,1263); p.svg('codigo 2',P(PET,d)); p.tx.append(('E5E8E2',38,b)); return p.grava()
def cliente():
    S=405; p=PA('A-cliente',1080,1350,[(0,0,S,405,'n'),(S,0,1080-S,405,'p'),(0,405,1080,945,'p')]); p.t2('documento',['Plano de lançamento'],STX,46,68,122,0); c=corpo_para('Dra. Seu Nome',LC,944,-0.006); p.t2('nome',['Dra. Seu Nome'],LC,c,66,328,0,-0.006)
    R=[('1','Abertura','Pesquisa e concepção'),('2','Gambito','Captação como convite'),('3','Meio-Jogo','Aquecimento e evento'),('4','Xeque-Mate','Venda'),('5','Promoção','Pós-venda')]
    for i,(n,l,t) in enumerate(R):
        y=405+i*124; p.svg(f'linha {i+1}',f'<rect x="68" y="{y+122}" width="944" height="2" fill="{PET}"/>'); p.t2(f'numero {i+1}',[n],LC,64,68,y+86,0); p.t2(f'lance {i+1}',[l],LC,64,144,y+86,0,-0.004); p.t2(f'descricao {i+1}',[t],STX,38,560,y+84,0)
    p.svg('linha da cliente',f'<rect x="68" y="1244" width="400" height="3" fill="{PET}"/>'); p.t2('aprova',['Aprova promessa,','oferta e preço'],STX,32,68,1124-6,40); p.t2('assina cliente',['Dra. Seu Nome'],STX,32,68,1284,0); p.t2('comanda',['Responde pelo','comando'],STX,32,676,1118,40); p.sig(676,1226,336); return p.grava()
if __name__=='__main__':
    F=sys.argv[1:] or ['feliz','autoridade','capa','miolo','frase','olhos','maos','recusas','reel','roque','avatar','story','marca','cliente']; render(*[globals()[f]().nome for f in F])
