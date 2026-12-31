import a,b,c,sys
import peca
for m,L in ((a,'feliz autoridade capa miolo frase olhos recusas divisao reel roque avatar story marca cliente lado'),(b,'feliz capa autoridade frase retrato comentada roque peca miolo avatar story marca cliente lado'),(c,'feliz capa autoridade frase reel divisao roque peca miolo avatar story cliente marca')):
    for n in L.split(): getattr(m,n)()
print('fim')
