from tipo import *; from excl import excl,PROP
# ---- fontes por modelo
LC=fonte('librecasloncondensed/LibreCaslonCondensed[wght].ttf',wght=700); STX=fonte('stixtwotext/STIXTwoText[wght].ttf',wght=600); STM=fonte('stixtwotext/STIXTwoText[wght].ttf',wght=500)
_b='/tmp/claude-0/s/342089934394/scratchpad/build/'; B9=fonte(_b+'Lance-Black.ttf'); B7=fonte(_b+'Lance-Bold.ttf')
SG=fonte('specialgothiccondensedone/SpecialGothicCondensedOne-Regular.ttf'); CH=fonte('chivo/Chivo[wght].ttf',wght=600); CH5=fonte('chivo/Chivo[wght].ttf',wght=500)
# ---- cores
PET,OSSO='#12303A','#E5E8E2'          # A gravura
AMA,TINTA='#F2C21A','#15181B'         # B notacao
COB,BRA='#1B37CF','#F1F2EE'; NEG='#121317'   # C viga
def P(cor,d,extra=''): return f'<path fill="{cor}" d="{d}" {extra}/>'
def larg(txt,ft,W,x,base,track=0.0,pares=None): return encaixa(txt,ft,W,x,base=base,track=track,pares=pares)
PAR_LC={0:-0.02,1:-0.01}
def assinA(cor,x,base,W,fio=3,ent=20):
    """A: nome assinado sobre um fio"""
    d,c,b=encaixa('O Estrategista',LC,W,x,base=base,track=-0.004,pares=PAR_LC); return P(cor,d)+f'<rect x="{x}" y="{base+ent}" width="{W}" height="{fio}" fill="{cor}"/>',c,b
def assinB(cor,x,base,corpo):
    """B: exclamacao-torre + nome em Besley"""
    A=corpo*1.04; L=PROP*A; d,w,b=curva('O Estrategista',B7,corpo,x+L+0.26*corpo,base,-0.012,{0:-0.03}); return P(cor,excl(x,base-A+0.02*corpo,A,L,'b',mini=corpo<70))+P(cor,d),b
