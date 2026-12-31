"""Gera as gravuras do modelo A em paralelo. Tudo sai das fotos reais (B pensa, B2 explica, A tronco) e da torre calculada."""
import cv2,numpy as np,sys,time
from concurrent.futures import ProcessPoolExecutor
from gravura2 import *
PET,OSSO='#12303A','#E5E8E2'
CN=[(0,0.03),(0.15,0.08),(0.35,0.26),(0.55,0.48),(0.75,0.70),(0.9,0.86),(1,0.97)]
def png(c,cor,arq): b=[int(cor[i:i+2],16) for i in (5,3,1)]; cv2.imwrite(arq,np.dstack([np.full(c.shape,v) for v in b]+[np.clip(c,0,1)*255]).astype(np.uint8))
def solta(a): n,l,s,_=cv2.connectedComponentsWithStats((a>0.5).astype(np.uint8)); m=(l==1+np.argmax(s[1:,4])); return a*cv2.dilate(m.astype(np.uint8),np.ones((3,3),np.uint8))
def par(tag,t,a,p,ex,lam,lamP,tr=1.1,vol=22,vb=4.0,rec=None):
    if rec: x0,y0,x1,y1=rec; f=lambda q: None if q is None else q[y0:y1,x0:x1]; t,a,p=f(t),f(a),f(p); c=ex.get('cen'); ex=dict(cab=f(ex.get('cab')),feic=f(ex.get('feic')),cen=(c[0]-x0,c[1]-y0,c[2],c[3]) if c else None)
    a=a if rec else solta(a); h=(a>0.5).astype(np.float32); png(h,OSSO,f'gr/{tag}-fpos.png'); png(h,PET,f'gr/{tag}-fneg.png')
    png(gravar(t,a,p,lam=lam,lamP=lamP,vol=vol,vb=vb,cont=1.0,traco=tr,ss=3 if t.shape[1]>1600 else 4,**ex),PET,f'gr/{tag}-pos.png')
    png(gravar(t,a,p,lam=lam,lamP=lamP,vol=vol,vb=vb,negativo=True,traco=tr*0.9,curva=CN,ss=3 if t.shape[1]>1600 else 4,**{**ex,'cab':None,'cen':None}),OSSO,f'gr/{tag}-neg.png'); return tag,t.shape
def pensa(W=1560): t,a,p,ex=retratoB(W); return par('pensa',t,a,p,ex,6.4,4.9)
def olhos():
    W=3420; t,a,p,ex=retratoB(W); s=W/2040; return par('olhos',t,a,p,ex,10.5,8.6,1.25,vol=34,rec=(round(676*s),round(440*s),round(676*s)+1080,round(440*s)+760))
def cor2(c,y): yc=cv2.cvtColor(c,cv2.COLOR_BGR2YCrCb); return yc
def tronco():
    c=cv2.imread('A4-cor.png',-1)[760:1640,150:1350]; g0=cv2.imread('A4-pb.png',-1)[760:1640,150:1350]; yc=cv2.cvtColor(c[...,:3],cv2.COLOR_BGR2YCrCb); sk=((yc[...,1]>146)&(yc[...,2]<120)&(yc[...,0]>45)&(c[...,3]>200)).astype(np.uint8)*255
    sk=cv2.morphologyEx(cv2.morphologyEx(sk,cv2.MORPH_OPEN,np.ones((7,7),np.uint8)),cv2.MORPH_CLOSE,np.ones((33,33),np.uint8)); n,l,s,_=cv2.connectedComponentsWithStats(sk); o=np.argsort(-s[1:,4])[:2]+1; sk=cv2.dilate(np.isin(l,o).astype(np.uint8)*255,np.ones((5,5),np.uint8))
    W=1180; H=round(880*W/1200); r=lambda q: cv2.resize(q,(W,H),interpolation=cv2.INTER_AREA).astype(np.float32)/255; g,a,p=r(g0[...,0]),r(g0[...,3]),cv2.GaussianBlur(r(sk),(0,0),2)
    a=np.where(a>0.5,1.0,a).astype(np.float32); t=tom(g,a); t=np.clip(t*1.04+0.02,0,1)**0.86; f=cv2.GaussianBlur((p>0.5).astype(np.float32),(0,0),12); return par('tronco',t.astype(np.float32),a,p,dict(feic=f*0.8),6.4,4.9,1.0)
def explica(W=1560):
    q=cv2.imread('B2-pb.png',-1); c=cv2.imread('../real/B2-cor.png')[960:2660,0:2160]; yc=cv2.cvtColor(c,cv2.COLOR_BGR2YCrCb); sk=((yc[...,1]>140)&(yc[...,2]<120)&(yc[...,0]>50)&(q[...,3]>200)).astype(np.uint8)*255
    sk=cv2.morphologyEx(cv2.morphologyEx(sk,cv2.MORPH_OPEN,np.ones((9,9),np.uint8)),cv2.MORPH_CLOSE,np.ones((61,61),np.uint8)); n,l,s,_=cv2.connectedComponentsWithStats(sk); o=[i for i in range(1,n) if s[i,4]>9000]; sk=np.isin(l,o).astype(np.uint8)*255
    H=round(1700*W/2160); r=lambda v: cv2.resize(v,(W,H),interpolation=cv2.INTER_AREA).astype(np.float32)/255; g,a,p=r(q[...,0]),r(q[...,3]),cv2.GaussianBlur(r(sk),(0,0),2); S=W/2160
    e=np.zeros((H,W),np.uint8)
    for x,y,rx,ry in [(850,480,120,70),(1100,480,120,70),(975,600,120,40),(985,700,170,55)]: cv2.ellipse(e,(int(x*S),int(y*S)),(int(rx*S),int(ry*S)),0,0,360,255,-1)
    return par('explica',tom(g,a,None),a,p,dict(feic=e.astype(np.float32)/255),6.4,4.9)
def maos():
    c=cv2.imread('A4-cor.png',-1); g0=cv2.imread('A4-pb.png',-1); x0,y0,x1,y1=372,868,1284,1552; c=c[y0:y1,x0:x1]; g0=g0[y0:y1,x0:x1]; yc=cv2.cvtColor(c[...,:3],cv2.COLOR_BGR2YCrCb); sk=((yc[...,1]>146)&(yc[...,2]<120)&(yc[...,0]>45)&(c[...,3]>200)).astype(np.uint8)*255
    sk=cv2.morphologyEx(cv2.morphologyEx(sk,cv2.MORPH_OPEN,np.ones((7,7),np.uint8)),cv2.MORPH_CLOSE,np.ones((33,33),np.uint8)); n,l,s,_=cv2.connectedComponentsWithStats(sk); o=np.argsort(-s[1:,4])[:2]+1; sk=cv2.dilate(np.isin(l,o).astype(np.uint8)*255,np.ones((5,5),np.uint8))
    W=1080; H=round((y1-y0)*W/(x1-x0)); r=lambda q: cv2.resize(q,(W,H),interpolation=cv2.INTER_CUBIC).astype(np.float32)/255; g,a,p=np.clip(r(g0[...,0]),0,1),np.clip(r(g0[...,3]),0,1),cv2.GaussianBlur(np.clip(r(sk),0,1),(0,0),2.5)
    a=np.where(a>0.5,1.0,a).astype(np.float32); t=tom(g,a); t=np.clip(t*1.04+0.02,0,1)**0.86; f=cv2.GaussianBlur((p>0.5).astype(np.float32),(0,0),14)
    # vao entre o braco e o corpo: vira sombra (queima de laboratorio), senao le como mancha clara no paleto
    n,l,s,_=cv2.connectedComponentsWithStats((a<=0.5).astype(np.uint8))
    for i in range(1,n):
        if s[i,0]>0 and s[i,1]>0 and s[i,0]+s[i,2]<500 and s[i,1]+s[i,3]<H: m=cv2.dilate((l==i).astype(np.uint8),np.ones((9,9),np.uint8)); mm=cv2.GaussianBlur(m.astype(np.float32),(0,0),3); t=t*(1-mm)+0.07*mm; a=np.maximum(a,m.astype(np.float32))
    return par('maos',t.astype(np.float32),a,p,dict(feic=f*0.8),6.4,4.6,1.0,rec=(0,0,W,H))
def pe(W=1040):
    c=cv2.imread('A4-cor.png',-1); g0=cv2.imread('A4-pb.png',-1); x0,y0,x1,y1=150,120,1310,1500; c=c[y0:y1,x0:x1]; g0=g0[y0:y1,x0:x1]; yc=cv2.cvtColor(c[...,:3],cv2.COLOR_BGR2YCrCb)
    sk=((yc[...,1]>146)&(yc[...,2]<120)&(yc[...,0]>45)&(c[...,3]>200)).astype(np.uint8)*255; sk=cv2.morphologyEx(cv2.morphologyEx(sk,cv2.MORPH_OPEN,np.ones((7,7),np.uint8)),cv2.MORPH_CLOSE,np.ones((33,33),np.uint8)); sk[:900]=0; n,l,s,_=cv2.connectedComponentsWithStats(sk); o=np.argsort(-s[1:,4])[:2]+1; sk=cv2.dilate(np.isin(l,o).astype(np.uint8)*255,np.ones((5,5),np.uint8))
    F=np.array([(300,176),(312,174),(313,150),(318,132),(328,118),(350,110),(385,112),(418,121),(434,138),(438,170),(448,176),(449,200),(442,226),(436,244),(426,262),(410,279),(392,288),(372,290),(350,284),(332,269),(320,250),(312,232),(301,226)],float)/0.45-np.array([x0,y0]); cv2.fillPoly(sk,[np.round(F).astype(int)],255)
    PC=np.array([(316,240),(332,269),(350,284),(372,290),(392,288),(410,279),(426,262),(440,240),(430,290),(410,312),(404,342),(370,348),(328,330),(314,290)],float)/0.45-np.array([x0,y0])
    H=round((y1-y0)*W/(x1-x0)); S=W/(x1-x0); r=lambda q: np.clip(cv2.resize(q,(W,H),interpolation=cv2.INTER_AREA).astype(np.float32)/255,0,1); g,a,p=r(g0[...,0]),r(g0[...,3]),cv2.GaussianBlur(r(sk),(0,0),1.5)
    a=np.where(a>0.5,1.0,a).astype(np.float32); t=tom(g,a)
    # rosto: contraste local para o traco fino enxergar olho, nariz e boca
    fm=np.zeros((H,W),np.float32); cv2.fillPoly(fm,[np.round(F*S).astype(int)],1.0); fm=cv2.GaussianBlur(fm,(0,0),5); b1=cv2.GaussianBlur(t,(0,0),15); b2=cv2.GaussianBlur(t,(0,0),2.4); tf=0.52+(b1-0.52)*0.62+(t-b1)*1.0+(t-b2)*0.45; tf=np.where(tf>0.66,0.66+(tf-0.66)*0.30,tf); t=np.clip(t*(1-fm)+np.clip(tf,0.03,0.97)*fm,0,1)
    pc=np.zeros((H,W),np.float32); cv2.fillPoly(pc,[np.round(PC*S).astype(int)],1.0); pc=cv2.GaussianBlur(pc,(0,0),2.2); gy=np.clip(1-(np.mgrid[0:H,0:W][0]-(284/0.45-y0)*S)/(70*S/0.45),0,1); t=t*(1-pc*(0.30+0.22*gy))
    e=np.zeros((H,W),np.uint8)
    for x,y,rx,ry in [(775-150,398-120,62,30),(913-150,404-120,58,28),(853-150,452-120,52,26),(853-150,522-120,84,24)]: cv2.ellipse(e,(int(x*S),int(y*S)),(int(rx*S),int(ry*S)),0,0,360,255,-1)
    cv2.imwrite('gr/pe-tom.png',(t*a*255).astype(np.uint8)); return par('pe',t.astype(np.float32),a,p,dict(feic=e.astype(np.float32)/255),5.8,3.6,0.9,vol=9)
def rosto(): t,a,p,ex=retratoB(1890); return par('rosto',t,a,p,ex,8.4,6.8,1.2,vol=26,rec=(396,7,396+1080,7+1080))
def rook():
    from torre3d import torre,rgba
    for tag,h,lam in (('g',1640,8.2),('m',900,6.4),('p',420,5.0),('v',374,4.6),('f',340,4.4),('i',600,5.4)):
        a,s=torre(h,lam); b,_=torre(h,lam,neg=True); rgba(a,PET,f'gr/torre-{tag}-pos.png'); rgba(b,OSSO,f'gr/torre-{tag}-neg.png'); rgba((s>0.5).astype(np.float32),OSSO,f'gr/torre-{tag}-fpos.png'); rgba((s>0.5).astype(np.float32),PET,f'gr/torre-{tag}-fneg.png')
    return 'torre',a.shape
def rei():
    from torre3d import torre,rgba
    # mesma escala fisica da torre: 1 unidade = 1500/11.9*0.62 px
    for tag,h,lam in (('g',1560,6.6),('m',980,5.6)):
        a,s=torre(h,lam,npz='rei_campos.npz'); b,_=torre(h,lam,neg=True,npz='rei_campos.npz'); rgba(a,PET,f'gr/rei-{tag}-pos.png'); rgba(b,OSSO,f'gr/rei-{tag}-neg.png'); rgba((s>0.5).astype(np.float32),OSSO,f'gr/rei-{tag}-fpos.png'); rgba((s>0.5).astype(np.float32),PET,f'gr/rei-{tag}-fneg.png')
    return 'rei',a.shape
def torreq():
    from torre3d import torre,rgba
    # torre na mesma escala do rei-m: h=11.9/19.6*1180
    h=round(11.9/19.6*980*1.06); lam=5.6; a,s=torre(h,lam); b,_=torre(h,lam,neg=True); rgba(a,PET,'gr/torreq-pos.png'); rgba(b,OSSO,'gr/torreq-neg.png'); rgba((s>0.5).astype(np.float32),OSSO,'gr/torreq-fpos.png'); rgba((s>0.5).astype(np.float32),PET,'gr/torreq-fneg.png')
    return 'torreq',a.shape
def roda(n): t0=time.time(); r=globals()[n](); return (*r,'%.0fs'%(time.time()-t0))
if __name__=='__main__':
    N=sys.argv[1:] or ['pensa','olhos','tronco','explica','rook']
    with ProcessPoolExecutor(4) as ex:
        for r in ex.map(roda,N): print(r,flush=True)
