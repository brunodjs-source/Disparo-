"""Exclamacao-torre: haste com ameias (cabeca da torre), fuste que afunila, ponto quadrado (base da torre). Uma cor, so reta e uma curva de fuste."""
def excl(x,y,A,L=None,var='b',mini=False):
    L=L or 0.285*A; f=lambda v:f'{v:.2f}'
    cr=(0.17 if mini else 0.142)*L; me=(L-2*cr)/3; dp=(0.095 if mini else 0.078)*A
    hb=0.205*A; ab=0.045*L                       # fim da cabeca, recuo do fuste
    base=0.735*A; wb=0.40*L; cx=x+L/2
    d=f'M{f(x)} {f(y)}h{f(me)}v{f(dp)}h{f(cr)}v{f(-dp)}h{f(me)}v{f(dp)}h{f(cr)}v{f(-dp)}h{f(me)}V{f(y+hb)}'
    if var=='a':   # cunha simples
        d+=f'L{f(cx+wb/2)} {f(y+base)}H{f(cx-wb/2)}L{f(x)} {f(y+hb)}Z'
    elif var=='b': # gola recuada e fuste concavo
        g=0.030*A; w1=L*0.80
        d+=f'L{f(cx+w1/2)} {f(y+hb+g)}C{f(cx+w1/2-0.10*L)} {f(y+hb+g+0.20*A)} {f(cx+wb/2+0.015*L)} {f(y+0.52*A)} {f(cx+wb/2)} {f(y+base)}H{f(cx-wb/2)}C{f(cx-wb/2-0.015*L)} {f(y+0.52*A)} {f(cx-w1/2+0.10*L)} {f(y+hb+g+0.20*A)} {f(cx-w1/2)} {f(y+hb+g)}L{f(x)} {f(y+hb)}Z'
    elif var=='c': # fresta de gola
        s=0.020*A; w1=L*0.84
        d+=f'H{f(x)}Z M{f(cx-w1/2)} {f(y+hb+s)}H{f(cx+w1/2)}L{f(cx+wb/2)} {f(y+base)}H{f(cx-wb/2)}Z'
    ds=0.64*L; dh=0.185*A; d+=f'M{f(cx-ds/2)} {f(y+A-dh)}h{f(ds)}v{f(dh)}h{f(-ds)}Z'
    return d
