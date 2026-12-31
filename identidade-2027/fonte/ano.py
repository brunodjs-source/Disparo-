import sys
from peca import *; from marcas import *
from letraO import SGO
def A(gerar=True,lam=6.4):
    W=1380; tag='_a'
    if gerar:
        import m2; m2.TI,m2.PA=PET,OSSO; m2.gera(W,lam,tag,lamP=4.8,tr=1.1)
    p=Peca('A-feliz2027',1080,1350,OSSO); S=405; fx=S-round(647*W/1300); fy=1350-round(1672*W/2040)+74
    d,c,b=encaixa('2027',LC,944,68,topo=66,track=0.004); print('A numero',c,b)
    p.cor('papel osso',OSSO); p.cor('campo petroleo',PET,0,0,S)
    dr,es=f'inset(0 0 0 {S}px)',f'inset(0 {1080-S}px 0 0)'
    p.svg('2027 tinta',P(PET,d),dr); p.svg('2027 papel',P(OSSO,d),es)
    p.img('retrato fundo claro',f'm2_fpos{tag}.png',fx,fy,W,dr); p.img('retrato gravura positiva',f'm2_pos{tag}.png',fx,fy,W,dr)
    p.img('retrato fundo escuro',f'm2_fneg{tag}.png',fx,fy,W,es); p.img('retrato gravura negativa',f'm2_neg{tag}.png',fx,fy,W,es)
    p.txt('texto',['Feliz ano novo.','Que o seu nome','só assine o que','tem plano.'],STX,42,676,588,50,PET)
    s,c,b=assinA(PET,676,836,336,3,18); p.svg('assinatura',s); p.tx.append(('O Estrategista',round(c),b)); return p.grava()
def B():
    p=Peca('B-feliz2027',1080,1350,AMA); p.cor('papel amarelo',AMA); L=212; W=944-L-54
    d1,c,b1=encaixa('20',B9,W,68,topo=68,track=-0.02); d2,c2,b2=encaixa('27',B9,W,68,topo=b1[3]+46,track=-0.02); print('B numero',c,c2,b2)
    p.svg('2027',P(TINTA,d1)+P(TINTA,d2)); p.svg('exclamacao torre',P(TINTA,excl(1012-L,68,b2[3]-68,L,'b')))
    y=b2[3]+112; p.txt('texto',['No xadrez, este sinal','marca o lance bem jogado.','Feliz ano novo.'],STX,56,66,y,66,TINTA)
    s,b=assinB(TINTA,68,1282,40); p.svg('assinatura',s); p.tx.append(('O Estrategista',40,b)); return p.grava()
def C():
    p=Peca('C-feliz2027',1080,1350,COB); p.cor('campo cobalto',COB); y0=602; e=104
    d,c,b=encaixa('2027',SG,944,68,base=y0,track=0.0); print('C numero',c,b)
    p.svg('2027',P(BRA,d)); p.svg('viga',f'<path fill="{BRA}" d="M0 {y0-1}H1080V1350H{1080-e}V{y0+e}H0Z"/>')
    sc=0.96; p.img('homem',"A4-pb.png",round(704-840*sc),round(y0+38-141*sc),round(2272*sc))
    p.txt('feliz ano novo',['Feliz ano novo.'],SGO,66,68,128,70,BRA)
    p.txt('frase',['O ano','é seu.','O plano','é meu.'],SGO,104,66,y0+e+124,104,BRA)
    dd,cc,bb=curva('O Estrategista',SGO,58,68,y0+72); p.svg('assinatura na viga',P(COB,dd)); p.tx.append(('O Estrategista',58,bb)); return p.grava()
if __name__=='__main__':
    q=sys.argv[1:] or ['A','B','C']; n=[globals()[k]().nome for k in q]; render(*n)
