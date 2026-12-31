"""Foto explicando: ombros e mangas sem calombo, cabelo com contorno firme (1,5 px para dentro, tira o fio claro da borda). Mao, rosto e orelha ficam como na foto."""
import cv2,numpy as np,shutil,os
from scipy.ndimage import gaussian_filter1d
if not os.path.exists('B2-pb_ant7.png'): shutil.copy('B2-pb.png','B2-pb_ant7.png')
from gravura2 import pele_explica
p=cv2.imread('B2-pb_ant7.png',-1); a=p[...,3]; H,W=a.shape; sk=cv2.dilate((cv2.resize(pele_explica(1080),(W,H))>0.5).astype(np.uint8),np.ones((41,41)))
n,l,s,_=cv2.connectedComponentsWithStats((a>127).astype(np.uint8)); f=(l==1+np.argmax(s[1:,4])).astype(np.uint8)
def alisa(k):
    k=k[:,0].astype(float); P=np.vstack([k,k[:1]]); d=np.r_[0,np.cumsum(np.hypot(*np.diff(P,axis=0).T))]; t=np.arange(0,d[-1],1.0); Q=np.c_[np.interp(t,d,P[:,0]),np.interp(t,d,P[:,1])]; g=lambda v: np.c_[gaussian_filter1d(Q[:,0],v,mode='wrap'),gaussian_filter1d(Q[:,1],v,mode='wrap')]
    S1,S2,S3=g(3.5),g(9),g(28); i=np.clip(np.round(Q).astype(int),0,[W-1,H-1]); mao=sk[i[:,1],i[:,0]]>0; y=Q[:,1]; pele=(mao&(y>300))|((y>470)&(y<735)); w=gaussian_filter1d(pele.astype(float),14,mode='wrap')[:,None]; tec=gaussian_filter1d(((y>735)&~pele).astype(float),14,mode='wrap')[:,None]
    N=S1*w+(1-w)*(S3*tec+S2*(1-tec)); b=(y>H-4)|(Q[:,0]<3)|(Q[:,0]>W-4); q=np.where(b,1,np.clip(gaussian_filter1d(b.astype(float),12,mode='wrap')*1.6,0,1))[:,None]; N=N*(1-q)+Q*q
    N[Q[:,0]<3,0]=-30; N[Q[:,0]>W-4,0]=W+30; N[y>H-4,1]=H+30; return N
ks,h=cv2.findContours(f,cv2.RETR_CCOMP,cv2.CHAIN_APPROX_NONE); m=np.zeros((H*3,W*3),np.uint8)
for k,hh in sorted(zip(ks,h[0]),key=lambda v:v[1][3]>=0):
    if len(k)>60: cv2.fillPoly(m,[np.round(alisa(k)*3*16+16).astype(np.int32)],0 if hh[3]>=0 else 255,shift=4)
A=cv2.resize(m,(W,H),interpolation=cv2.INTER_AREA); cab=np.zeros((H,W),np.uint8); cab[:470]=1; E=cv2.resize(cv2.erode(m,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(9,9))),(W,H),interpolation=cv2.INTER_AREA); A=np.where(cab>0,E,A)
ent=((A>8)&(a<200)).astype(np.uint8); g=cv2.inpaint(p[...,0],ent,5,cv2.INPAINT_TELEA); p[...,:3]=g[...,None]; p[...,3]=A; cv2.imwrite('B2-pb.png',p); print('entram %d px, saem %d px'%(ent.sum(),int(((A<=127)&(a>127)).sum())))
