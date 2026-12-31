from PIL import Image
S='/tmp/claude-0/s/342089934394/scratchpad/'; I='/home/user/Disparo-/identidade-2027/'
W,H=936,1170   # 468 x 585 em 2x
def corta(f,x,y,w,o):
    im=Image.open(f).convert('RGB'); h=w*1.25
    assert x+w<=im.width and y+h<=im.height,(f,im.size,x+w,y+h)
    im.resize((W,H),Image.LANCZOS,box=(x,y,x+w,y+h)).save(o); print(o,'escala %.2f'%(W/w))
corta(S+'research/acervo/05-met-greenwich-1000-bill.jpg',1590,60,736,'e1.png')
corta(S+'origem/dl/p55.jpg',202,684,416,'e2.png')
corta(S+'research/acervo/15-staunton-1848-movimento-da-torre.jpg',638,1070,818,'e3.png')
for n,f in enumerate(('A-gravura/02-feliz2027.png','B-notacao/02-feliz2027.png','C-viga/08-roque.png'),1):
    Image.open(I+f).convert('RGB').resize((W,H),Image.LANCZOS).save(f'd{n}.png')
