"""Rei Staunton: perfil torneado proprio + cruz pátea. Mesmo tratamento de luz e gravura da torre."""
import cv2,numpy as np,time,sys
import torre3d as T
def _p():
    base=[(0,0),(3.30,0),(3.38,0.10),(3.38,0.72),(3.26,0.90),(2.92,1.14),(2.80,1.26),(2.80,1.40),(2.66,1.66),(2.34,1.96),(2.06,2.10),(2.06,2.26)]
    fus=[(0.98+1.02*np.exp(-(z-2.30)/1.55)+0.10*max(0,(z-8.6)/1.4)**2.0,z) for z in np.linspace(2.30,10.0,80)]
    col=[(1.12,10.02),(1.72,10.10),(1.90,10.26),(1.90,10.38),(1.72,10.54),(1.34,10.62),(1.30,10.74),(1.52,10.82),(1.62,10.94),(1.52,11.06),(1.16,11.14),(1.10,11.26)]
    cop=[(1.10+0.86*((z-11.26)/3.0)**1.35,z) for z in np.linspace(11.26,14.26,40)]
    top=[(2.04,14.34),(2.06,14.52),(1.94,14.66),(1.70,14.74)]+[(1.66*np.cos(a),14.74+0.92*np.sin(a)) for a in np.linspace(0.10,1.40,26)]+[(0.26,15.70),(0.24,15.86),(0.40,15.96),(0.42,16.06),(0.30,16.16),(0,16.16)]
    return base+fus+col+cop+top
PERF=_p()
def grid(P,R,Z,n=120,z0=-0.8,b=0.030):
    q=np.array([(int(round(r*n*16)),int(round((z-z0)*n*16))) for r,z in P],np.int32); g=np.zeros((int((Z-z0)*n),int(R*n)),np.uint8); cv2.fillPoly(g,[q],255,shift=4)
    g2=np.hstack([g[:,::-1],g]); di=cv2.distanceTransform((g2>0).astype(np.uint8),2,5); do=cv2.distanceTransform((g2==0).astype(np.uint8),2,5); d=(do-di)/n; return cv2.GaussianBlur(d,(0,0),n*b)[:,g.shape[1]:].astype(np.float32),n,z0
G,N,Z0=grid(PERF,4.6,19.4)
# cruz patea no plano x,z
cz=17.05; a,b,c=0.20,0.46,0.98
CR=[(-a,-0.96),(a,-0.96),(a*1.0,-0.24),(0.24,-a),(c,-b),(c,b),(0.24,a),(a,0.24),(b,c),(-b,c),(-a,0.24),(-0.24,a),(-c,b),(-c,-b),(-0.24,-a),(-a,-0.24)]
nc=160; gc=np.zeros((int(4*nc),int(4*nc)),np.uint8); cv2.fillPoly(gc,[np.array([(int((x+2)*nc*16),int((z+2)*nc*16)) for x,z in CR],np.int32)],255,shift=4)
GC=cv2.GaussianBlur(((cv2.distanceTransform((gc==0).astype(np.uint8),2,5)-cv2.distanceTransform((gc>0).astype(np.uint8),2,5))/nc).astype(np.float32),(0,0),nc*0.022)
def sdf(x,y,z,full=False):
    r=np.sqrt(x*x+y*y); d=cv2.remap(G,(r*N-0.5).astype(np.float32),((z-Z0)*N-0.5).astype(np.float32),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
    q=cv2.remap(GC,((x+2)*nc-0.5).astype(np.float32),((z-cz+2)*nc-0.5).astype(np.float32),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
    out=np.maximum(np.maximum(np.abs(x)-1.99,np.abs(z-cz)-1.99),0); q=np.where(out>0,q+out*0.6,q); h=0.24; k=np.maximum(q,np.abs(y)-h); k=np.where((q>0)&(np.abs(y)>h),np.sqrt(np.maximum(q,0)**2+np.maximum(np.abs(y)-h,0)**2),k)
    o=np.minimum(d,k); return (o,(k<d)) if full else o
def campos(h,w,alt=19.6,czv=9.05):
    T.sdf=sdf; x,y,z,hit,e,(ca,sa)=T.raios(h,w,alt=alt,cz=czv); nx,ny,nz=T.normal(x,y,z); _,cruz=sdf(x,y,z,True)
    L=np.array([-0.62,-0.62,0.50]); L/=np.linalg.norm(L); sh=T.sombra(x+nx*0.05,y+ny*0.05,z+nz*0.05,L); dl=nx*L[0]+ny*L[1]+nz*L[2]; sh=np.where(dl<0.10,1,sh)
    dif=np.clip(dl,0,1); hv=np.array([L[0],L[1]-ca,L[2]+sa]); hv/=np.linalg.norm(hv); sp=np.clip(nx*hv[0]+ny*hv[1]+nz*hv[2],0,1)**22
    rim=np.clip(nx*0.92+ny*0.30+nz*0.1,0,1)**3.0; occ=np.clip(sdf(x+nx*0.35,y+ny*0.35,z+nz*0.35)/0.35,0,1)
    tom=np.clip((0.10+0.80*dif*(0.25+0.75*sh)+0.17*rim+0.10*np.clip(nz,0,1))*(0.55+0.45*occ)+0.42*sp*sh,0,1)
    r=np.sqrt(x*x+y*y); zb=np.where(hit,y*ca-z*sa,99).astype(np.float32); ed=np.abs(cv2.Laplacian(zb,cv2.CV_32F,ksize=3))>6.6*e
    nn=np.dstack([nx,ny,nz]).astype(np.float32); q=np.sqrt(((nn-cv2.blur(nn,(3,3)))**2).sum(2)); quina=(q>0.16)&hit&cruz
    Y=np.where(cruz,(z*ca-y*sa)/e,(z*ca-r*sa)/e)
    np.savez('rei_campos.npz',Y=Y.astype(np.float32),th=np.arctan2(x,-y).astype(np.float32),x=(x/e).astype(np.float32),tom=tom.astype(np.float32),face=(cruz&(np.abs(ny)<0.6)&(np.abs(nz)<0.7)&(np.abs(nx)>0.6)),hit=hit,ed=ed|quina)
if __name__=='__main__': t0=time.time(); campos(2600,1040); print('%.1fs'%(time.time()-t0))
