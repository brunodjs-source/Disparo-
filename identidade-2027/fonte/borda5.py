"""Foto da mao no queixo: tira do recorte dois pedacos do letreiro da parede que entraram junto com o cabelo e suaviza os dentes do contorno."""
import cv2,numpy as np,os,sys
def suave(a,R,s):
    """abre, fecha e arredonda a silhueta sem mudar o tamanho dela"""
    P=8*R; m=cv2.copyMakeBorder((a>127).astype(np.uint8),P,P,P,P,cv2.BORDER_REPLICATE); k=cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(2*R+1,)*2)
    m=cv2.morphologyEx(cv2.morphologyEx(m,cv2.MORPH_OPEN,k),cv2.MORPH_CLOSE,k).astype(np.float32); g=cv2.GaussianBlur(m,(0,0),s)[P:-P,P:-P]; return np.clip((g-0.5)*s*1.6+0.5,0,1)
def letras(g,a,zona):
    """letra branca da parede: clara demais para ser cabelo e colada na borda do recorte"""
    m=(a>40).astype(np.uint8); d=cv2.distanceTransform(m,cv2.DIST_L2,5); y0,y1,x0,x1=zona; z=np.zeros_like(m); z[y0:y1,x0:x1]=1
    q=((g>150)&(d<24)&(z>0)).astype(np.uint8); fora=((g>150)&(m==0)&(z>0)).astype(np.uint8); n,l,s,_=cv2.connectedComponentsWithStats(q|fora); ok=[i for i in range(1,n) if s[i,4]>20 and fora[l==i].any() and q[l==i].any()]
    for i in ok: print('  letra em x%d y%d, %dx%d px'%tuple(s[i,:4]))
    return np.isin(l,ok).astype(np.uint8)
def trata(g,a,zona,R=12,s=7):
    L=cv2.dilate(letras(g,a,zona),cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(9,9))); g2=cv2.inpaint(g,L,9,cv2.INPAINT_TELEA); b=a.copy(); b[L>0]=0; b=(suave(b,R,s)*255).astype(np.uint8)
    N=cv2.dilate(((b>127)&(a<=127)).astype(np.uint8),np.ones((5,5),np.uint8)); g2=cv2.inpaint(g2,N,7,cv2.INPAINT_TELEA)
    print('  entram %d px, saem %d px'%(int(((b>127)&(a<=127)).sum()),int(((b<=127)&(a>127)).sum()))); return g2,b
if __name__=='__main__':
    for n in ('B-gray.png','B-alfa.png','B-pb.png'):
        if not os.path.exists(n[:-4]+'_ant5.png'): cv2.imwrite(n[:-4]+'_ant5.png',cv2.imread(n,-1))
    g,a=cv2.imread('B-gray_ant5.png',0),cv2.imread('B-alfa_ant5.png',0); q=cv2.imread('B-pb_ant5.png',-1); Z=(290,385,1310,1400)
    g2,b=trata(g,a,Z); cv2.imwrite('B-gray.png',g2); cv2.imwrite('B-alfa.png',b)
    # B-pb e o mesmo quadro com as laterais inteiras: acha o deslocamento e aplica a mesma mascara
    r=cv2.matchTemplate(q[300:900,:,0],g[300:900,700:1300],cv2.TM_CCOEFF_NORMED); _,v,_,(x,y)=cv2.minMaxLoc(r); dx,dy=x-700,y; print('B-pb: deslocamento %d,%d  semelhanca %.4f'%(dx,dy,v))
    p=q.copy(); zx0,zx1=600,1500; L=cv2.dilate(letras(g,a,Z),cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(9,9))); LL=np.zeros(q.shape[:2],np.uint8); LL[:,dx:dx+g.shape[1]]=L
    p[...,:3]=cv2.inpaint(q[...,:3],LL,9,cv2.INPAINT_TELEA); al=q[...,3].copy(); al[LL>0]=0; p[...,3]=(suave(al,12,7)*255).astype(np.uint8); N=cv2.dilate(((p[...,3]>127)&(q[...,3]<=127)).astype(np.uint8),np.ones((5,5),np.uint8)); p[...,:3]=cv2.inpaint(p[...,:3],N,7,cv2.INPAINT_TELEA); cv2.imwrite('B-pb.png',p); print('B-pb: entram %d, saem %d'%(int(((p[...,3]>127)&(q[...,3]<=127)).sum()),int(((p[...,3]<=127)&(q[...,3]>127)).sum())))
