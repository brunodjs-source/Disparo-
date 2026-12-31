"""Grao: a foto e impressa com uma tinta so (cobalto) em trama de grao, como risografia. Unifica luz e contraste de fotos diferentes."""
import cv2,numpy as np,sys,time
from concurrent.futures import ProcessPoolExecutor
COB,BRA='#1B37CF','#F1F2EE'
def nblur(x,A,s): return cv2.GaussianBlur(x*A,(0,0),s)/np.maximum(cv2.GaussianBlur(A,(0,0),s),1e-3)
def png(c,cor,arq): b=[int(cor[i:i+2],16) for i in (5,3,1)]; cv2.imwrite(arq,np.dstack([np.full(c.shape,v) for v in b]+[np.clip(c,0,1)*255]).astype(np.uint8))
def ruido(h,w,s1,seed=7):
    r=np.random.default_rng(seed).standard_normal((h,w)).astype(np.float32); f=cv2.GaussianBlur(r,(0,0),s1)-cv2.GaussianBlur(r,(0,0),s1*1.9); o=np.argsort(f.ravel()[::7]); q=np.sort(f.ravel()[::7]); return np.interp(f,q,np.linspace(0,1,q.size)).astype(np.float32)
def grao(t,a,ss=3,g=0.95,cur=((0,0.0),(0.06,0.02),(0.3,0.30),(0.6,0.64),(0.85,0.93),(1,1.0)),nit=0.8):
    """t tom 0..1. g = tamanho do grao em px finais"""
    h,w=t.shape; S=(w*ss,h*ss); q=np.clip(t+nit*(nblur(t,a,1.0)-nblur(t,a,5.0))+0.25*(nblur(t,a,3)-nblur(t,a,22)),0,1); T=cv2.resize(q,S,interpolation=cv2.INTER_CUBIC); A=cv2.resize(a,S,interpolation=cv2.INTER_CUBIC); d=np.interp(1-T,*zip(*cur)); n=ruido(h*ss,w*ss,g*ss); ink=(d>0.02+0.96*n)&(A>0.5); return cv2.resize(ink.astype(np.float32),(w,h),interpolation=cv2.INTER_AREA)
def solta(a): n,l,s,_=cv2.connectedComponentsWithStats((a>0.5).astype(np.uint8)); m=(l==1+np.argmax(s[1:,4])); return a*cv2.dilate(m.astype(np.uint8),np.ones((3,3),np.uint8))
from meiotom import borda
def salva(tag,t,a,**k): a=solta(a); t=borda(t,a,r=9,k=0.50); png((a>0.5).astype(np.float32),BRA,f'gr/g-{tag}-papel.png'); png(grao(t,a,**k),COB,f'gr/g-{tag}.png'); return tag,t.shape
def nivel(g,a,alvo,cara=None,p=(1.0,99.0)):
    q=g[a>0.6]; lo,hi=np.percentile(q,p); v=np.clip((g-lo)/(hi-lo),0,1); m=np.median(v[(cara>0.5)&(a>0.6)]) if cara is not None else np.median(v[a>0.6]); return v**(np.log(alvo)/np.log(max(m,1e-3)))
def le(arq,W,rec=None):
    q=cv2.imread(arq,-1); 
    if rec: x0,y0,x1,y1=rec; q=q[y0:y1,x0:x1]
    H=round(q.shape[0]*W/q.shape[1]); it=cv2.INTER_AREA if W<q.shape[1] else cv2.INTER_CUBIC; r=lambda v: np.clip(cv2.resize(v,(W,H),interpolation=it).astype(np.float32)/255,0,1); return r(cv2.cvtColor(q[...,:3],cv2.COLOR_BGR2GRAY)),r(q[...,3])
def pensa(W,tag='pensa',**k):
    from gravura2 import retratoB; t,a,_,_=retratoB(W,alvo=0.62); return salva(tag,t,a,**k)
def explica(W,tag='explica',**k): g,a=le('B2-pb.png',W); return salva(tag,nivel(g,a,0.40),a,**k)
def paleto(tag,esc,x0,y0,W,H,alvo=0.545,**k):
    from gravura3 import busto,tons
    from trama import queixo
    g,a,cab,cara,_=busto(esc,x0,y0,W,H); t=tons(g,a,cab,cara,alvo=alvo); 
    if tag=='pe': a=a.copy(); a[762:850,546:576]=0   # fiapo do paleto
    s=nblur(t,a,26*esc); t=np.where(cab>0.5,np.clip(t-0.45*(s-0.55)*(s>0.55),0,1),t); u=np.interp(t,[0,0.62,0.80,1],[0,0.62,0.735,0.84]).astype(np.float32); M=cv2.GaussianBlur((cara>0.5).astype(np.float32),(0,0),6*esc); t=t*(1-M)+u*M; t=t*(1-0.50*queixo(H,W,esc,x0,y0,cab)); return salva(tag,t,a,**k)
T=dict(pensa=lambda:pensa(1290),explica=lambda:explica(1400),busto=lambda:paleto('busto',1.0,300,120,1080,1010),pe=lambda:paleto('pe',0.5,0,120,1136,1290),pensas=lambda:pensa(1500,'pensas'),bustos=lambda:paleto('bustos',1.18,330,120,1080,1100))
def roda(n): return T[n]()
if __name__=='__main__':
    with ProcessPoolExecutor(4) as e:
        for r in e.map(roda,sys.argv[1:] or list(T)): print(*r,flush=True)
