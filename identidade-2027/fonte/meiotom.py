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
def borda(t,a,r=12,k=0.42,claro=0.62):
    """queima de borda: onde a figura e clara, escurece os ultimos pixels para ela nao sumir no fundo"""
    d=cv2.distanceTransform((a>0.5).astype(np.uint8),cv2.DIST_L2,5); m=np.exp(-(d/r)**2)*(a>0.5); return np.clip(t*(1-k*m*np.clip((t-claro+0.22)/0.22,0,1)),0,1)
def meio(t,a,saida,per=8.0,ang=45,cor='#15181B',ss=4,lo=0.03,hi=0.965,nit=0.5):
    """mesmo ponto, a partir de um mapa de tom ja revelado (0 preto, 1 branco)"""
    H,W=t.shape; t=cv2.resize(t,(W*ss,H*ss),interpolation=cv2.INTER_CUBIC); a=cv2.resize(a,(W*ss,H*ss),interpolation=cv2.INTER_CUBIC); t=np.clip(t+nit*(t-cv2.GaussianBlur(t,(0,0),per*ss*0.55)),0,1); d=1-t; d=np.where(d<lo,0,np.where(d>hi,1,d)); Y,X=np.mgrid[0:H*ss,0:W*ss].astype(np.float32); c,s=np.cos(np.deg2rad(ang)),np.sin(np.deg2rad(ang)); k=2*np.pi/(per*ss); f=0.5+0.25*(np.cos((X*c+Y*s)*k)+np.cos((-X*s+Y*c)*k)); n=int(np.ceil(per))*ss*8; fs=np.sort(f[:n,:n].ravel()); lim=np.interp(1-d,np.linspace(0,1,fs.size),fs); ink=((((f>=lim)&(d>0))|(d>=1))&(a>0.5)).astype(np.float32); c2=cv2.resize(ink,(W,H),interpolation=cv2.INTER_AREA); B=[int(cor[i:i+2],16) for i in (5,3,1)]; cv2.imwrite(saida,np.dstack([np.full(c2.shape,v) for v in B]+[c2*255]).astype(np.uint8)); return W,H
def paleto(saida,esc,x0,y0,W,H,alvo=0.60,per=8.0):
    from gravura3 import busto,tons
    from trama import queixo
    g,a,cab,cara,_=busto(esc,x0,y0,W,H); t=tons(g,a,cab,cara,alvo=alvo); t=t*(1-0.62*queixo(H,W,esc,x0,y0,cab,alc=170.0)); return meio(borda(t,a),a,saida,per=per,nit=0.9)
if __name__=='__main__':
    from concurrent.futures import ThreadPoolExecutor
    J=[('B2-pb.png','gr/mt-explica.png',1500,None),('C-pb.png','gr/mt-ouve.png',1300,None),('B-pb.png','gr/mt-pensa.png',1500,None)]
    print('mt-busto',paleto('gr/mt-busto.png',1.28,246,132,1080,790,alvo=0.56,per=5.8)); N=sys.argv[1:]
    for j in J:
        if not N or any(n in j[1] for n in N): print(j[1],meiotom(*j[:3],rec=j[3]))
