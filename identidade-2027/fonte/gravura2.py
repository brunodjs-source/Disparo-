"""Gravura em talho a partir da foto real. Cada regiao tem direcao propria (como faz o gravador):
pele em linhas que acompanham o volume; tecido em diagonal; sombra funda com segunda passada; traco solido so em olho, boca e contorno."""
import cv2,numpy as np
def smooth(x,a,b): t=np.clip((x-a)/(b-a),0,1); return t*t*(3-2*t)
def nblur(x,A,s): return cv2.GaussianBlur(x*A,(0,0),s)/np.maximum(cv2.GaussianBlur(A,(0,0),s),1e-3)
def tom(gray,A,face=None,alvo=0.47):
    p=gray[A>0.6]; lo,hi=np.percentile(p,[1.5,98.7]); g=np.clip((gray-lo)/(hi-lo),0,1)
    if face is not None:
        m=np.median(g[(face>0.5)&(A>0.6)]); gm=np.log(alvo)/np.log(max(m,1e-3)); g=g**gm; print('mediana rosto %.3f gama %.2f'%(m,gm))
    return g
def linhas(xx,yy,ang,lam,desl): c,s=np.cos(ang),np.sin(ang); return 0.5+0.5*np.cos(2*np.pi*((yy*c+xx*s)-desl)/lam)
def cobre(p,cov): return p>=0.5+0.5*np.cos(np.pi*np.clip(cov,0,1))
def gravar(g,A,pele,lam=6.5,ss=4,vol=22,vb=4.0,cab=None,cen=None,feic=None,cont=0.0,angT=np.deg2rad(-34),angT2=np.deg2rad(28),traco=1.0,arco=(0.5,5.0),negativo=False,curva=None,lamP=None):
    """g tom 0..1, A alfa, pele mascara 0..1, tudo no tamanho final (W,H). devolve cobertura de tinta 0..1"""
    lamP=lamP or lam; h,w=g.shape; S=(w*ss,h*ss); up=lambda x: cv2.resize(x,S,interpolation=cv2.INTER_CUBIC)
    if feic is not None:
        f=cv2.GaussianBlur(feic,(0,0),w*0.008); g=np.clip(g+(0.25+traco*f)*(nblur(g,A,0.7)-nblur(g,A,w*0.0052))+0.35*traco*f*(nblur(g,A,1.2)-nblur(g,A,w*0.016)),0,1)
    T=nblur(g,A,lam*0.15); v=nblur(g,A,lam*vb); v=v-np.median(v[A>0.5])
    dog=nblur(g,A,0.8)-nblur(g,A,3.6)
    yy,xx=np.mgrid[0:S[1],0:S[0]].astype(np.float32)/ss
    G,Au,P,V,D=[up(q.astype(np.float32)) for q in (T,A,pele,v,dog)]
    d=1-G if not negativo else G
    C=curva or [(0,0.0),(0.07,0.05),(0.2,0.19),(0.4,0.40),(0.6,0.60),(0.8,0.79),(1,0.95)]
    cov=np.interp(d,*zip(*C)).astype(np.float32)
    cx=w*arco[0]; arc=((xx-cx)/w)**2*lam*arco[1]; Vp=up((nblur(g,A,lamP*vb*1.15)-np.median(nblur(g,A,lamP*vb*1.15)[A>0.5])).astype(np.float32)) if lamP!=lam else V
    pele1=cobre(linhas(xx,yy,0.0,lamP,vol*Vp-arc),cov); pele2=cobre(linhas(xx,yy,np.deg2rad(47),lamP*0.98,vol*0.6*Vp),np.clip((d-0.60)/0.40,0,1)*0.50)
    tec1=cobre(linhas(xx,yy,angT,lam*1.02,vol*0.8*V),cov*0.93); tec2=cobre(linhas(xx,yy,angT2,lam*1.02,vol*0.8*V),np.clip((d-0.52)/0.48,0,1)*0.62)
    m=P>0.5; ink=np.where(m,pele1|(pele2&(d>0.62)),tec1|(tec2&(d>0.54)))
    ink&=cov>0.045
    if cab is not None:
        Hh=up(cab)>0.5; ex,ey,rx,ry=cen; r=np.sqrt(((xx-ex)/rx)**2+((yy-ey)/ry)**2)*(rx+ry)/2
        th=np.arctan2(yy-ey,xx-ex); on=2.2*np.sin(th*23+r*0.05)+1.4*np.sin(th*41-r*0.09)
        det=up(nblur(g,A,0.9)-nblur(g,A,5)); dh=np.clip(d-det*2.2,0,1)
        h1=cobre(0.5+0.5*np.cos(2*np.pi*(r+on)/(lam*0.92)),np.interp(dh,[0,0.3,0.6,0.85,1],[0.05,0.38,0.70,0.90,0.97]))
        ink=np.where(Hh,h1,ink)
    if cont:
        e=np.abs(Au-0.5)<0.5; er=cv2.erode((Au>0.5).astype(np.uint8),cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(int(2*cont*ss)|1,)*2)); ink|=(Au>0.5)&(er==0)&(yy<h-3)&(xx>3)&(xx<w-3)
    ink&=Au>0.5
    return cv2.resize(ink.astype(np.float32),(w,h),interpolation=cv2.INTER_AREA)
def pele_explica(W):
    """mascara 0..1 da pele (rosto, pescoco e mao) na foto explicando, do tamanho pedido"""
    q=cv2.imread('B2-pb.png',-1); c=cv2.imread('../real/B2-cor.png')[960:2660,0:2160]; yc=cv2.cvtColor(c,cv2.COLOR_BGR2YCrCb); sk=((yc[...,1]>140)&(yc[...,2]<120)&(yc[...,0]>50)&(q[...,3]>200)).astype(np.uint8)*255
    sk=cv2.morphologyEx(cv2.morphologyEx(sk,cv2.MORPH_OPEN,np.ones((9,9),np.uint8)),cv2.MORPH_CLOSE,np.ones((61,61),np.uint8)); n,l,s,_=cv2.connectedComponentsWithStats(sk); sk=np.isin(l,[i for i in range(1,n) if s[i,4]>9000]).astype(np.uint8)*255
    return cv2.resize(sk,(W,round(1700*W/2160)),interpolation=cv2.INTER_AREA).astype(np.float32)/255
def retratoB(W,**k):
    """quadro B (mao no queixo)"""
    g=cv2.imread('B-gray.png',0).astype(np.float32)/255; a=cv2.imread('B-alfa.png',0).astype(np.float32)/255
    H=round(g.shape[0]*W/g.shape[1]); g=cv2.resize(g,(W,H),interpolation=cv2.INTER_CUBIC); a=cv2.resize(a,(W,H),interpolation=cv2.INTER_AREA)
    s=W/2040; pele=np.zeros((H,W),np.uint8)
    face=np.array([[770,640],[778,560],[800,480],[862,412],[940,378],[1030,366],[1120,376],[1200,410],[1256,470],[1286,560],[1330,640],[1385,640],[1330,800],[1300,905],[1215,1060],[1150,1210],[1050,1330],[960,1330],[850,1150],[760,960],[690,820],[640,700],[650,560],[720,560]],float)
    mao=np.array([[830,1075],[1010,1055],[1090,1120],[1105,1230],[1090,1400],[1000,1530],[900,1672],[330,1672],[470,1500],[620,1330],[700,1190]],float)
    for q in (face,mao): cv2.fillPoly(pele,[np.round(q*s).astype(int)],255)
    cab=np.zeros((H,W),np.uint8); cv2.fillPoly(cab,[np.round(np.array([[600,60],[1440,60],[1440,560],[1330,700],[1286,560],[1256,470],[1200,410],[1120,376],[1030,366],[940,378],[862,412],[800,480],[778,560],[770,680],[640,640],[600,400]],float)*s).astype(int)],255)
    cab[(cv2.GaussianBlur(g,(0,0),3*s*2)>0.46)]=0; cab=cv2.morphologyEx(cab,cv2.MORPH_OPEN,np.ones((5,5),np.uint8))
    feic=np.zeros((H,W),np.uint8)
    for (x,y,rx,ry) in [(878,600,132,92),(1160,622,132,94),(1010,806,135,40),(1005,925,190,46)]: cv2.ellipse(feic,(int(x*s),int(y*s)),(int(rx*s),int(ry*s)),0,0,360,255,-1)
    fm=np.zeros((H,W),np.uint8); cv2.ellipse(fm,(int(1015*s),int(660*s)),(int(230*s),int(270*s)),0,0,360,255,-1)
    pele=cv2.GaussianBlur(pele,(0,0),2)/255.; t=tom(g,a,fm/255.,k.pop('alvo',0.555)); ex=dict(cab=cab.astype(np.float32)/255,cen=(1015*s,640*s,330*s,520*s),feic=feic.astype(np.float32)/255); return t,a,pele.astype(np.float32),ex
def render(cov,papel,tinta): 
    p=np.array(papel[::-1],np.float32); t=np.array(tinta[::-1],np.float32); return (p*(1-cov[...,None])+t*cov[...,None]).astype(np.uint8)
if __name__=='__main__':
    import time
    t0=time.time(); W=1300; t,a,p,ex=retratoB(W); cv2.imwrite('B-regiao.png',np.dstack([ex['cab']*200,ex['feic']*160+t*a*60,p*120+t*a*135]).clip(0,255).astype(np.uint8))
    c1=gravar(t,a,p,lam=5.9,vol=22,vb=4.0,cont=1.0,traco=1.5,**ex); np.save('gB-pos.npy',c1.astype(np.float16)); cv2.imwrite('gB-pos.png',render(c1,(221,231,225),(13,42,51)))
    c2=gravar(t,a,p,lam=5.9,vol=22,vb=4.0,negativo=True,traco=1.3,curva=[(0,0.03),(0.15,0.08),(0.35,0.26),(0.55,0.48),(0.75,0.70),(0.9,0.86),(1,0.97)],cab=None,cen=None,feic=ex['feic']); np.save('gB-neg.npy',c2.astype(np.float16)); cv2.imwrite('gB-neg.png',render(c2,(16,46,54),(226,233,227))); print(c1.shape,round(time.time()-t0,1),'s')
