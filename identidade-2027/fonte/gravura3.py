"""Gravura em talho, versao 3. Uma familia de linha para cabeca inteira (cabelo, rosto, orelha, pescoco) e maos; outra, diagonal, so para tecido.
Nao ha mascara de rosto: a borda entre pele e cabelo sai do tom, como na chapa gravada."""
import cv2,numpy as np
def nblur(x,A,s): return cv2.GaussianBlur(x*A,(0,0),s)/np.maximum(cv2.GaussianBlur(A,(0,0),s),1e-3)
def onda(f): return 0.5+0.5*np.cos(2*np.pi*f)
def cobre(p,cov): return p>=0.5+0.5*np.cos(np.pi*np.clip(cov,0,1))
def sm(x,a,b): t=np.clip((x-a)/(b-a),0,1); return t*t*(3-2*t)
def tons(gray,A,cab,cara,alvo=0.56,preto=0.03,g_roupa=1.0,claro=0.98):
    """niveis separados para cabeca e roupa: a pele ganha meio-tom aberto, o preto da camisa continua preto"""
    out=np.zeros_like(gray); 
    for m,al in ((cab>0.5,alvo),(cab<=0.5,None)):
        q=m&(A>0.6)
        if q.sum()<50: continue
        lo,hi=np.percentile(gray[q],[1.0,99.3]); v=np.clip((gray-lo)/(hi-lo),0,1)
        if al: md=np.median(v[(cara>0.5)&(A>0.6)]); v=v**(np.log(al)/np.log(max(md,1e-3)))
        else: v=v**g_roupa
        out=np.where(m,v,out)
    return np.clip(preto+(claro-preto)*out,0,1).astype(np.float32)
CP=[(0,0.0),(0.05,0.045),(0.2,0.20),(0.4,0.42),(0.6,0.63),(0.8,0.83),(1,0.97)]
CN=[(0,0.03),(0.15,0.09),(0.35,0.27),(0.55,0.49),(0.75,0.72),(0.9,0.88),(1,0.97)]
def gravar3(g,A,cab,cen,lam=6.4,lamT=None,ss=4,neg=False,vol=20,vb=3.4,globo=1.0,tex=3.6,det=(0.9,0.55),angT=np.deg2rad(-34),angT2=np.deg2rad(28),cont=1.0,curva=None,cruz=0.55):
    """g tom 0..1; A alfa; cab = cabeca+pescoco+maos; cen=(cx,cy,rx,ry) do cranio. tudo no tamanho final. devolve cobertura de tinta 0..1"""
    lamT=lamT or lam*1.05; h,w=g.shape; S=(w*ss,h*ss); up=lambda q: cv2.resize(q.astype(np.float32),S,interpolation=cv2.INTER_CUBIC)
    a1,a2=det; gl=g+a1*(nblur(g,A,0.8)-nblur(g,A,lam*0.95))*cab+a2*(nblur(g,A,1.4)-nblur(g,A,lam*2.6))*cab+0.35*(nblur(g,A,0.8)-nblur(g,A,lam))*(1-cab)
    gl=np.clip(gl,0,1); T=nblur(gl,A,lam*0.13); v=nblur(g,A,lam*vb); mh=(cab>0.5)&(A>0.5); v=v-np.median(v[mh]) if mh.any() else v
    dog=nblur(g,A,1.1)-nblur(g,A,4.2); esc=1-sm(nblur(g,A,lam*0.9),0.20,0.44)      # so no escuro (cabelo): o fio desloca a linha
    yy,xx=np.mgrid[0:S[1],0:S[0]].astype(np.float32)/ss; G,Au,K,V,D,E=[up(q) for q in (T,A,cab,v,dog,esc)]; d=(G if neg else 1-G); cov=np.interp(d,*zip(*(curva or (CN if neg else CP)))).astype(np.float32)
    cx,cy,rx,ry=cen; X=(xx-cx)/rx; Y=np.clip((yy-cy)/ry,-1.5,2.2); arco=globo*lam*3.1*np.clip(X*X,0,2.2)*Y          # paralelos do cranio: sobem na testa, descem no queixo
    f=(yy-(vol*V)-arco*-1*-1+0)/lam - tex*D*E*np.float32(1.6)
    p1=cobre(onda(f),cov); f2=(yy*np.cos(np.deg2rad(52))+xx*np.sin(np.deg2rad(52))-0.6*vol*V)/(lam*0.98); p2=cobre(onda(f2),np.clip((d-0.66)/0.34,0,1)*cruz)
    Vt=V; t1=cobre(onda((yy*np.cos(angT)+xx*np.sin(angT)-0.75*vol*Vt)/lamT),cov*0.95); t2=cobre(onda((yy*np.cos(angT2)+xx*np.sin(angT2)-0.75*vol*Vt)/lamT),np.clip((d-0.52)/0.48,0,1)*0.60)
    ink=np.where(K>0.5,p1|(p2&(d>0.68)),t1|(t2&(d>0.54))); ink&=cov>0.04
    if cont and not neg:
        er=cv2.erode((Au>0.5).astype(np.uint8),cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(int(2*cont*ss)|1,)*2)); ink|=(Au>0.5)&(er==0)&(yy<h-3)&(xx>3)&(xx<w-3)
    ink&=Au>0.5; return cv2.resize(ink.astype(np.float32),(w,h),interpolation=cv2.INTER_AREA)
def poli(pts,H,W,s,ox=0,oy=0): m=np.zeros((H,W),np.uint8); cv2.fillPoly(m,[np.round((np.array(pts,float)-[ox,oy])*s*16).astype(int)],255,cv2.LINE_AA,4); return m.astype(np.float32)/255
# contorno cabeca+pescoco na foto do paleto (coordenadas da foto A4)
V=lambda x,y:(330+x/0.9,120+y/0.9)
CAB4=[V(*q) for q in [(280,-20),(640,-20),(640,300),(600,432),(541,437),(540,455),(531,485),(523,512),(515,545),(490,572),(455,578),(415,571),(382,551),(361,522),(345,458),(327,404),(280,400)]]
CARA4=[V(*q) for q in [(352,150),(440,108),(540,135),(575,220),(575,330),(540,430),(470,470),(400,455),(345,390),(330,260)]]
def busto(esc,x0,y0,W,H):
    """recorte da foto do paleto: canto (x0,y0) em px da foto, escala esc, saida W x H"""
    g0=cv2.imread('A5-pb.png',-1); M=np.float32([[esc,0,-x0*esc],[0,esc,-y0*esc]]); r=lambda q: np.clip(cv2.warpAffine(q,M,(W,H),flags=cv2.INTER_CUBIC if esc>=1 else cv2.INTER_AREA,borderMode=cv2.BORDER_CONSTANT,borderValue=0).astype(np.float32)/255,0,1)
    gray=cv2.cvtColor(g0[...,:3],cv2.COLOR_BGR2GRAY); g,a=r(gray),r(g0[...,3]); a=np.where(a>0.5,1.0,a).astype(np.float32); cab=poli(CAB4,H,W,esc,x0,y0); cara=poli(CARA4,H,W,esc,x0,y0); c=((V(448,0)[0]-x0)*esc,(V(0,262)[1]-y0)*esc,150/0.9*esc,215/0.9*esc); return g,a,cab,cara,c
def mostra(c,papel='#E5E8E2',tinta='#12303A'):
    p,t=[np.array([int(k[i:i+2],16) for i in (5,3,1)],np.float32) for k in (papel,tinta)]; return (p*(1-c[...,None])+t*c[...,None]).astype(np.uint8)
if __name__=='__main__':
    import time; t0=time.time(); g,a,cab,cara,cen=busto(1.25,268,144-12,1080,930); t=tons(g,a,cab,cara); print('tom',round(time.time()-t0,1))
    c=gravar3(t,a,cab,cen,lam=6.2); cv2.imwrite('t_g3p.png',mostra(c)); n=gravar3(t,a,cab,cen,lam=6.2,neg=True); cv2.imwrite('t_g3n.png',mostra(n,'#12303A','#E5E8E2')); print(round(time.time()-t0,1),'s')
