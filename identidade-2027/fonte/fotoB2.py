# Foto B2 (quadro real, explicando) e B (pensa): P&B com base comprimida e recorte limpo
import cv2,numpy as np,sys
def trata(nome,saida,crop,alvo=0.46,tag=None):
    im=cv2.imread('../real/'+nome+'.png')[...,:3]; m=cv2.imread('../real/'+nome+'-mask.png',0).astype(np.float32)/255
    if tag: x0,y0,x1,y1=tag; mk=np.zeros(im.shape[:2],np.uint8); mk[y0:y1,x0:x1]=255; R=np.s_[y0-60:y1+60,x0-60:x1+60]; im[R]=cv2.inpaint(im[R].copy(),mk[R].copy(),9,cv2.INPAINT_TELEA)
    y0,y1,x0,x1=crop; im=im[y0:y1,x0:x1].astype(np.float32)/255; m=m[y0:y1,x0:x1]
    sd=cv2.distanceTransform((m>0.5).astype(np.uint8),2,5)-cv2.distanceTransform((m<=0.5).astype(np.uint8),2,5); sd=cv2.GaussianBlur(sd.astype(np.float32),(0,0),2.2); a=np.clip((sd-3.0)/2.4,0,1)
    core=(sd>11).astype(np.float32); acc=np.zeros_like(im); ok=np.zeros_like(m)
    for s in (5,10,20,40):
        d=cv2.GaussianBlur(core,(0,0),s); n=cv2.GaussianBlur(im*core[...,None],(0,0),s); g=(d>0.04)&(ok==0); acc[g]=(n/np.maximum(d,1e-4)[...,None])[g]; ok[g]=1
    w=np.clip((10-sd)/9,0,1)*ok*0.75; im=im*(1-w[...,None])+acc*w[...,None]
    b,g,r=[im[...,i] for i in range(3)]; L=0.38*r+0.48*g+0.14*b; p=L[a>0.9]; lo,hi=np.percentile(p,[1.2,98.8]); t=np.clip((L-lo)/(hi-lo),0,1.1)
    yc=cv2.cvtColor((im*255).clip(0,255).astype(np.uint8),cv2.COLOR_BGR2YCrCb); sk=(yc[...,1]>140)&(yc[...,2]<122)&(a>0.9) if np.ptp(yc[...,1])>12 else None
    med=np.median(t[sk]) if sk is not None and sk.sum()>5000 else 0.55; gm=np.log(alvo)/np.log(med); t=np.clip(t,0,1)**gm; print(nome,'pele %.2f gama %.2f'%(med,gm))
    s=t*t*(3-2*t); t=0.6*t+0.4*s; t=t+0.55*(t-cv2.GaussianBlur(t,(0,0),22))*0.6+0.30*(t-cv2.GaussianBlur(t,(0,0),2.2)); t=np.where(t>0.86,0.86+(t-0.86)*0.5,t)
    rng=np.random.default_rng(3); gr=cv2.GaussianBlur(rng.normal(0,1,t.shape).astype(np.float32),(0,0),1.3); gr/=gr.std(); t=np.clip(t+gr*0.026*(1-np.abs(t-0.5)),0,1)
    q=np.dstack([(t*255).astype(np.uint8)]*3+[(a*255).astype(np.uint8)]); cv2.imwrite(saida,q); return q
q=trata('B2-cor','B2-pb.png',(960,2660,0,2160),0.52,tag=(1300,2196,1392,2262)); q2=trata('B-pensa','B-pb.png',(960,2632,0,2160),0.52,tag=(1350,2435,1460,2525))
f=lambda q,bg: (q[...,:3]*(q[...,3:]/255.)+np.array(bg)*(1-q[...,3:]/255.)).astype(np.uint8)
o=np.hstack([f(q,(26,194,242))[:1672],f(q2,(207,55,27))]); cv2.imwrite('B2-ver.jpg',cv2.resize(o,None,fx=0.42,fy=0.42,interpolation=cv2.INTER_AREA),[1,92]); print(q.shape,q2.shape)
