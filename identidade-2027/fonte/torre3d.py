"""Torre Staunton: perfil torneado proprio, traçado de raios em SDF e gravura em linha (a linha segue a volta do torno)."""
import cv2,numpy as np,sys,time
PERF=[(0,0),(3.05,0),(3.12,0.10),(3.12,0.62),(3.02,0.78),(2.72,0.98),(2.62,1.08),(2.62,1.20),(2.50,1.42),(2.22,1.66),(1.98,1.78),(1.98,1.92)]+[(1.25+0.70*np.exp(-(z-1.95)/1.18)+0.16*max(0,(z-5.3)/1.2)**2.2,z) for z in np.linspace(1.95,6.48,60)]+[(1.40,6.49),(1.78,6.56),(1.92,6.70),(1.92,6.80),(1.78,6.94),(1.56,7.00),(1.56,7.12),(1.72,7.34),(2.02,7.62),(2.14,7.84),(2.18,8.10),(2.24,10.0),(1.62,10.0),(1.58,9.02),(0,9.02)]
def sdf_grid(n=160,R=4.4,Z=11.6,z0=-0.8):
    P=np.array([(int(round(r*n*16)),int(round((z-z0)*n*16))) for r,z in PERF],np.int32); g=np.zeros((int((Z-z0)*n),int(R*n)),np.uint8); cv2.fillPoly(g,[P],255,shift=4)
    g2=np.hstack([g[:,::-1],g]); di=cv2.distanceTransform((g2>0).astype(np.uint8),2,5); do=cv2.distanceTransform((g2==0).astype(np.uint8),2,5); d=(do-di)/n; return cv2.GaussianBlur(d,(0,0),n*0.030)[:,g.shape[1]:].astype(np.float32),n,z0
G,N,Z0=sdf_grid()
HW=0.30; ZS=9.02; ROT=0.0   # dente cheio de frente e um vao de cada lado: a silhueta que todo mundo conhece
def sdf(x,y,z,full=False):
    r=np.sqrt(x*x+y*y); d=cv2.remap(G,(r*N-0.5).astype(np.float32),((z-Z0)*N-0.5).astype(np.float32),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
    s=np.full_like(d,9)
    for k in range(3):
        a=ROT+k*np.pi/3; u=np.abs(-x*np.sin(a)+y*np.cos(a))-HW; s=np.minimum(s,np.maximum(u,ZS-z))
    o=np.maximum(d,-s); return (o,(-s>d)) if full else o
def raios(h,w,alt=11.9,cx=0.0,cz=4.75,el=np.deg2rad(13)):
    """camera ortografica, elevacao el. eixo y aponta para longe"""
    e=alt/h; X,V=np.meshgrid((np.arange(w)-w/2+0.5)*e+cx,-(np.arange(h)-h/2+0.5)*e); X=X.astype(np.float32);V=V.astype(np.float32)
    ca,sa=np.cos(el),np.sin(el); # direcao: para dentro e para baixo
    oy=-12*ca+V*sa; oz=cz+12*sa+V*ca; dy,dz=ca,-sa
    t=np.full_like(X,5.0); viva=np.ones_like(X,bool); 
    for i in range(90):
        d=sdf(X,oy+t*dy,oz+t*dz); t=np.where(viva,t+d*0.92,t); viva&=(d>0.0012)&(t<22)
        if i%15==14 and viva.mean()<0.0005: break
    hit=(t<21.5)&(np.abs(sdf(X,oy+t*dy,oz+t*dz))<0.02); return X,oy+t*dy,oz+t*dz,hit,e,(ca,sa)
def normal(x,y,z,h=0.030):
    g=[sdf(x+h,y,z)-sdf(x-h,y,z),sdf(x,y+h,z)-sdf(x,y-h,z),sdf(x,y,z+h)-sdf(x,y,z-h)]; n=np.sqrt(sum(q*q for q in g))+1e-6; return [q/n for q in g]
def sombra(x,y,z,L,k=5.0,n=30):
    s=np.ones_like(x); t=np.full_like(x,0.42)
    for i in range(n): d=sdf(x+L[0]*t,y+L[1]*t,z+L[2]*t); s=np.minimum(s,np.clip(k*d/t,0,1)); t=t+np.clip(d,0.05,0.5)
    return s
def campos(h,w,arq='torre_campos.npz'):
    x,y,z,hit,e,(ca,sa)=raios(h,w); nx,ny,nz=normal(x,y,z); _,corte=sdf(x,y,z,True)
    L=np.array([-0.62,-0.62,0.50]); L/=np.linalg.norm(L); sh=sombra(x+nx*0.05,y+ny*0.05,z+nz*0.05,L); dl=nx*L[0]+ny*L[1]+nz*L[2]; sh=np.where(dl<0.10,1,sh)
    dif=np.clip(dl,0,1); hv=np.array([L[0],L[1]-ca,L[2]+sa]); hv/=np.linalg.norm(hv); sp=np.clip(nx*hv[0]+ny*hv[1]+nz*hv[2],0,1)**22
    rim=np.clip(nx*0.92+ny*0.30+nz*0.1,0,1)**3.0; occ=np.clip(sdf(x+nx*0.35,y+ny*0.35,z+nz*0.35)/0.35,0,1)
    tom=(0.10+0.80*dif*(0.25+0.75*sh)+0.17*rim+0.10*np.clip(nz,0,1))*(0.55+0.45*occ)+0.42*sp*sh; tom=np.clip(tom,0,1)
    r=np.sqrt(x*x+y*y); zb=np.where(hit,y*ca-z*sa,99).astype(np.float32); ed=np.abs(cv2.Laplacian(zb,cv2.CV_32F,ksize=3))>6.6*e
    nn=np.dstack([nx,ny,nz]).astype(np.float32); q=np.sqrt(((nn-cv2.blur(nn,(3,3)))**2).sum(2)); quina=(q>0.16)&hit&(z>8.6)
    np.savez(arq,Y=((z*ca-r*sa)/e).astype(np.float32),th=np.arctan2(x,-y).astype(np.float32),x=(x/e).astype(np.float32),tom=tom.astype(np.float32),face=(corte&(np.abs(nz)<0.6)),hit=hit,ed=ed|quina,topo=hit&(nz>0.80)&(z>9.55),piso=hit&(nz>0.80)&(z>8.7)&(z<9.4)&(r<1.62))
_C={}
def torre(h,lam,neg=False,cont=2.2,npz='torre_campos.npz'):
    """h = altura final em px; lam = periodo da linha em px finais. devolve tinta, silhueta"""
    if npz not in _C: _C[npz]={k:v for k,v in np.load(npz).items()}
    C=_C[npz]; H,W=C['Y'].shape; f=H/h; w=round(W/f); l=lam*f; Y,th,tom,hit=C['Y']/l,C['th'],C['tom'],C['hit']; d=tom if neg else 1-tom
    cov=np.interp(d,[0,0.06,0.22,0.45,0.70,0.88,1],[0,0.05,0.22,0.46,0.70,0.90,0.97] if not neg else [0.0,0.10,0.28,0.48,0.68,0.86,0.95])
    c=lambda p,cv: p>=0.5+0.5*np.cos(np.pi*np.clip(cv,0,1)); l1=c(0.5+0.5*np.cos(2*np.pi*Y),cov); l2=c(0.5+0.5*np.cos(2*np.pi*(Y*0.55+th*13*7/lam*h/1350)),np.clip((d-0.66)/0.34,0,1)*0.42)
    l3=c(0.5+0.5*np.cos(2*np.pi*(C['x']/(l*0.92)+0.35*Y)),np.clip(cov*1.06+0.05,0,1)); ink=np.where(C['face'],l3,l1|(l2&(d>0.70)))
    n=max(1,int(round(cont*f)))|1; ed=cv2.dilate(C['ed'].astype(np.uint8),cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(n,n)))>0
    if 'topo' in C:   # topo das ameias: plano claro limpo; piso interno: sombra cheia
        tp,ps=C['topo'],C['piso']; m=max(1,int(round(1.1*f)))|1; K=cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(m,m)); viz=cv2.dilate(tp.astype(np.uint8),np.ones((2*m+3,2*m+3),np.uint8))>0
        ink=np.where(tp,bool(neg),np.where(ps,not neg,ink)); 
        if neg: ink=ink&~((cv2.dilate(C['ed'].astype(np.uint8),K)>0)&viz)
    if not neg: ink=ink|ed
    ink&=hit|(ed&(not neg)); R=lambda q: cv2.resize(q.astype(np.float32),(w,h),interpolation=cv2.INTER_AREA); return R(ink),R(hit)
def rgba(c,cor,arq): b=[int(cor[i:i+2],16) for i in (5,3,1)]; cv2.imwrite(arq,np.dstack([np.full(c.shape,v) for v in b]+[c*255]).astype(np.uint8))
if __name__=='__main__': t0=time.time(); campos(3000,2220,*sys.argv[1:]); print('%.1fs'%(time.time()-t0))
