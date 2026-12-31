import cv2,numpy as np
from tipo import *
from gravura2 import retratoB,gravar
TI='#0F2E38'; PA='#DCE6E0'
BES=fonte('besley/Besley[wght].ttf',wght=800); STX=fonte('stixtwotext/STIXTwoText[wght].ttf',wght=600)
def png(c,cor,arq):
    r,g,b=[int(cor[i:i+2],16) for i in (1,3,5)]; cv2.imwrite(arq,np.dstack([np.full(c.shape,b),np.full(c.shape,g),np.full(c.shape,r),(c*255)]).astype(np.uint8))
def limpa(a):
    n,l,s,_=cv2.connectedComponentsWithStats((a>0.5).astype(np.uint8)); m=(l==1+np.argmax(s[1:,4])); return a*cv2.dilate(m.astype(np.uint8),np.ones((3,3),np.uint8))
def gera(W,lam=5.9,tag='',lamP=None,tr=1.5):
    t,a,p,ex=retratoB(W); a=limpa(a)
    png((a>0.5).astype(np.float32),PA,f'm2_fpos{tag}.png'); png((a>0.5).astype(np.float32),TI,f'm2_fneg{tag}.png')
    png(gravar(t,a,p,lam=lam,lamP=lamP,cont=1.0,traco=tr,**ex),TI,f'm2_pos{tag}.png'); ex2={**ex,'cab':None,'cen':None}
    png(gravar(t,a,p,lam=lam,lamP=lamP,negativo=True,traco=tr*0.9,curva=[(0,0.03),(0.15,0.08),(0.35,0.26),(0.55,0.48),(0.75,0.70),(0.9,0.86),(1,0.97)],**ex2),PA,f'm2_neg{tag}.png')
CSS='<!doctype html><meta charset=utf8><style>*{margin:0}body{width:%dpx;height:%dpx;background:%s;position:relative;overflow:hidden}img,svg,div{position:absolute;left:0;top:0}</style>'
def dividido(W0,H0,split,retr,conteudo):
    """conteudo(cor)->svg interno. Lado esquerdo tinta, lado direito papel; tudo inverte ao cruzar."""
    x,y,w,tag=retr; o=CSS%(W0,H0,PA)
    for lado,(bg,cor,arq,clip) in dict(d=(PA,TI,f'm2_pos{tag}.png',f'inset(0 0 0 {split}px)'),e=(TI,PA,f'm2_neg{tag}.png',f'inset(0 {W0-split}px 0 0)')).items():
        o+=f'<div style="width:{W0}px;height:{H0}px;background:{bg};clip-path:{clip}"><svg width="{W0}" height="{H0}">{conteudo(cor)}</svg><img src="{arq.replace('m2_','m2_f')}" style="left:{x}px;top:{y}px;width:{w}px"><img src="{arq}" style="left:{x}px;top:{y}px;width:{w}px"></div>'
    return o
def marca(cor,x,base,corpo,t=None):
    """assinatura: O Estrategista em Besley, pares ajustados a mao"""
    return f'<path fill="{cor}" d="{curva("O Estrategista",BES,corpo,x,base,-0.012,{0:-0.02,2:-0.004,5:-0.006})[0]}"/>'
def ano():
    W0,H0,S=1080,1350,405; w=1380; fx=S-round(647*w/1300); h=round(1672*w/2040); fy=H0-h+2
    d,c,bb=encaixa('2027',BES,944,68,topo=60,track=-0.02); print('2027 corpo %.0f altura %.0f'%(c,bb[3]-bb[1]),'retrato',fx,fy,fx+w)
    def T(cor):
        s=f'<path fill="{cor}" d="{d}"/>'
        for i,l in enumerate(['Feliz ano novo.','Um nome vale','o que está assinado','embaixo.']): s+=f'<path fill="{cor}" d="{curva(l,STX,38,675,464+i*47)[0]}"/>'
        L=curva("O Estrategista",BES,1000,0,0,-0.012,{0:-0.02,2:-0.004,5:-0.006}); q=1000*337/(L[2][2]-L[2][0]); 
        s+=f'<rect x="675" y="736" width="337" height="2.5" fill="{cor}"/>'+marca(cor,675-L[2][0]*q/1000,718,q)
        return s
    return dividido(W0,H0,S,(fx,fy,w,''),T)
if __name__=='__main__':
    gera(1380); open('m2_ano.html','w').write(ano())
