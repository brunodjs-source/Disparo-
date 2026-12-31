"""Retoque classico na foto do paleto: o sol direto deixou manchas claras de borda dura na testa, no nariz e na bochecha.
Baixa so o que passa do tom da pele em volta, preservando borda e textura (filtro bilateral separa luz de detalhe). A5-pb.png e a foto mestra."""
import cv2,numpy as np
from gravura3 import poli,CAB4,busto
q=cv2.imread('A4-pb.png',-1); H,W=q.shape[:2]; g=q[...,0].astype(np.float32)/255; a=q[...,3].astype(np.float32)/255
_,_,cab,cara,_=busto(1.0,0,0,W,H); M=cv2.GaussianBlur((cara>0.5).astype(np.float32),(0,0),5)*(a>0.6)
f=g[(cara>0.5)&(a>0.6)]; print('rosto: mediana %.2f p75 %.2f p90 %.2f p99 %.2f'%tuple(np.percentile(f,[50,75,90,99])))
L=g.copy()
for _ in range(3): L=cv2.bilateralFilter(L,d=0,sigmaColor=0.09,sigmaSpace=7)
D=g-L; j=float(np.percentile(f,52)); top=j+0.09*(np.percentile(f,99.5)-j); hi=float(np.percentile(f,99.5)); L2=np.where(L>j,j+(top-j)*(1-np.exp(-(L-j)/(0.55*(hi-j)))),L)
r=np.clip(L2+D*1.0,0,1); G=lambda v,q:cv2.GaussianBlur(v,(0,0),q)
r=np.clip(r+0.75*(G(r,1.6)-G(r,11))+0.45*(G(r,5)-G(r,34)),0,1); r=np.where(r<j,j*(r/j)**1.18,r)   # relevo: olhos, nariz e boca
o=g*(1-M)+r*M
ys,xs=np.where(cab>0.5); oy,ox=ys.min()-40,xs.min()-60; R=np.zeros((H,W),np.uint8); cv2.fillPoly(R,[np.array([(108,318),(134,318),(158,380),(172,440),(176,530),(142,545),(118,470),(106,400)],np.int32)+[ox,oy]],255); R=cv2.GaussianBlur(R.astype(np.float32)/255,(0,0),6)*(a>0.6)
md=cv2.medianBlur((np.clip(o,0,1)*255).astype(np.uint8),51).astype(np.float32)/255; o=o*(1-R)+np.minimum(o,md*0.97+0.10*(o-cv2.GaussianBlur(o,(0,0),6)))*R; q2=q.copy(); q2[...,:3]=(np.clip(o,0,1)*255).astype(np.uint8)[...,None]; cv2.imwrite('A5-pb.png',q2)
from trama import queixo
m=queixo(H,W,1.0,0,0,cab); q3=q2.copy(); q3[...,:3]=np.clip(q3[...,:3]*(1-0.45*m[...,None]),0,255).astype(np.uint8); cv2.imwrite('A5-qx.png',q3)
ys,xs=np.where(cab>0.5); y0,y1,x0,x1=ys.min()-40,ys.max()+60,xs.min()-60,xs.max()+60; b=np.full((y1-y0,x1-x0),0.8,np.float32)
c=lambda v,al:(v[y0:y1,x0:x1]*al[y0:y1,x0:x1]+b*(1-al[y0:y1,x0:x1])); cv2.imwrite('t_c.png',(np.hstack([c(g,a),c(o,a)])*255).astype(np.uint8))
