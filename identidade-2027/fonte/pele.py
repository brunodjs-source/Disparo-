"""Retoque classico na foto do paleto. O sol direto deixou manchas claras de borda dura na testa, no nariz, na bochecha e um risco na lateral do rosto.
Cada mancha recebe o tom da pele vizinha (membrana), a textura original volta por cima e uma parte do brilho fica, ja sem borda. A5-pb.png e a foto mestra."""
import cv2,numpy as np
from gravura3 import busto
q=cv2.imread('A4-pb.png',-1); H,W=q.shape[:2]; g=q[...,0].astype(np.float32)/255; a=q[...,3].astype(np.float32)/255
_,_,cab,cara,_=busto(1.0,0,0,W,H); G=lambda v,s: cv2.GaussianBlur(v,(0,0),s); nb=lambda v,w,s: G(v*w,s)/np.maximum(G(w,s),1e-4)
Y0,Y1,X0,X1=134,610,606,1050; e=1.689; gc,ac=g[Y0:Y1,X0:X1].copy(),a[Y0:Y1,X0:X1]; h,w=gc.shape
def pol(P): m=np.zeros((h,w),np.uint8); cv2.fillPoly(m,[np.round(np.array(P)/e).astype(np.int32)],1); return m
# mascaras desenhadas a mao sobre a foto (testa, nariz, bochecha, queixo, risco da lateral)
TESTA=pol([(368,340),(396,292),(428,240),(466,203),(520,196),(562,221),(596,268),(606,330),(602,380),(560,356),(500,349),(440,354),(388,356)])
NARIZ=pol([(346,560),(388,478),(420,442),(448,458),(480,503),(500,546),(490,560),(440,545),(400,552),(352,566)])
BOCH=pol([(514,566),(548,498),(582,460),(620,462),(628,560),(604,596),(552,590)]); QUEIXO=pol([(428,742),(474,742),(478,794),(428,794)])
LADO=pol([(150,372),(178,372),(196,440),(206,520),(210,600),(228,690),(222,742),(196,730),(176,640),(160,520),(148,430)])
pele=(G(gc,2.5)>0.34)&(ac>0.6); tudo=np.zeros_like(TESTA); o=gc.copy()
for m0,vol,s in ((TESTA,.22,13),(NARIZ,.42,6),(BOCH,.20,9),(QUEIXO,.15,6),(LADO,.0,6)):
    m=cv2.dilate(m0,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(7,7)))>0; tudo|=m.astype(np.uint8)
    fora=(pele&~m).astype(np.float32); u=nb(o,fora,22); lim=nb(o,fora,4); k=G(fora,4)>0.02; u=np.where(m,u,np.where(k,lim,u))
    zona=cv2.dilate(m.astype(np.uint8),np.ones((3,3)))>0; fixo=(~m)&pele   # membrana: so a pele em volta puxa o tom; cabelo e sombra nao entram
    v=np.where(fixo,lim,u)
    for _ in range(1400):
        z=cv2.blur(v,(3,3)); v=np.where(m,z,v)
    luz=G(np.clip(nb(gc,m.astype(np.float32),2.5)-v,0,.35)*m,s)*vol; D=gc-nb(gc,m.astype(np.float32),2.0); D=np.clip(D,-.045,.045)*G(cv2.erode(m.astype(np.uint8),np.ones((5,5))).astype(np.float32),1.5)
    f=G(m.astype(np.float32),2.2); o=o*(1-f)+(v+luz+D)*f
n=g.copy(); n[Y0:Y1,X0:X1]=o
M=G((cara>0.5).astype(np.float32),5)*(a>0.6); f=n[(cara>0.5)&(a>0.6)]; j=float(np.percentile(f,52)); print('rosto: p5 %.2f mediana %.2f p90 %.2f p99 %.2f'%tuple(np.percentile(f,[5,50,90,99])))
r=np.clip(n+0.62*(G(n,1.6)-G(n,11))+0.55*(G(n,6)-G(n,36)),0,1); r=np.where(r<j,j*(r/j)**1.16,r)   # relevo: olhos, nariz e boca
o=n*(1-M)+r*M; q2=q.copy(); q2[...,:3]=(np.clip(o,0,1)*255).astype(np.uint8)[...,None]; ant=cv2.imread('A5-pb.png',-1)[...,0].astype(np.float32)/255; cv2.imwrite('A5-pb.png',q2)
from trama import queixo
m=queixo(H,W,1.0,0,0,cab); q3=q2.copy(); q3[...,:3]=np.clip(q3[...,:3]*(1-0.45*m[...,None]),0,255).astype(np.uint8); cv2.imwrite('A5-qx.png',q3)
c=lambda v: np.where(ac>0.5,v[Y0:Y1,X0:X1],0.88); F=np.hstack([c(g),c(ant),c(n),c(o)]); cv2.imwrite('t_c.png',(np.clip(cv2.resize(F,None,fx=1.2,fy=1.2,interpolation=cv2.INTER_CUBIC),0,1)*255).astype(np.uint8))
