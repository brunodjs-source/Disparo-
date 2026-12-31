import sys
from PIL import Image
def folha(N,out,cols=5,cw=500,ch=640):
    import math; o=Image.new('RGB',(cols*cw,math.ceil(len(N)/cols)*ch),'white')
    for i,n in enumerate(N):
        im=Image.open(n+'.png').convert('RGB'); im.thumbnail((cw-12,ch-10),3); o.paste(im,((i%cols)*cw,(i//cols)*ch))
    o.save(out)
if __name__=='__main__': folha(sys.argv[2:],sys.argv[1])
