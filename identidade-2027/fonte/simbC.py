"""Estudo do simbolo do modelo C: O que e torre, e viga que dobra."""
from tipo import *; from marcas import *; from letraO import SGO
from fontTools.pens.boundsPen import BoundsPen
def otorre(x,y,L,A,t=None,cr=None,dp=None,r=None):
    """O condensado de paredes retas com tres ameias. L largura, A altura, t espessura da parede"""
    t=t or 0.27*L; cr=cr or 0.15*L; dp=dp or 0.115*A; me=(L-2*cr)/3; R=r if r is not None else 0.44*L; f=lambda v:f'{v:.2f}'; k=0.5523
    # corpo: topo reto com ameias, base arredondada como o O
    d=f'M{f(x)} {f(y)}h{f(me)}v{f(dp)}h{f(cr)}v{f(-dp)}h{f(me)}v{f(dp)}h{f(cr)}v{f(-dp)}h{f(me)}V{f(y+A-R)}C{f(x+L)} {f(y+A-R+k*R)} {f(x+L-R+k*R)} {f(y+A)} {f(x+L-R)} {f(y+A)}H{f(x+R)}C{f(x+R-k*R)} {f(y+A)} {f(x)} {f(y+A-R+k*R)} {f(x)} {f(y+A-R)}Z'
    # miolo: janela em arco
    il=L-2*t; r2=il/2; yt=y+dp+0.145*A; yb=y+A-0.135*A
    d+=f'M{f(x+t)} {f(yt+r2)}V{f(yb-r2)}A{f(r2)} {f(r2)} 0 0 0 {f(x+L-t)} {f(yb-r2)}V{f(yt+r2)}A{f(r2)} {f(r2)} 0 0 0 {f(x+t)} {f(yt+r2)}Z'
    return d
if __name__=='__main__':
    o=f'<rect width="2000" height="1000" fill="{COB}"/>'
    o+=P(BRA,otorre(80,80,330,560)); o+=P(BRA,otorre(480,80,250,560,t=70)); 
    for i,h in enumerate((160,90,48)): o+=P(BRA,otorre(80+i*140,720,h*0.56,h))
    # viga que dobra
    o+=f'<path fill="{BRA}" d="M820 200H1240V640H1110V330H820Z"/>'
    # nome com O torre
    c=300; d,w,b=curva('Estrategista',SGO,c,1000,0); d,w,b=curva('O Estrategista',SGO,190,820,860); o+=P(BRA,d)
    capt=b; o+=f'<rect x="1340" y="80" width="560" height="560" fill="{BRA}"/>'; o+=P(COB,otorre(1480,150,280,430))
    open('t_c.svg','w').write(f'<svg xmlns="http://www.w3.org/2000/svg" width="2000" height="1000">{o}</svg>'); open('t.html','w').write('<body style="margin:0"><img src="t_c.svg">')
