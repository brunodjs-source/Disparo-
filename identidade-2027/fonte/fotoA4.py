import cv2,numpy as np
from pymatting import estimate_foreground_ml
im8=cv2.imread('A-limpa.png',-1)[...,:3]; im=im8.astype(np.float32)/255; m=cv2.imread('../real/A-mask.png',0)
if m.shape!=im.shape[:2]: m=cv2.resize(m,(im.shape[1],im.shape[0]),interpolation=cv2.INTER_CUBIC)
m=m.astype(np.float32)/255; H,W=m.shape
# 1) alfa: mascara encaixada na borda real (filtro guiado colorido) e apertada
gf=cv2.ximgproc.guidedFilter(im,m,7,1e-5) if hasattr(cv2,'ximgproc') else None
if gf is None:
    def guiado(I,p,rad,eps):
        bx=lambda x: cv2.boxFilter(x,-1,(2*rad+1,2*rad+1)); mI,mp=bx(I),bx(p); cov=bx(I*p)-mI*mp; v=bx(I*I)-mI*mI; A=cov/(v+eps); B=mp-A*mI; return bx(A)*I+bx(B)
    gf=np.mean([guiado(im[...,i],m,6,2e-4) for i in range(3)],0)
k=lambda n: cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(2*n+1,2*n+1))
sd=cv2.distanceTransform((m>0.5).astype(np.uint8),2,5)-cv2.distanceTransform((m<=0.5).astype(np.uint8),2,5)
sd=cv2.GaussianBlur(sd.astype(np.float32),(0,0),1.6)
cab=np.zeros_like(m); cab[:330,:]=1; cab=cv2.GaussianBlur(cab,(0,0),16)     # cabelo: menos aperto, borda um pouco mais macia
corpo=np.clip((sd-2.2)/1.7,0,1); hair=np.clip((sd-0.6)/3.2,0,1)*np.clip(gf*1.25-0.12,0,1)
a=corpo*(1-cab)+np.maximum(hair,np.clip((sd-5)/2,0,1))*cab
fg=estimate_foreground_ml(im[...,::-1].astype(np.float64),np.clip(a*0.98,0,1).astype(np.float64))[...,::-1].astype(np.float32)
# cor de frente: na faixa de 7 px da borda, puxa a cor do miolo
core=(sd>8).astype(np.float32); acc=np.zeros_like(im); ok=np.zeros_like(m)
for s in (4,8,16,32):
    d=cv2.GaussianBlur(core,(0,0),s); n=cv2.GaussianBlur(im*core[...,None],(0,0),s); g=(d>0.04)&(ok==0); acc[g]=(n/np.maximum(d,1e-4)[...,None])[g]; ok[g]=1
w=np.clip((8-sd)/7,0,1)*ok; w=w*np.where(cab>0.5,0.35,0.8); im2=im*(1-w[...,None])+acc*w[...,None]
b,g,r=[im2[...,i] for i in range(3)]
# 2) P&B: luz da janela fica, so baixa o excesso
L=0.34*r+0.52*g+0.14*b; lg=np.log(L+0.012).astype(np.float32); base=cv2.bilateralFilter(lg,0,0.25,8); det=lg-base
y0,y1,x0,x1=150,640,600,1060; ref=np.log(0.274+0.012)
yc=cv2.cvtColor(im8,cv2.COLOR_BGR2YCrCb); sk=((yc[...,1]>138)&(yc[...,2]<124)&(a>0.9)).astype(np.uint8); lim=np.zeros_like(sk); lim[150:760,600:1080]=1; sk=cv2.morphologyEx(sk*lim,cv2.MORPH_CLOSE,np.ones((25,25),np.uint8)).astype(np.float32); sk=cv2.GaussianBlur(sk,(0,0),5)
P=np.clip((base-(ref+0.16))/0.30,0,1)*sk; P=cv2.GaussianBlur(P,(0,0),5.5)
E=float(__import__('sys').argv[1]) if len(__import__('sys').argv)>1 else 0.24
out=np.exp(base-E*P+det*1.12)-0.012
p1=np.percentile(out[a>0.95],1.2); t=np.clip((out-p1)/(0.86-p1),0,1.2); med=(0.274-p1)/(0.86-p1); t=np.clip(t,0,1)**(np.log(0.43)/np.log(med))
s=t*t*(3-2*t); t=0.55*t+0.45*s; fine=t-cv2.GaussianBlur(t,(0,0),1.4); t=t+0.28*fine; t=np.where(t>0.80,0.80+(t-0.80)*0.55,t)
rng=np.random.default_rng(11); gr=cv2.GaussianBlur(rng.normal(0,1,t.shape).astype(np.float32),(0,0),0.8); gr/=gr.std(); t=np.clip(t+gr*0.018*(1-np.abs(t-0.5)),0,1)
q=np.dstack([(t*255).astype(np.uint8)]*3+[(np.clip(a,0,1)*255).astype(np.uint8)]); cv2.imwrite('A4-pb.png',q)
cv2.imwrite('A4-cor.png',np.dstack([(np.clip(im2,0,1)*255).astype(np.uint8),(np.clip(a,0,1)*255).astype(np.uint8)]))
f=lambda bg,s1: ((q[s1][...,:3]*(q[s1][...,3:]/255.))+np.array(bg)*(1-q[s1][...,3:]/255.)).astype(np.uint8); s1=np.s_[100:760,540:1140]
cv2.imwrite('A4-face.jpg',np.hstack([f((207,55,27),s1),f((240,242,241),s1),f((28,24,20),s1)]),[1,93])
