import sys
from peca import *; from marcas import *; from letraO import SGO
from PIL import Image
E=104
def viga(y0,cor,e=E,xf=1080,H=1350,x0=0,desce=True): return f'<path fill="{cor}" d="M{x0} {y0}H{xf}V{H if desce else y0+e}'+(f'H{xf-e}V{y0+e}' if desce else '')+f'H{x0}Z"/>'
def simbolo(x,y,A,cor,cq=None):
    """viga que dobra + quadrado do cliente. A = lado"""
    t=A*0.31; g=A*0.135; q=A-t-g; return f'<path fill="{cor}" d="M{x} {y}h{A}v{A}h{-t}v{-(A-t)}h{-(A-t)}Z"/><rect x="{x}" y="{y+A-q}" width="{q}" height="{q}" fill="{cq or cor}"/>',(x,y+A-q,q),t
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
    def vig(s,y0,**k): s.y0=y0; s.svg('viga',viga(y0,s.f,H=s.H,**k)); return s
    def nome_(s,x=68,cor=None,y0=None,corpo=58): d,c,b=curva('O Estrategista',SGO,corpo,x,(s.y0 if y0 is None else y0)+72*corpo/58); s.svg('nome na viga',P(cor or s.campo,d)); s.tx.append(('O Estrategista',corpo,[round(v,1) for v in b])); return s
def feliz():
    p=PC('C-feliz2027',1080,1350); y0=602; d,c,b=encaixa('2027',SG,944,68,base=y0,track=0.0); p.svg('2027',P(BRA,d)); p.tx.append(('2027',round(c),b)); p.vig(y0-1); sc=0.96; p.img('homem','A4-pb.png',round(704-840*sc),round(y0+38-141*sc),round(2272*sc))
    p.tit('feliz ano novo',['Feliz ano novo.'],66,68,128,70); p.tit('frase',['O ano','é seu.','O plano','é meu.'],104,68,y0+E+124,104); return p.nome_().grava()
def capa():
    p=PC('C-capa',1080,1350); c=cfit('Lançamento',944); p.tit('titulo acima',['Lançamento','é xadrez.'],c,68,262,c*0.86); y0=round(262+c*0.86+70); p.vig(y0); p.tit('titulo abaixo',['A maioria','joga dama.'],c,68,y0+E+236,c*0.86); return p.nome_().grava()
def autoridade():
    p=PC('C-autoridade',1080,1350,BRA); c=cfit('A promessa é sua.',944); p.tit('acima',['A promessa é sua.'],c,68,204,0); y0=262; p.vig(y0); W=1290; p.img('homem','B-pb.png',-130,516,W); p.tit('abaixo',['O plano B é meu.'],c,68,y0+E+176,0); return p.nome_().grava()
def frase():
    p=PC('C-frase',1080,1350); c=min(cfit('Você atende.',944),262); p.tit('acima',['Você atende.'],c,68,256,0); y0=312; p.vig(y0); p.tit('abaixo',['Eu desenho','e comando','o seu','lançamento.'],c*0.94,68,y0+E+222,c*0.83); return p.nome_().grava()
def reel():
    p=PC('C-reel',1080,1350); c=cfit('O dia que mais vende',944); p.tit('acima',['O dia que mais vende'],c,68,180,0); y0=232; p.vig(y0,desce=False); W=1400; p.tit('abaixo',['não é a abertura.'],c,68,y0+E+150,0); p.img('homem','B2-pb.png',-90,506,W); return p.nome_().grava()
def divisao():
    p=PC('C-divisao',1080,1350,BRA); y0=560; p.vig(y0); c=268; p.tit('seu',['Seu'],c,68,300,0); p.tit('lista seu',['A promessa.','A oferta.','O preço.'],104,500,182,110); p.tit('meu',['Meu'],c,68,y0+E+268,0); p.tit('lista meu',['A pesquisa.','A equipe.','Os números.','O plano B.'],104,500,y0+E+150,110); return p.nome_().grava()
def roque():
    p=PC('C-roque',1080,1350); A=944; Y=1282-A; s,(qx,qy,q),t=simbolo(68,Y,A,BRA); p.svg('simbolo',s); c=124; p.tit('titulo',['Seu nome é o rei.','A torre joga por ele.'],c,68,156,c*0.94)
    p.tit('nome na viga',['O Estrategista'],150,68+46,Y+t/2+53,0,COB); cc=cfit('Seu nome',q-92); p.tit('nome no quadrado',['Seu nome'],cc,qx+46,qy+q/2+cc*0.255,0,COB); return p.grava()
def peca():
    p=PC('C-peca',1080,1350,BRA); sc=0.5; W=round(2272*sc); y0=1080; p.img('homem','A4-pb.png',round(500-176*sc),round(66-144*sc),W,clip=f"inset(0 0 {1350-y0-2}px 0)")
    p.tit('titulo',['A peça','que lança,','não a peça','que assiste.'],110,68,150,104); p.svg('viga',f'<rect fill="{COB}" x="0" y="{y0}" width="1080" height="{1350-y0}"/>'); d,cc,b=encaixa('O Estrategista',SGO,944,68,base=y0+192); p.svg('nome na viga',P(BRA,d)); p.tx.append(('O Estrategista',round(cc),[round(v,1) for v in b])); return p.grava()
def miolo():
    p=PC('C-miolo',1080,1350); d,c,b=encaixa('1',SG,136,68,topo=68); p.svg('numeral',P(BRA,d)); p.tx.append(('1',round(c),b)); y0=round(b[3])-1; p.vig(y0); p.tit('titulo',['Abertura'],230,68,y0+E+234,0); p.tit('texto',['Antes de desenhar a oferta,','eu ouço quem comprou','e quem não comprou.'],76,68,y0+E+372,86); return p.nome_().grava()
def avatar():
    p=PC('C-avatar',1080,1080); s,_,_=simbolo(270,270,540,BRA); p.svg('simbolo',s); return p.grava()
def story():
    p=PC('C-story',1080,1920); y0=870; d,c,b=encaixa('2027',SG,944,68,base=y0,track=0.0); p.svg('2027',P(BRA,d)); p.tx.append(('2027',round(c),b)); p.vig(y0-1); sc=1.18; p.img('homem','A4-pb.png',round(706-840*sc),round(y0+40-141*sc),round(2272*sc)); p.tit('feliz ano novo',['Feliz ano novo.'],72,68,346,70); p.tit('frase',['O ano','é seu.','O plano','é meu.'],112,68,y0+E+134,112); return p.nome_().grava()
def cliente():
    p=PC('C-cliente',1080,1350,'#0F5A3F'); F=[('#0F5A3F',BRA,'Dra. Seu Nome',fonte('stixtwotext/STIXTwoText[wght].ttf',wght=600)),('#7C1F2E',BRA,'Dr. Seu Nome',B7),('#D9D6CE','#1D1D1B','Seu Nome Arquitetura',CH5)]
    for i,(c,f,n,ft) in enumerate(F):
        y=i*434; hv=E if i<2 else 1350-(y+330); p.cor(f'campo cliente {i+1}',c,0,y,1080,330); d,cc,b=encaixa(n,ft,944,68,base=y+(222 if i<2 else 200)); p.svg(f'nome cliente {i+1}',P(f,d)); p.tx.append((n,round(cc),b)); p.svg(f'viga {i+1}',f'<rect fill="{f}" x="0" y="{y+330}" width="1080" height="{hv}"/>'); d,_,b=curva('No comando: O Estrategista',SGO,58,68,y+330+72); p.svg(f'nome na viga {i+1}',P(c,d)); p.tx.append(('No comando: O Estrategista',58,[round(v,1) for v in b]))
    return p.grava()
def marca():
    p=PC('C-marca',1080,1350); y0=236; p.svg('viga',f'<path fill="{BRA}" d="M0 {y0}H1012V{y0+304}H{1012-190}V{y0+190}H0Z"/>'); d,c,b=encaixa('O Estrategista',SGO,690,68,base=y0+139); p.svg('nome na viga',P(COB,d)); p.tx.append(('O Estrategista',round(c),b))
    p.cor('faixa branca',BRA,0,608,1080,412)
    for i,(cor,cq) in enumerate([(COB,None),(COB,'#0F5A3F'),(COB,'#7C1F2E')]): s,_,_=simbolo(68+i*342,684,260,cor,cq); p.svg(f'simbolo {i+1}',s)
    p.tit('letra',['Viga Condensada'],92,68,1128,0,BRA); p.tit('letra amostra',['Aa Ee Gg Oo Rr 0123456789'],54,68,1204,0,BRA); p.cor('amostra branco',BRA,740,1062,272,110); p.cor('amostra preto',NEG,740,1172,272,110); p.tit('codigos',['F1F2EE'],44,764,1150,0,COB); p.tit('codigo preto',['121317'],44,764,1260,0,BRA); p.tit('codigo cobalto',['1B37CF'],44,68,1282,0,BRA); return p.grava()
if __name__=='__main__':
    F=sys.argv[1:] or ['feliz','capa','autoridade','frase','reel','divisao','roque','peca','miolo','avatar','story','cliente','marca']; render(*[globals()[f]().nome for f in F])
