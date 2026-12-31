"""Cruz do rei: chapada, sem trama. Uma peca pequena demais para linha vira plano, como no buril."""
from PIL import Image,ImageDraw
import numpy as np
PET,OSSO=(0x12,0x30,0x3A),(0xE5,0xE8,0xE2); K=8
w,h=Image.open('gr/rei-m-pos.png').size; X0=810-w//2; Y0=round(1298-0.984*h)
P=[(787,385),(833,385),(820.5,425.5),(860,411),(860,460),(821,446.5),(821,479),(799,479),(799,446.5),(760,460),(760,411),(799.5,425.5)]
P=[((x-X0)*K,(y-Y0)*K) for x,y in P]; m=Image.new('L',(w*K,150*K+int(-Y0*0)),0); ImageDraw.Draw(m).polygon(P,fill=255); alto=m.size[1]//K; c=np.array(m.resize((w,alto),Image.LANCZOS)).astype(float)/255
y1=int(476-Y0); i=Image.new('L',m.size,0); 
from PIL import ImageFilter
b=np.array(m.filter(ImageFilter.MinFilter(2*3*K//2+1)).resize((w,alto),Image.LANCZOS)).astype(float)/255
for n,cor in (('pos',PET),('neg',OSSO),('fpos',OSSO),('fneg',PET)):
    q=np.array(Image.open(f'gr/rei-m-{n}.png').convert('RGBA')); q[:y1,:,3]=0; a=c if n!='pos' else np.clip(c-b,0,1); s=(a*255).astype(np.uint8); L=slice(0,alto); al=np.maximum(q[L,:,3],s); q[L,:,:3]=cor; q[L,:,3]=al; Image.fromarray(q).save(f'gr/rei-m-{n}.png')
print('cruz',w,h,X0,Y0,y1)
