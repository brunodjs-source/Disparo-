"""Exclamacao-torre: cabeca com ameias em esquadro, fuste que afunila, base quadrada. Uma cor, so reta e uma curva de fuste.
Tudo sai da largura L; o fuste absorve a altura que sobrar (a torre cresce sem deformar a cabeca)."""
PROP=0.38   # largura / altura no desenho padrao
def excl(x,y,A,L=None,*_,fresta=0.185,**__):
    L=L or PROP*A; f=lambda v:f'{v:.2f}'; c=0.185*L; me=(L-2*c)/3; dp=0.153*L; hc=0.655*L; dh=0.50*L; vao=fresta*L; ds=0.66*L; wt=0.74*L; wb=0.50*L; cx=x+L/2; y1=y+hc; y2=y+A-dh-vao; h=y2-y1
    d=f'M{f(x)} {f(y)}h{f(me)}v{f(dp)}h{f(c)}v{f(-dp)}h{f(me)}v{f(dp)}h{f(c)}v{f(-dp)}h{f(me)}V{f(y1)}H{f(cx+wt/2)}'
    d+=f'C{f(cx+wt/2-0.06*L)} {f(y1+0.46*h)} {f(cx+wb/2+0.02*L)} {f(y1+0.66*h)} {f(cx+wb/2)} {f(y2)}H{f(cx-wb/2)}C{f(cx-wb/2-0.02*L)} {f(y1+0.66*h)} {f(cx-wt/2+0.06*L)} {f(y1+0.46*h)} {f(cx-wt/2)} {f(y1)}H{f(x)}Z'
    return d+f'M{f(cx-ds/2)} {f(y+A-dh)}h{f(ds)}v{f(dh)}h{f(-ds)}Z'
