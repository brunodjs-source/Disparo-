import sys
from peca import *; from marcas import *; from letraO import SGO
from PIL import Image
E=104
ST,SG_,SC,SD=.28,.105,.14,.13          # simbolo: espessura, vao, largura e fundo da ameia (fracao do lado)
def ameias(y,xf,e,n=2):
    """ameias na ponta da viga, na mesma proporcao do simbolo"""
    C,D,M=SC/ST*e,SD/ST*e,(1-2*SC)/3/ST*e; x=xf-n*(C+M); return ''.join(f'H{x+i*(C+M):.1f}v{D:.1f}h{C:.1f}v{-D:.1f}' for i in range(n))
def viga(y0,cor,e=E,xf=1080,H=1350,x0=0,desce=True,torre=True): return f'<path fill="{cor}" d="M{x0} {y0}{ameias(y0,xf,e) if torre else ""}H{xf}V{H if desce else y0+e}'+(f'H{xf-e}V{y0+e}' if desce else '')+f'H{x0}Z"/>'
def simbolo(x,y,A,cor,cq=None):
    """a torre em angulo reto guarda o quadrado, que e a marca do cliente. A = lado"""
    t=A*ST; g=A*SG_; c=A*SC; dp=A*SD; m=(A-2*c)/3; q=A-t-g; return f'<path fill="{cor}" d="M{x} {y}h{m}v{dp}h{c}v{-dp}h{m}v{dp}h{c}v{-dp}h{m}v{A}h{-t}v{-(A-t)}h{-(A-t)}Z"/><rect x="{x}" y="{y+A-q}" width="{q}" height="{q}" fill="{cq or cor}"/>',(x,y+A-q,q),t
def cfit(txt,W,ft=SGO,track=0.0): b=curva(txt,ft,1000,0,0,track)[2]; return 1000*W/(b[2]-b[0])
class PC(Peca):
    def __init__(s,nome,W,H,campo=COB): super().__init__(nome,W,H,campo); s.campo=campo; s.f=BRA if campo!=BRA else COB; s.cor('campo',campo)
    def tit(s,n,L,corpo,x,y,ent,cor=None,ft=SGO,track=0.0):
        o=[]
        for i,l in enumerate(L):
            d,w,b=curva(l,ft,corpo,x,y+i*ent,track); 
            if i==0 or True: dx=x-b[0]; d,w,b=curva(l,ft,corpo,x+(dx if l[0] not in 'j' else dx*0.55),y+i*ent,track)
            o.append(d); s.tx.append((l,round(corpo),[round(v,1) for v in b]))
        s.svg(n,P(cor or s.f,''.join(o))); return s
    def foto(s,tag,x,y,w,clip=None): s.img('homem papel',f'gr/g-{tag}-papel.png',x,y,w,clip=clip); return s.img('homem grao',f'gr/g-{tag}.png',x,y,w,clip=clip)
    def vig(s,y0,**k): s.y0=y0; s.svg('viga',viga(y0,s.f,H=s.H,**k)); return s
    def nome_(s,x=68,cor=None,y0=None,corpo=58): d,c,b=curva('O Estrategista',SGO,corpo,x,(s.y0 if y0 is None else y0)+72*corpo/58); s.svg('nome na viga',P(cor or s.campo,d)); s.tx.append(('O Estrategista',corpo,[round(v,1) for v in b])); return s
def feliz():
    p=PC('C-feliz2027',1080,1350); y0=602; d,c,b=encaixa('2027',SG,944,68,base=y0,track=0.0); p.svg('2027',P(BRA,d)); p.tx.append(('2027',round(c),b)); p.vig(y0-1,torre=False); p.foto('busto',152,y0+38,1080)
    p.tit('feliz ano novo',['Feliz ano novo.'],66,68,128,70); p.tit('frase',['Que o seu','comece','com plano.'],100,68,y0+E+130,100); return p.nome_().grava()
def capa():
    p=PC('C-capa',1080,1350); c=cfit('Lançamento',944); p.tit('titulo acima',['Lançamento','é xadrez.'],c,68,262,c*0.86); y0=round(262+c*0.86+70); p.vig(y0); p.tit('titulo abaixo',['A maioria','joga dama.'],c,68,y0+E+236,c*0.86); return p.nome_().grava()
def autoridade():
    p=PC('C-autoridade',1080,1350,BRA); c=cfit('O lançamento é comigo.',850); y0=262; p.tit('acima',['A aula é sua.'],c,68,196,0); p.vig(y0); p.foto('pensa',-130,530,1290); p.tit('abaixo',['O lançamento é comigo.'],c,68,y0+E+c*0.98,0); return p.nome_().grava()
def frase():
    p=PC('C-frase',1080,1350); c=min(cfit('Você atende.',944),262); p.tit('acima',['Você atende.'],c,68,256,0); y0=312; p.vig(y0); p.tit('abaixo',['Eu desenho','e comando','o seu','lançamento.'],c*0.94,68,y0+E+222,c*0.83); return p.nome_().grava()
def reel():
    p=PC('C-reel',1080,1350); c=cfit('O dia que mais vende',944); p.tit('titulo',['O dia que mais vende','não é a abertura.'],c,68,176,c*0.94); y0=round(176+c*0.94+64); p.vig(y0); p.foto('explica',-90,506,1400); return p.nome_().grava()
def divisao():
    p=PC('C-divisao',1080,1350,BRA); y0=560; p.vig(y0); c=268; p.tit('seu',['Seu'],c,68,300,0); p.tit('lista seu',['O conteúdo.','A oferta.','O preço.'],104,500,182,110); p.tit('meu',['Meu'],c,68,y0+E+268,0); p.tit('lista meu',['A pesquisa.','A equipe.','Os números.','O plano B.'],104,500,y0+E+150,110); return p.nome_().grava()
def roque():
    p=PC('C-roque',1080,1350); A=944; Y=1282-A; s,(qx,qy,q),t=simbolo(68,Y,A,BRA); p.svg('simbolo',s); c=124; p.tit('titulo',['Seu nome é o rei.','A torre joga por ele.'],c,68,156,c*0.94)
    cn=cfit('O Estrategista',A-t-56)*0.60; p.tit('nome na torre',['O Estrategista'],cn,68+44,Y+t-40,0,COB); cc=cfit('Seu nome',q-88); p.tit('nome no quadrado',['Seu nome'],cc,qx+44,qy+q/2+cc*0.255,0,COB); return p.grava()
def peca():
    p=PC('C-peca',1080,1350,BRA); y0=1080; p.foto('pe',396,66,1136,clip=f"inset(0 0 {1350-y0-2}px 0)")
    p.tit('titulo',['A peça','que lança,','não a peça','que assiste.'],110,68,150,104); p.svg('viga',f'<rect fill="{COB}" x="0" y="{y0}" width="1080" height="{1350-y0}"/>'); d,cc,b=encaixa('O Estrategista',SGO,944,68,base=y0+192); p.svg('nome na viga',P(BRA,d)); p.tx.append(('O Estrategista',round(cc),[round(v,1) for v in b])); return p.grava()
def miolo():
    p=PC('C-miolo',1080,1350); d,c,b=encaixa('1',SG,136,68,topo=68); p.svg('numeral',P(BRA,d)); p.tx.append(('1',round(c),b)); y0=round(b[3])-1; p.vig(y0); p.tit('titulo',['Abertura'],230,68,y0+E+234,0); p.tit('texto',['Antes de desenhar a oferta,','eu ouço quem comprou','e quem não comprou.'],76,68,y0+E+372,86); return p.nome_().grava()
def avatar():
    p=PC('C-avatar',1080,1080); s,_,_=simbolo(270,270,540,BRA); p.svg('simbolo',s); return p.grava()
def story():
    p=PC('C-story',1080,1920); y0=870; d,c,b=encaixa('2027',SG,944,68,base=y0,track=0.0); p.svg('2027',P(BRA,d)); p.tx.append(('2027',round(c),b)); p.vig(y0-1,torre=False); p.foto('bustos',150,y0+E+80,1080); p.tit('feliz ano novo',['Feliz ano novo.'],72,68,346,70); p.tit('frase',['Que o seu','comece','com plano.'],112,68,y0+E+134,112); return p.nome_().grava()
def cliente():
    p=PC('C-cliente',1080,1350,'#0F5A3F'); F=[('#0F5A3F',BRA,'Dra. Seu Nome',fonte('stixtwotext/STIXTwoText[wght].ttf',wght=600)),('#7C1F2E',BRA,'Dr. Seu Nome',fonte('besley/Besley[wght].ttf',wght=700)),('#D9D6CE','#1D1D1B','Seu Nome Arquitetura',CH5)]; T='Lançamento por O Estrategista'
    for i,(c,f,n,ft) in enumerate(F):
        y=i*450; p.cor(f'campo cliente {i+1}',c,0,y,1080,450); d,cc,b=encaixa(n,ft,944,68,base=y+(216 if i<2 else 196)); p.svg(f'nome cliente {i+1}',P(f,d)); p.tx.append((n,round(cc),b)); p.svg(f'viga {i+1}',viga(y+320,f,e=130,desce=False)); d,_,b=curva(T,SGO,58,68,y+320+77); p.svg(f'nome na viga {i+1}',P(c,d)); p.tx.append((T,58,[round(v,1) for v in b]))
    return p.grava()
def marca():
    p=PC('C-marca',1080,1350); y0=209; A=190; s,_,_=simbolo(68,y0,A,BRA); p.svg('simbolo principal',s); d,c,b=encaixa('O Estrategista',SGO,944-A-46,68+A+46,base=y0+A-26); p.svg('nome',P(BRA,d)); p.tx.append(('O Estrategista',round(c),b))
    p.cor('faixa branca',BRA,0,608,1080,412)
    for i,(cor,cq) in enumerate([(COB,None),(COB,'#0F5A3F'),(COB,'#7C1F2E')]): s,_,_=simbolo(68+i*342,684,260,cor,cq); p.svg(f'simbolo {i+1}',s)
    p.tit('letra',['Viga Condensada'],92,68,1128,0,BRA); p.tit('letra amostra',['Aa Ee Gg Oo Rr 0123456789'],54,68,1204,0,BRA); p.cor('amostra branco',BRA,740,1062,272,220); p.tit('codigos',['F1F2EE'],44,764,1258,0,COB); p.tit('codigo cobalto',['1B37CF'],44,68,1282,0,BRA); return p.grava()
if __name__=='__main__':
    F=sys.argv[1:] or ['feliz','capa','autoridade','frase','reel','divisao','roque','peca','miolo','avatar','story','cliente','marca']; render(*[globals()[f]().nome for f in F])
