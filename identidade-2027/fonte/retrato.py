# prepara o retrato B (quadro real): retoque da etiqueta, recorte, tom
import cv2,numpy as np
R='../real/'
im=cv2.imread(R+'B-pensa.png'); m=cv2.imread(R+'B-pensa-mask.png',0)
x0,y0,x1,y1=1350,2435,1460,2525
mk=np.zeros(im.shape[:2],np.uint8); mk[y0:y1,x0:x1]=255
roi=im[y0-60:y1+60,x0-60:x1+60]; mr=mk[y0-60:y1+60,x0-60:x1+60]
im[y0-60:y1+60,x0-60:x1+60]=cv2.inpaint(roi,mr,9,cv2.INPAINT_TELEA)
Y0,Y1,X0,X1=960,2632,120,2160
g=cv2.cvtColor(im,cv2.COLOR_BGR2GRAY)[Y0:Y1,X0:X1]; a=m[Y0:Y1,X0:X1]
cl=cv2.createCLAHE(2.2,(6,5)).apply(g); t=cv2.addWeighted(g,0.45,cl,0.55,0)
cv2.imwrite('B-tom.png',t); cv2.imwrite('B-alfa.png',a); cv2.imwrite('B-gray.png',g)
bb=np.argwhere(a>30); print(g.shape,'bbox y',bb[:,0].min(),bb[:,0].max(),'x',bb[:,1].min(),bb[:,1].max())
