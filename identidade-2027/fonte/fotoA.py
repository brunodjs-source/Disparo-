# Foto A real: tira a estampa da camiseta, P&B com contraste de estudio (dodge and burn por mascara de luz), grao fino
import cv2,numpy as np
c=cv2.imread('../real/A-cut.png',cv2.IMREAD_UNCHANGED); im=c[...,:3].copy(); a=c[...,3]
# estampa: letras claras sobre camiseta preta
x0,y0,x1,y1=730,880,940,970
roi=im[y0:y1,x0:x1]; g=cv2.cvtColor(roi,cv2.COLOR_BGR2GRAY); hsv=cv2.cvtColor(roi,cv2.COLOR_BGR2HSV)
bg=cv2.medianBlur(g,51); mk=((g.astype(int)-bg)>14).astype(np.uint8)*255; mk=cv2.dilate(mk,np.ones((7,7),np.uint8))
cv2.imwrite('A-estampa-mask.png',mk); cv2.imwrite('A-estampa.png',cv2.resize(roi,None,fx=3,fy=3))
im[y0:y1,x0:x1]=cv2.inpaint(roi,mk,7,cv2.INPAINT_TELEA)
cv2.imwrite('A-limpa.png',np.dstack([im,a]))
# P&B: canal vermelho pesa mais na pele, verde da a textura
b,gg,r=[im[...,i].astype(np.float32)/255 for i in range(3)]
L=0.46*r+0.42*gg+0.12*b
# compensa luz: pele e blazer um pouco subexpostos
base=cv2.GaussianBlur(L,(0,0),60); det=L-cv2.GaussianBlur(L,(0,0),14)
t=np.clip((L-0.015)/0.70,0,1); t=t**0.94
t=t+0.50*det; fine=L-cv2.GaussianBlur(L,(0,0),2.0); t=t+0.45*fine
s=np.clip(t,0,1); s=s*s*(3-2*s)*0.45+s*0.55
# recorte: borda 1,5 px para dentro e levemente macia, sem franja
a=cv2.erode(a,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(5,5))); a=cv2.GaussianBlur(a,(0,0),1.3)
rng=np.random.default_rng(7); gr=cv2.GaussianBlur(rng.normal(0,1,L.shape).astype(np.float32),(0,0),0.9); gr/=gr.std(); s=s+gr*0.022*(1-np.abs(s-0.5)*1.1)
cv2.imwrite('A-pb.png',np.dstack([(np.clip(s,0,1)*255).astype(np.uint8)]*3+[a]))
