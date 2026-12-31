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
    def g1(s,tag,x,y,w,n='retrato'):
        s.img(n+' papel',f'gr/l-{tag}-papel.png',x,y,w); return s.img(n+' linha',f'gr/l-{tag}.png',x,y,w)
    def t2(s,n,L,ft,corpo,x,y,ent,track=0.0,pares=None,ampl=0.010):
        """pares: {indice da linha: {indice da letra: ajuste em em}}. Linha com pares nao passa pelo ajuste automatico"""
        o=[]; 
        V={q for x_,y_,w_,h_,_ in s.casas for q in (x_,x_+w_) if 0<q<s.W}
        for i,l in enumerate(L):
            xx=x+(0.075*corpo if l[0]=='j' else 0); tk=track; yb=y+i*ent
            pr=(pares or {}).get(i)
            for X in V:
                if pr and x<X<x+curva(l,ft,corpo,0,0,tk,pr)[1]:
                    q=lascas(l,ft,corpo,xx,X,tk,pares=pr)
                    if q: print(f'   lasca {s.nome}: "{l}" {q} linhas (ajuste manual)')
                if not pr and any(y_<yb-0.2*corpo<y_+h_ and X in (x_,x_+w_) for x_,y_,w_,h_,_ in s.casas) and x<X<x+curva(l,ft,corpo,0,0,tk)[1]:
                    tk,n0,n1=melhor_track(l,ft,corpo,xx,X,tk,ampl)
                    if n0: print(f'   lasca {s.nome}: "{l}" {n0}->{n1} linhas, espaco {tk-track:+.4f}')
            d,w,b=curva(l,ft,corpo,xx,yb,tk,pr); o.append(d); s.tx.append((l,round(corpo),[round(v,1) for v in b]))
        return s.d2(n,lambda c: P(c,''.join(o)))
    def sig(s,x,base,W=336):
        d,b,c=nomeA(W,x,base); REG[('O Estrategista',)+tuple(round(v) for v in b)]=d; s.tx.append(('O Estrategista',round(c),[round(v,1) for v in b])); return s.d2('assinatura',lambda k: P(k,d))
def pelo_espaco(l,ft,corpo,x,X,i,track,ate=22):
    """letra igual em todas as linhas: so o espaco i abre ou fecha, ate a divisa X cair no meio de uma letra ou num vazio"""
    R=[(lascas(l,ft,corpo,x,X,track,pares={i:v/corpo},minimo=7)+abs(v)*0.25,abs(v),v) for v in range(-5,ate+1)]; q=min(R); print(f'   espaco "{l}": {q[2]:+d} px, {lascas(l,ft,corpo,x,X,track,pares={i:q[2]/corpo},minimo=7)} linhas'); return {i:q[2]/corpo}
S_FRASE=444
def caixa(tag):
    """limites da silhueta dentro do PNG da peca gravada"""
    from PIL import Image
    im=Image.open(f'gr/{tag}-fpos.png'); return im.size[0],im.getchannel('A').point(lambda v:255 if v>127 else 0).getbbox()
# campo, tinta, nome, letra (nenhuma existe nos tres sistemas), largura, espaco entre letras
CLI=[('#0F5A3F','#F1F2EE','Dra. Seu Nome',fonte('clientes/GildaDisplay-Regular.ttf'),800,0.0),('#7C1F2E','#F1F2EE','SEU NOME ADVOGADOS',fonte('clientes/Marcellus-Regular.ttf'),944,0.07),('#D9D6CE','#1D1D1B','seu nome arquitetura',fonte('clientes/Jost[wght].ttf',wght=400),760,-0.01)]
def nome_cliente(p,i,y,meio):
    """escreve a marca do cliente com a altura de x centrada em `meio`"""
    c,f,n,ft,W,tk=CLI[i]; _,_,b=curva(n,ft,1000,0,0,tk); k=1000*W/(b[2]-b[0]); alt=curva('n' if n!=n.upper() else 'N',ft,k,0,0)[2]; d,cc,b=encaixa(n,ft,W,68,base=y+meio+(alt[3]-alt[1])/2,track=tk); p.svg(f'nome cliente {i+1}',P(f,d)); p.tx.append((n,round(cc),b))
def lado():
    """a marca do cliente na frente, na cor e na letra dela. a divisa vira a etiqueta de quem assina"""
    S=464; p=PA('A-lado',1080,1350,[(0,0,1080,1350,'p')])
    for i,(c,f,*_) in enumerate(CLI):
        y=i*450; p.cor(f'campo cliente {i+1}',c,0,y,1080,450); nome_cliente(p,i,y,155)
        p.cor(f'etiqueta {i+1}',f,0,y+310,S,140); d,_,b=curva('Curso lançado por',STX,40,68,y+393); p.svg(f'curso lancado por {i+1}',P(c,d)); p.tx.append(('Curso lançado por',40,[round(v,1) for v in b])); d,b,c_=nomeA(400,S+48,y+380); p.svg(f'assinatura {i+1}',P(f,d)); p.tx.append(('O Estrategista',round(c_),[round(v,1) for v in b]))
    return p.grava()
def corpo_para(txt,ft,W,track=0.0): return encaixa(txt,ft,W,0,base=0,track=track)[1]
def feliz():
    S=427; p=PA('A-feliz2027',1080,1350,[(0,0,S,1350,'n'),(S,0,1080-S,1350,'p')]); d,c,b=encaixa('2027',LC,944,68,topo=66,track=0.004); p.d2('2027',lambda k:P(k,d)); p.tx.append(('2027',round(c),b))
    p.g1('base',S-687,438,1380); p.t2('texto',['Feliz ano novo.','Que o seu nome','só assine o que','tem plano.'],STX,39,696,622,49); p.sig(696,866,316); return p.grava()
def autoridade():
    S=405; p=PA('A-autoridade',1080,1350,[(0,0,S,1350,'n'),(S,0,1080-S,1350,'p')]); L=['Quem comanda','o seu lançamento','tem nome e rosto.']; c=corpo_para(L[2],LC,944,-0.006)
    p.t2('titulo',L,LC,c,65,156,c*1.02,-0.006,pares={1:{1:13/c,5:14/c,**{k:-1.9/c for k in range(6,15)}}}); p.g1('aut',0,438,1080); y=560; p.t2('nome',['Bruno Israel','Gonçalves'],STX,40,67,y,48); p.t2('cargo',['Estrategista','de lançamento'],STX,40,67,y+118,48); p.t2('anos',['13 anos de','marketing digital'],STX,40,67,y+236,48); p.sig(68,980,296); return p.grava()
def capa():
    S=918; p=PA('A-capa',1080,1350,[(0,0,S,1350,'n'),(S,0,1080-S,1350,'p')]); h=1560; w=round(h*2220/3000); p.g2('torre-g',S-w//2,30,w,'torre'); c=corpo_para('Lançamento',LC,506,-0.006)
    p.t2('titulo',['Lançamento','é xadrez.','A maioria','joga dama.'],LC,c,65,150,c*1.10,-0.006); p.sig(68,1264); return p.grava()
def miolo():
    S=270; p=PA('A-miolo',1080,1350,[(0,0,S,1350,'p'),(S,0,1080-S,1350,'n')]); d,c,b=encaixa('1',LC,262,139,topo=68); p.d2('numeral',lambda k:P(k,d)); p.tx.append(('1',round(c),b)); w,q=caixa('torre-i'); p.g2('torre-i',1012-q[2],round(b[3])-q[3],w,'torre')
    p.t2('titulo',['Abertura'],LC,150,318,884,0,-0.006); p.t2('texto',['Antes de desenhar o plano,','eu ouço quem comprou','e quem não comprou.'],STX,46,327,968,62); p.sig(676,1264); return p.grava()
def frase():
    S=S_FRASE; p=PA('A-frase',1080,1350,[(0,0,S,1350,'n'),(S,0,1080-S,1350,'p')]); L=['Você atende.','Eu desenho','e comando','o seu','lançamento.']; c=min(corpo_para(l,LC,936,-0.006) for l in L)
    p.t2('titulo',L,LC,c,66,208,c*0.92,-0.006); w,q=caixa('torre-f'); p.g2('torre-f',68-q[0],1294-q[3],w,'torre'); p.sig(676,1264); return p.grava()
def olhos():
    p=PA('A-olhar',1080,1350,[(0,0,540,760,'n'),(540,0,540,760,'p'),(0,760,540,590,'p'),(540,760,540,590,'n')]); p.g1('olhos',0,0,1080,'olhar')
    c=corpo_para('quem não comprou.',LC,944,-0.006); p.t2('titulo',['Eu começo','ouvindo','quem não comprou.'],LC,c,64,888,c*0.93,-0.006,ampl=0.020); p.sig(676,1264); return p.grava()
def maos():
    S=594; p=PA('A-maos',1080,1350,[(0,0,S,810,'p'),(S,0,1080-S,810,'n'),(0,810,S,540,'n'),(S,810,1080-S,540,'p')]); p.g2('maos',0,0,1080,'maos')
    c=corpo_para('não a peça que assiste.',LC,944,-0.006); p.t2('titulo',['A peça que lança,','não a peça que assiste.'],LC,c,66,946,c*1.14,-0.006); p.sig(676,1264); return p.grava()
def divisao():
    S=540; p=PA('A-divisao',1080,1350,[(0,0,S,1350,'n'),(S,0,1080-S,1350,'p')]); c=corpo_para('Meu',LC,404,-0.006); x2=S+68
    p.t2('seu',['Seu'],LC,c,64,300,0,-0.006); p.t2('meu',['Meu'],LC,c,x2-4,300,0,-0.006)
    p.t2('lista seu',['O conteúdo','A oferta','O preço'],LC,82,67,470,112,-0.004); p.t2('lista meu',['A pesquisa','A equipe','Os números','O plano B'],LC,82,x2,470,112,-0.004); p.sig(676,1264); return p.grava()
def recusas():
    b=270; p=PA('A-recusas',1080,1350,[(540*k,i*b,540,b,'n' if (i+k)%2==0 else 'p') for i in range(5) for k in (0,1)]); c=corpo_para('O que eu não assino.',LC,944,-0.006); p.t2('titulo',['O que eu não assino.'],LC,c,66,174,0,-0.006,ampl=0.016)
    Q=[['Lançamento a dez dias','da venda.'],['Campanha sem ouvir','quem compra.'],['Promessa de','faturamento.']]; E={0:{0:10},1:{0:8,1:4}}
    for i,l in enumerate(Q): p.t2(f'recusa {i+1}',l,LC,86,67,b*(i+1)+117,100,-0.004,pares={k:pelo_espaco(l[k],LC,86,67,540,v,-0.004) for k,v in E.get(i,{}).items()})
    p.sig(676,1264); return p.grava()
def reel():
    p=PA('A-reel',1080,1350,[(0,0,1080,540,'p'),(0,540,1080,810,'n')]); p.g1('explica',112,384,1340); c=corpo_para('O dia que mais vende',LC,944,-0.006); p.t2('titulo',['O dia que mais vende','não é a abertura.'],LC,c,65,168,c*0.96,-0.006); p.sig(68,478); return p.grava()
def roque():
    S=540; p=PA('A-roque',1080,1350,[(0,0,S,1350,'p'),(S,0,1080-S,1350,'n')]); c=corpo_para('A torre joga por ele.',LC,944,-0.006); p.t2('titulo',['Seu nome é o rei.','A torre joga por ele.'],LC,c,65,168,c*0.96,-0.006,ampl=0.016)
    from PIL import Image; r=Image.open('gr/rei-m-pos.png').size; t=Image.open('gr/torreq-pos.png').size; chao=1298; p.g2('torreq',270-t[0]//2,round(chao-0.9462*t[1]),t[0],'torre'); p.g2('rei-m',810-r[0]//2,round(chao-0.984*r[1]),r[0],'rei'); tw,tq=caixa('torreq'); topo=round(chao-0.9462*t[1])+tq[1]; p.sig(270-168,topo-42-20); return p.grava()   # o nome fica em cima da torre: a torre e ele
def avatar(nome='A-avatar',tudo=False):
    p=PA(nome,1080,1080,[(0,0,1080,1080,'n')] if tudo else [(0,0,540,1080,'n'),(540,0,540,1080,'p')]); p.g1('rosto',0,0,1080); return p.grava()
def story():
    S=427; p=PA('A-story',1080,1920,[(0,0,S,1920,'n'),(S,0,1080-S,1920,'p')]); d,c,b=encaixa('2027',LC,944,68,topo=356,track=0.004); p.d2('2027',lambda k:P(k,d)); p.tx.append(('2027',round(c),b))
    p.g1('base',S-687,1920-1131+12,1380); p.t2('texto',['Feliz ano novo.','Que o seu nome','só assine o que','tem plano.'],STX,43,702,982,54); p.sig(702,1250,310); return p.grava()
def oSplit(p,x,y,A,n='simbolo'):
    """simbolo do modelo A: o O da assinatura atravessado pela linha que inverte. A = lado da casa"""
    h=A/2; p.svg(n+' campo',f'<rect x="{x}" y="{y}" width="{h}" height="{A}" fill="{PET}"/><rect x="{x+h}" y="{y}" width="{h}" height="{A}" fill="{OSSO}"/>'); _,_,b=curva('O',LC,1000,0,0); c=0.70*A/((b[3]-b[1])/1000); w=(b[2]-b[0])*c/1000; d,_,bb=curva('O',LC,c,x+h-w/2-b[0]*c/1000,y+A/2+(b[3]-b[1])*c/2000-b[3]*c/1000)
    p.svg(n+' O claro',P(OSSO,d),f'inset({y}px {p.W-x-h}px {p.H-y-A}px {x}px)'); p.svg(n+' O escuro',P(PET,d),f'inset({y}px {p.W-x-A}px {p.H-y-A}px {x+h}px)')
def marca():
    S=540; p=PA('A-marca',1080,1350,[(0,0,S,540,'n'),(S,0,540,540,'p'),(0,540,S,405,'p'),(S,540,540,405,'n'),(0,945,1080,405,'p')]); p.sig(68,300,934)
    oSplit(p,68+0,608,270); 
    from PIL import Image
    w,h=Image.open('gr/torre-v-neg.png').size; p.g2('torre-v',S+270-w//2,558,w,'vinheta')
    p.t2('letra',['Libre Caslon','Condensed'],LC,84,66,1050,80,-0.004); p.t2('letra texto',['STIX Two Text, para ler.'],STX,40,67,1232,0); p.cor('amostra petroleo',PET,676,1003,336,132); p.cor('amostra osso',OSSO,676,1151,336,132); p.svg('fio amostra',f'<rect x="677" y="1152" width="334" height="130" fill="none" stroke="{PET}" stroke-width="2"/>'); d,_,b=curva('12303A',STX,38,700,1115); p.svg('codigo 1',P(OSSO,d)); p.tx.append(('12303A',38,b)); d,_,b=curva('E5E8E2',STX,38,700,1263); p.svg('codigo 2',P(PET,d)); p.tx.append(('E5E8E2',38,b)); return p.grava()
def cliente():
    S=405; p=PA('A-cliente',1080,1350,[(0,0,S,405,'n'),(S,0,1080-S,405,'p'),(0,405,1080,945,'p')]); p.t2('documento',['Plano de','lançamento'],STX,46,68,108,52); c=corpo_para('Seu nome aqui.',LC,944,-0.006); p.t2('nome',['Seu nome aqui.'],LC,c,66,328,0,-0.006)
    R=[('1','Abertura','Pesquisa com o público'),('2','Gambito','Convite'),('3','Meio-Jogo','Aquecimento e evento'),('4','Xeque-Mate','Inscrições'),('5','Promoção','Apoio aos alunos')]
    for i,(n,l,t) in enumerate(R):
        y=405+i*124; p.svg(f'linha {i+1}',f'<rect x="68" y="{y+122}" width="944" height="2" fill="{PET}"/>'); p.t2(f'numero {i+1}',[n],LC,64,68,y+86,0); p.t2(f'lance {i+1}',[l],LC,64,144,y+86,0,-0.004); p.t2(f'descricao {i+1}',[t],STX,38,560,y+84,0)
    p.svg('linha da cliente',f'<rect x="68" y="1244" width="400" height="3" fill="{PET}"/>'); p.t2('aprova',['Aprova conteúdo,','oferta e preço'],STX,32,68,1090,40); p.t2('assina cliente',['Seu nome'],STX,32,68,1284,0); p.t2('comanda',['Responde pelo','comando'],STX,32,676,1090,40); p.sig(676,1226,336); return p.grava()
if __name__=='__main__':
    F=sys.argv[1:] or ['feliz','autoridade','capa','miolo','frase','olhos','divisao','recusas','reel','roque','avatar','story','marca','cliente','lado']; render(*[globals()[f]().nome for f in F])
