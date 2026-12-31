"""Meio-tom de verdade: ponto redondo a 45 graus, ganho de ponto e sombra cheia. Devolve tinta (0..1) para colorir."""
import cv2,numpy as np,sys
def meiotom(arq,saida,W,rec=None,per=6.4,ang=45,cor='#15181B',gama=1.0,ss=4,lo=0.03,hi=0.965,papel=None):
    q=cv2.imread(arq,-1); 
    if rec: x0,y0,x1,y1=rec; q=q[y0:y1,x0:x1]
    H=round(q.shape[0]*W/q.shape[1]); q=cv2.resize(q,(W*ss,H*ss),interpolation=cv2.INTER_CUBIC); t=np.clip(q[...,0].astype(np.float32)/255,0,1); a=np.clip(q[...,3].astype(np.float32)/255,0,1)
    p=t[a>0.9]; l,h=np.percentile(p,[1,99]); t=np.clip((t-l)/(h-l),0,1)**gama; t=np.clip(t+0.5*(t-cv2.GaussianBlur(t,(0,0),per*ss*0.55)),0,1)
    d=1-t; d=np.where(d<lo,0,np.where(d>hi,1,d)); Y,X=np.mgrid[0:H*ss,0:W*ss].astype(np.float32); c,s=np.cos(np.deg2rad(ang)),np.sin(np.deg2rad(ang)); k=2*np.pi/(per*ss); u=(X*c+Y*s)*k; v=(-X*s+Y*c)*k
    f=0.5+0.25*(np.cos(u)+np.cos(v)); # funcao de ponto (euclidiana: vira xadrez em 50%)
    # converte cobertura desejada em limiar pela distribuicao real da funcao
    fs=np.sort(f[:per.__ceil__()*ss*8,:per.__ceil__()*ss*8].ravel()); lim=np.interp(1-d,np.linspace(0,1,fs.size),fs); ink=((f>=lim)&(d>0))|(d>=1); ink=(ink&(a>0.5)).astype(np.float32); c2=cv2.resize(ink,(W,H),interpolation=cv2.INTER_AREA)
    B=[int(cor[i:i+2],16) for i in (5,3,1)]; cv2.imwrite(saida,np.dstack([np.full(c2.shape,v) for v in B]+[c2*255]).astype(np.uint8)); 
    if papel: aa=cv2.resize((a>0.5).astype(np.float32),(W,H),interpolation=cv2.INTER_AREA); B=[int(papel[i:i+2],16) for i in (5,3,1)]; cv2.imwrite(saida.replace('.png','-papel.png'),np.dstack([np.full(aa.shape,v) for v in B]+[aa*255]).astype(np.uint8))
    return W,H
if __name__=='__main__':
    from concurrent.futures import ThreadPoolExecutor
    J=[('B2-pb.png','gr/mt-explica.png',1500,None),('A4-pb.png','gr/mt-pe.png',1100,(150,120,1310,1700)),('C-pb.png','gr/mt-ouve.png',1300,None),('B-pb.png','gr/mt-pensa.png',1500,None)]
    for j in J: print(j[1],meiotom(*j[:3],rec=j[3]))
