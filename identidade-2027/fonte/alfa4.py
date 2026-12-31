"""Fecha o dente do recorte abaixo da orelha esquerda na foto do paleto (falha da mascara, nao da foto)."""
import cv2,numpy as np
for n in ('A4-pb','A4-cor'):
    q=cv2.imread(n+'_ant.png',-1); a=q[...,3]; x0,y0,x1,y1=600,430,760,566; r=a[y0:y1,x0:x1]; k=cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(61,61)); P=80; b=cv2.copyMakeBorder(a[y0-P:y1+P,x0-P:x1+P],0,0,0,0,cv2.BORDER_REPLICATE); f=cv2.morphologyEx(b,cv2.MORPH_CLOSE,k)[P:-P,P:-P]
    yy,xx=np.mgrid[0:y1-y0,0:x1-x0]; peso=np.clip(np.minimum.reduce([xx,yy,x1-x0-1-xx,y1-y0-1-yy])/14.0,0,1); novo=np.maximum(r,(f*peso+r*(1-peso)).astype(np.uint8)); add=(novo.astype(int)-r)>25; print(n,'px novos',int(add.sum()))
    m=np.zeros_like(a); m[y0:y1,x0:x1][add]=255; m=cv2.dilate(m,np.ones((7,7),np.uint8)); cor=q[...,:3].copy(); s=(a>200).astype(np.float32); 
    num=[cv2.GaussianBlur(cor[...,i].astype(np.float32)*s,(0,0),9) for i in range(3)]; den=np.maximum(cv2.GaussianBlur(s,(0,0),9),1e-3)
    for i in range(3): cor[...,i]=np.where(m>0,np.clip(num[i]/den,0,255),cor[...,i])
    a2=a.copy(); a2[y0:y1,x0:x1]=novo; cv2.imwrite(n+'.png',np.dstack([cor,a2]))
