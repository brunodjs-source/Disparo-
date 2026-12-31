"""Copia as pecas finais, fontes e codigo para o repositorio."""
import shutil,os,glob
B='/tmp/claude-0/s/342089934394/scratchpad/build/'; D='/home/user/Disparo-/identidade-2027/'
FOTOS=['A5-pb.png','B-pb.png','B2-pb.png','B-roupa.png']   # fotos dele ja recortadas e tratadas, antes de virar linha, ponto ou grao
O={'A':('A-gravura',['marca','feliz2027','capa','autoridade','frase','olhar','recusas','roque','divisao','reel','miolo','cliente','avatar','story','perfil','lado']),
   'B':('B-notacao',['marca','feliz2027','capa','autoridade','frase','comentada','retrato','roque','peca','miolo','cliente','avatar','story','perfil','lado']),
   'C':('C-viga',['marca','feliz2027','capa','autoridade','frase','divisao','peca','roque','reel','miolo','cliente','avatar','story','perfil'])}
for m,(p,L) in O.items():
    for f in glob.glob(D+p+'/*.png'): os.remove(f)
    for i,n in enumerate(L,1): shutil.copy(B+f'{m}-{n}.png',D+p+f'/{i:02d}-{n}.png')
    os.makedirs(D+p+'/logotipos',exist_ok=True)
    for f in glob.glob(B+f'logos/{m}-*.svg'): shutil.copy(f,D+p+'/logotipos/')
for f in 'tipo excl marcas letraO lance peca m2 gravura2 gravura3 alfa4 borda5 contorno6 contorno7 contorno8 pele_mask pele trama grao cruz fotoA fotoA4 fotoB2 torre3d rei3d grav_assets meiotom sinais logos exporta_logos a b c folha perfil checa publica pagina pagina_textos psd ano retrato'.split():
    if os.path.exists(B+f+'.py'): shutil.copy(B+f+'.py',D+'fonte/')
for f in ('rend.js','shot.js','psd.js'): shutil.copy(B+f,D+'fonte/')
for f in ('Viga-Condensada.ttf','Lance-Black.ttf','Lance-Bold.ttf'): shutil.copy(B+f,D+'fonte/letras/')
for f in ('guilloche.py','seteira.py','simbC.py'):
    if os.path.exists(D+'fonte/'+f): os.remove(D+'fonte/'+f)
os.makedirs(D+'fonte/fotos',exist_ok=True)
for f in glob.glob(D+'fonte/fotos/*'): os.remove(f)
from PIL import Image
for f in FOTOS:
    im=Image.open(B+f); (im.convert('LA') if im.mode=='RGBA' else im).save(D+'fonte/fotos/'+f,optimize=True)   # os tres canais sao iguais: cinza com transparencia guarda a mesma imagem
os.makedirs(D+'psd',exist_ok=True)
for f in glob.glob(B+'psd/*.psd'): shutil.copy(f,D+'psd/')
for f in glob.glob(D+'*/logotipos/*.svg'):
    if not os.path.exists(B+'logos/'+os.path.basename(f)): os.remove(f)
for m,(q,L) in O.items():
    from PIL import Image
    im=Image.open(B+f'{m}-avatar.png').convert('RGB'); im.resize((400,400),Image.LANCZOS).save(D+q+'/foto-de-perfil-400.png')
ims=[Image.open(B+f'{m}-perfil.png').convert('RGB') for m in 'ABC']; s=Image.new('RGB',(1080*3+80,1920),'#d5d8da')
for i,k in enumerate(ims): s.paste(k,(i*1120,0))
s.resize((s.width*3//5,s.height*3//5),Image.LANCZOS).save(D+'previa-tres-perfis.png')
print('ok')
