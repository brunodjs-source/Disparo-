"""Contorno refeito a mao na foto da mao no queixo: cabelo do lado direito numa curva so (as letras da parede tinham deixado um degrau), orelha com um volume so,
ombros e mangas sem calombo. O que entra na figura recebe o cabelo ou o tecido vizinho. Roda depois de borda5.py."""
import cv2,numpy as np,shutil,os
from scipy.interpolate import splprep,splev
from scipy.ndimage import gaussian_filter1d
for f in ('B-gray','B-alfa','B-pb'):
    if not os.path.exists(f+'_ant6.png'): shutil.copy(f+'.png',f+'_ant6.png')
X=120; g=cv2.imread('B-gray_ant6.png',0); p=cv2.imread('B-pb_ant6.png',-1); a=p[...,3]; H,W=a.shape
CAB=np.array([(1236,206),(1262,231),(1286,257),(1309,286),(1329,315),(1345,344),(1357,373),(1364,404),(1366,440),(1366,478),(1364.5,516),(1363,552),(1360.5,588),(1357,618),(1354.5,640),(1355,655),(1359.5,667),(1362.5,681),(1361.5,698),(1357,719),(1350,743),(1341,768),(1332,793),(1325.5,814),(1323,829)],float)+[X,0]
tck,_=splprep(CAB.T,s=len(CAB)*0.6); C=np.array(splev(np.linspace(0,1,600),tck)).T
k,_=cv2.findContours((a>127).astype(np.uint8),cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE); k=max(k,key=len)[:,0].astype(float)      # troca o trecho automatico pela curva tracada
i0=np.argmin(((k-C[0])**2).sum(1)); i1=np.argmin(((k-C[-1])**2).sum(1)); n=len(k); k=k[[(i0+j)%n for j in range(n)]]; j1=(i1-i0)%n; P=np.vstack([C,k[j1:]]) if j1<n/2 else np.vstack([k[:j1+1],C[::-1]])
P2=np.vstack([P,P[:1]]); d=np.r_[0,np.cumsum(np.hypot(*np.diff(P2,axis=0).T))]; s=np.arange(0,d[-1],1.0); Q=np.c_[np.interp(s,d,P2[:,0]),np.interp(s,d,P2[:,1])]
S1,S2,S3=[np.c_[gaussian_filter1d(Q[:,0],v,mode='wrap'),gaussian_filter1d(Q[:,1],v,mode='wrap')] for v in (4,9,26)]   # orelha, cabelo, tecido
def sm(x,a_,b_): t=np.clip((x-a_)/(b_-a_),0,1); return t*t*(3-2*t)
tec=sm(Q[:,1],850,905)[:,None]; orl=gaussian_filter1d(((Q[:,1]>560)&(Q[:,1]<=850)).astype(float),12)[:,None]; N=S3*tec+(1-tec)*(S1*orl+S2*(1-orl))
bor=(Q[:,1]>H-4)|(Q[:,0]<3)|(Q[:,0]>W-4); q=np.where(bor,1,np.clip(gaussian_filter1d(bor.astype(float),12)*1.6,0,1))[:,None]; N=N*(1-q)+Q*q
N[Q[:,0]<3,0]=-30; N[Q[:,0]>W-4,0]=W+30; N[Q[:,1]>H-4,1]=H+30                # na beira da foto a mascara passa da borda
m=np.zeros((H*4,W*4),np.uint8); cv2.fillPoly(m,[np.round(N*4*16+24).astype(np.int32)],255,shift=4); A=cv2.resize(m,(W,H),interpolation=cv2.INTER_AREA)
ent=(A>8)&(a<200); L=np.zeros_like(ent); L[306:380,1322+X:1372+X]=g[306:380,1322:1372]>168; ent|=(cv2.dilate(L.astype(np.uint8),np.ones((9,9)))>0)&(A>8); yy,xx=np.nonzero(ent); c=yy<655
def preenche(v):
    o=v.copy(); o[yy[c],xx[c]]=v[yy[c],np.clip(xx[c]-26-((yy[c]*7)%5),0,v.shape[1]-1)]; r=np.zeros(v.shape,np.uint8); r[yy[~c],xx[~c]]=255; return cv2.inpaint(o,r,5,cv2.INPAINT_TELEA)
z=preenche(p[...,0]); p[...,:3]=z[...,None]; p[...,3]=A; cv2.imwrite('B-pb.png',p)
G=np.zeros((H,W),np.uint8); G[:,X:X+g.shape[1]]=g; cv2.imwrite('B-gray.png',preenche(G)[:,X:X+g.shape[1]]); cv2.imwrite('B-alfa.png',A[:,X:X+g.shape[1]]); print('entram %d px; contorno andou em media %.2f px'%(ent.sum(),np.hypot(*(N-Q)[~bor].T).mean()))
