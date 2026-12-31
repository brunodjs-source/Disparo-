"""Foto do paleto: canto do maxilar arredondado como no rosto, ombros e mangas sem dente. Orelha e maos ficam como na foto. Roda depois de pele.py."""
import cv2,numpy as np,shutil,os
from scipy.ndimage import gaussian_filter1d
if not os.path.exists('A5-pb_ant8.png'): shutil.copy('A5-pb.png','A5-pb_ant8.png')
p=cv2.imread('A5-pb_ant8.png',-1); a=p[...,3].copy(); H,W=a.shape
n,l,s,_=cv2.connectedComponentsWithStats((a>127).astype(np.uint8)); f=(l==1+np.argmax(s[1:,4])).astype(np.uint8)
def alisa(k):
    k=k[:,0].astype(float); P=np.vstack([k,k[:1]]); d=np.r_[0,np.cumsum(np.hypot(*np.diff(P,axis=0).T))]; t=np.arange(0,d[-1],1.0); Q=np.c_[np.interp(t,d,P[:,0]),np.interp(t,d,P[:,1])]; g=lambda v: np.c_[gaussian_filter1d(Q[:,0],v,mode='wrap'),gaussian_filter1d(Q[:,1],v,mode='wrap')]
    x,y=Q.T; S=[g(3),g(7),g(13),g(20)]; mao=((x>540)&(x<830)&(y>1160)&(y<1500))|((x>1010)&(x<1215)&(y>1225)&(y<1500)); orl=(y>385)&(y<515); quei=(y>=515)&(y<596); cab=y<=385
    cl=np.where(mao|orl,0,np.where(cab,1,np.where(quei,2,3))); w=[gaussian_filter1d((cl==i).astype(float),9,mode='wrap')[:,None] for i in range(4)]; N=sum(q*v for q,v in zip(w,S))/sum(w); b=(y>H-4)|(x<3)|(x>W-4); q=np.where(b,1,np.clip(gaussian_filter1d(b.astype(float),12,mode='wrap')*1.6,0,1))[:,None]; N=N*(1-q)+Q*q; N[y>H-4,1]=H+30; return N
ks,h=cv2.findContours(f,cv2.RETR_CCOMP,cv2.CHAIN_APPROX_NONE); m=np.zeros((H*3,W*3),np.uint8)
for k,hh in sorted(zip(ks,h[0]),key=lambda v:v[1][3]>=0):
    if len(k)>60: cv2.fillPoly(m,[np.round(alisa(k)*3*16+16).astype(np.int32)],0 if hh[3]>=0 else 255,shift=4)
A=cv2.resize(m,(W,H),interpolation=cv2.INTER_AREA); ent=((A>8)&(a<200)).astype(np.uint8); g=cv2.inpaint(p[...,0],ent,5,cv2.INPAINT_TELEA); p[...,:3]=g[...,None]; p[...,3]=A; cv2.imwrite('A5-pb.png',p); print('entram %d px, saem %d px'%(ent.sum(),int(((A<=127)&(a>127)).sum())))
