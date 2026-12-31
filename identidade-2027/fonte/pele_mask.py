"""Mascara da roupa na foto da mao no queixo. Serve para gravar cada superficie na direcao dela, como faz o gravador.
O contorno foi tracado sobre a foto (B-gray, 2040 x 1672) e a borda fina e ajustada pelo tom."""
import cv2,numpy as np
ESQ=[(-40,2200),(-40,900),(330,900),(560,830),(690,770),(706,800),(720,880),(742,955),(770,1040),(796,1104),(804,1132),(770,1158),(737,1180),(718,1204),(696,1246),(673,1277),(653,1303),(641,1328),(632,1352),(622,1373),(611,1392),(598,1420),(582,1448),(560,1472),(536,1488),(500,1534),(448,1602),(404,1680),(404,2200)]
DIR=[(1306,832),(1300,860),(1282,940),(1262,1008),(1244,1060),(1256,1120),(1266,1240),(1274,1360),(1290,1480),(1312,1600),(1338,1690),(1338,2200),(2200,2200),(2200,900),(1700,860),(1400,820)]
VAO=[(850,1560),(848,1690),(766,1690),(790,1610),(812,1575)]
def roupa():
    g=cv2.imread('B-gray.png',0); a=cv2.imread('B-alfa.png',0); P=np.zeros_like(g)
    for q in (ESQ,DIR,VAO): cv2.fillPoly(P,[np.int32(q)],1)
    k=lambda n: cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(n,n)); m=np.where(P>0,cv2.GC_PR_FGD,cv2.GC_PR_BGD).astype(np.uint8); m[cv2.erode(P,k(15))>0]=cv2.GC_FGD; m[cv2.dilate(P,k(15))==0]=cv2.GC_BGD
    im=np.dstack([g,cv2.GaussianBlur(g,(0,0),3),cv2.GaussianBlur(g,(0,0),9)]); z=cv2.grabCut(im,m,None,np.zeros((1,65)),np.zeros((1,65)),4,cv2.GC_INIT_WITH_MASK)[0]; R=((z==1)|(z==3)).astype(np.uint8)
    # no pescoco o tom da pele e o da gola se confundem: ali vale o traco feito a mao
    R[:1120]=np.where(cv2.dilate(P,k(15))[:1120]==0,0,np.where(cv2.erode(P,k(15))[:1120]>0,1,R[:1120])); R=cv2.morphologyEx(cv2.morphologyEx(R,cv2.MORPH_OPEN,k(11)),cv2.MORPH_CLOSE,k(17)); f=cv2.GaussianBlur(R.astype(np.float32),(0,0),4)>0.5; return (f&(a>127)).astype(np.uint8)*255
if __name__=='__main__':
    R=roupa(); cv2.imwrite('B-roupa.png',R); g=cv2.imread('B-gray.png',0); o=cv2.cvtColor(g,cv2.COLOR_GRAY2BGR); o[...,2]=np.where(R>0,np.clip(o[...,2].astype(int)+70,0,255),o[...,2]); c,_=cv2.findContours(R,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE); cv2.drawContours(o,c,-1,(0,255,255),3); cv2.imwrite('t_c.png',cv2.resize(o,None,fx=0.5,fy=0.5,interpolation=cv2.INTER_AREA))
