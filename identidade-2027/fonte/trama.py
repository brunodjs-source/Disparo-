"""A figura e impressa so com linha. A linha acompanha o volume (vol, sv), a espessura faz o claro e o escuro, e a roupa leva a linha na direcao cruzada, como faz o gravador.
O papel (osso) vai por baixo da figura, entao ela atravessa a divisao sem emenda: so o fundo inverte."""
import cv2,numpy as np,sys,time
from concurrent.futures import ProcessPoolExecutor
PET,OSSO='#12303A','#E5E8E2'; ANG=np.deg2rad(-34)
CUR=[(0,0.0),(0.05,0.045),(0.25,0.245),(0.5,0.50),(0.75,0.765),(0.9,0.925),(1,1.0)]
def nblur(x,A,s): return cv2.GaussianBlur(x*A,(0,0),s)/np.maximum(cv2.GaussianBlur(A,(0,0),s),1e-3)
def png(c,cor,arq): b=[int(cor[i:i+2],16) for i in (5,3,1)]; cv2.imwrite(arq,np.dstack([np.full(c.shape,v) for v in b]+[np.clip(c,0,1)*255]).astype(np.uint8))
def solta(a): n,l,s,_=cv2.connectedComponentsWithStats((a>0.5).astype(np.uint8)); m=(l==1+np.argmax(s[1:,4])); return a*cv2.dilate(m.astype(np.uint8),np.ones((3,3),np.uint8))
def linha(t,a,lam=5.0,vol=44,cont=0.9,ss=4,nit=0.55,cur=CUR,ang=ANG,borda=None,sv=5.5,sup=None):
    """t tom 0..1 (claro=1), a alfa. vol = quanto a linha se curva com a luz; sv = suavidade dessa curva. sup = de onde o tom pode vir (o claro da camisa nao vaza para o paleto). devolve cobertura de tinta"""
    sup=a if sup is None else a*sup; h,w=t.shape; S=(w*ss,h*ss); up=lambda q: cv2.resize(q.astype(np.float32),S,interpolation=cv2.INTER_CUBIC)
    q=np.clip(t+nit*(nblur(t,sup,lam*0.17)-nblur(t,sup,lam*1.35)),0,1); T=up(nblur(q,sup,lam*0.13)); A=up(a); yy,xx=np.mgrid[0:S[1],0:S[0]].astype(np.float32)/ss
    v=nblur(t,sup,lam*sv); v-=np.median(v[sup>0.5]); cov=np.interp(1-T,*zip(*cur)).astype(np.float32); p=0.5+0.5*np.cos(2*np.pi*(yy*np.cos(ang)+xx*np.sin(ang)-vol*up(v))/lam)
    ink=(p>=0.5+0.5*np.cos(np.pi*np.clip(cov,0,1)))&(A>0.5)&(cov>0.03)
    if cont:
        er=cv2.erode((A>0.5).astype(np.uint8),cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(int(2*cont*ss)|1,)*2)); ink|=(A>0.5)&(er==0)&(yy<h-1)&(xx>1)&(xx<w-1)
    return cv2.resize(ink.astype(np.float32),(w,h),interpolation=cv2.INTER_AREA)
def salva(tag,t,a,rec=None,R=None,**k):
    """R = mascara da roupa (0..1): ali a linha vira 90 graus e abre um pouco"""
    if rec: x0,y0,x1,y1=rec; t,a=t[y0:y1,x0:x1],a[y0:y1,x0:x1]; R=None if R is None else R[y0:y1,x0:x1]
    a=solta(a)
    if R is not None and R.max()>0.5:
        h,w=t.shape; m=cv2.resize((cv2.resize(R,(w*4,h*4),interpolation=cv2.INTER_CUBIC)>0.5).astype(np.float32),(w,h),interpolation=cv2.INTER_AREA); f=lambda q: np.clip(q,0.002,1)
        c=linha(t,a,sup=f(1-m),**k)*(1-m)+m*linha(t,a,sup=f(m),**{**k,'ang':ANG+np.pi/2,'lam':k.get('lam',5.0)*1.12,'vol':k.get('vol',44)*0.77})
    else: c=linha(t,a,**k)
    png((a>0.5).astype(np.float32),OSSO,f'gr/l-{tag}-papel.png'); png(c,PET,f'gr/l-{tag}.png'); cv2.imwrite(f'gr/l-{tag}-tom.png',(np.clip(t*a+(1-a),0,1)*255).astype(np.uint8)); return tag,t.shape
# ---- foto do paleto
def queixo(H,W,esc,x0,y0,cab,alc=95.0):
    from gravura3 import V
    yy,xx=np.mgrid[0:H,0:W].astype(np.float32); J=np.array([(327,372),(338,405),(362,438),(400,464),(445,476),(490,466),(520,440),(538,408),(546,380)],float); jx=(V(0,0)[0]+J[:,0]/0.9-x0)*esc; jy=(V(0,0)[1]+J[:,1]/0.9-y0)*esc
    d=(yy-np.interp(xx[0],jx,jy)[None,:])/esc*0.9; q=np.clip(d/7,0,1)*np.exp(-np.clip(d,0,None)/alc); return cv2.GaussianBlur((q*cab).astype(np.float32),(0,0),2.2*esc/1.25)
def paleto(tag,esc,x0,y0,W,H,lam=5.0,alvo=0.56,**k):
    from gravura3 import busto,tons
    g,a,cab,cara,_=busto(esc,x0,y0,W,H); t=tons(g,a,cab,cara,alvo=alvo); t=t*(1-0.60*queixo(H,W,esc,x0,y0,cab)); t=np.where(t>0.74,0.74+(t-0.74)*0.42,t).astype(np.float32)   # nenhum claro fica sem linha
    return salva(tag,t,a,rec=(0,0,W,H),lam=lam,R=(1-cab).astype(np.float32),**k)
# ---- foto da mao no queixo e foto explicando
def pensa(tag,W,lam,rec=None,**k):
    from gravura2 import retratoB; t,a,_,_=retratoB(W); R=cv2.resize(cv2.imread('B-roupa.png',0),(W,t.shape[0]),interpolation=cv2.INTER_AREA).astype(np.float32)/255; return salva(tag,t,a,rec=rec,lam=lam,R=R,**k)
def explica(tag,W,lam,**k):
    from gravura2 import tom,pele_explica
    from grao import pele_igual
    q=cv2.imread('B2-pb.png',-1); H=round(1700*W/2160); r=lambda v: cv2.resize(v,(W,H),interpolation=cv2.INTER_AREA).astype(np.float32)/255; a=r(q[...,3]); M=pele_explica(W); g=r(q[...,0])
    R=((cv2.GaussianBlur(g,(0,0),W/540)<0.42)&(cv2.dilate(M,np.ones((3,3)))<0.5)&(np.mgrid[0:H,0:W][0]>735*W/2160)).astype(np.uint8); n_=round(W/60)|1; K=cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(n_,n_)); R=cv2.morphologyEx(cv2.morphologyEx(R,cv2.MORPH_CLOSE,K),cv2.MORPH_OPEN,K); n,l,st,_=cv2.connectedComponentsWithStats(R); R=np.isin(l,[i for i in range(1,n) if st[i,4]>W*W*0.004]).astype(np.float32); R[M>0.5]=0; R=cv2.GaussianBlur(R,(0,0),1.5)
    return salva(tag,pele_igual(tom(g,a),a,M,0.55),a,lam=lam,R=R,**k)
T=dict(aut=lambda:paleto('aut',1.25,268,132,1080,930,4.8,alvo=0.53,nit=0.95,cont=1.3),base=lambda:pensa('base',1380,5.0),pensa=lambda:pensa('pensa',1560,5.4),explica=lambda:explica('explica',1340,5.0),
    rosto=lambda:pensa('rosto',1890,8.4,(396,7,1476,1087),vol=75),olhos=lambda:pensa('olhos',3900,9.6,(1385,903,2465,1663),vol=84,cont=0))
def roda(n): t0=time.time(); return (*T[n](),'%.0fs'%(time.time()-t0))
if __name__=='__main__':
    with ProcessPoolExecutor(4) as e:
        for r in e.map(roda,sys.argv[1:] or list(T)): print(*r,flush=True)
