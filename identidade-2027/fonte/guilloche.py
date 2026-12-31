"""Roseta-torre: guilhoche de torno em que a onda e uma ameia (seno achatado) de 12 dentes. Vista de cima de uma torre."""
import numpy as np
def ameia(t,k=2.6): return np.tanh(k*np.sin(t))/np.tanh(k)
def pol(cx,cy,r,th,r2=1): return 'M'+'L'.join(f'{cx+a*np.cos(b):.{r2}f} {cy+a*np.sin(b):.{r2}f}' for a,b in zip(r,th))+'Z'
def anel(cx,cy,r0,amp,n,m,k=2.6,fase=0,env=None,N=1440,giro=1.0):
    """m curvas defasadas: a trama nasce do cruzamento"""
    th=np.linspace(0,2*np.pi,N,endpoint=False); out=[]
    for j in range(m):
        f=2*np.pi*j/m*giro; r=r0+amp*ameia(n*th+f+fase,k); 
        if env: r=r+env[0]*ameia(env[1]*th+env[2],env[3])
        out.append(pol(cx,cy,r,th))
    return out
def roseta(cx,cy,R,dens=1.0):
    L=[]
    # coroa externa com silhueta de ameia; aneis internos em trama
    L+=anel(cx,cy,R*0.905,R*0.042,36,int(8*dens),1.2,env=(R*0.045,12,0,5))
    L+=anel(cx,cy,R*0.775,R*0.050,24,int(10*dens),1.0,env=(R*0.018,12,0,5))
    L+=anel(cx,cy,R*0.605,R*0.095,12,int(14*dens),0.8)
    L+=anel(cx,cy,R*0.405,R*0.085,24,int(10*dens),0.8)
    L+=anel(cx,cy,R*0.225,R*0.075,12,int(12*dens),1.6)
    for q in (0.99,0.70,0.505,0.31,0.135): 
        th=np.linspace(0,2*np.pi,720,endpoint=False); e=ameia(12*th,5)*(R*0.045 if q>0.9 else 0); L.append(pol(cx,cy,R*q+e,th))
    return L
if __name__=='__main__':
    P=roseta(700,700,640); d=''.join(P)
    from PIL import Image
    svg=f'<svg xmlns="http://www.w3.org/2000/svg" width="1800" height="1400" viewBox="0 0 1800 1400"><rect width="1800" height="1400" fill="#DDE7E1"/><path d="{d}" fill="none" stroke="#1F6F68" stroke-width="1.15"/><rect x="1400" width="400" height="1400" fill="#0D2A33"/><path d="{"".join(roseta(1600,300,170,0.7))}" fill="none" stroke="#DDE7E1" stroke-width=".9"/><path d="{"".join(roseta(1600,700,80,0.5))}" fill="none" stroke="#DDE7E1" stroke-width=".8"/></svg>'
    open('ros.svg','w').write(svg); print(len(d)//1024,'KB')
