"""Perfil no celular: interface neutra, sem marca de terceiros. Miniatura 3:4 recortada do centro, como a grade do aplicativo."""
import subprocess,sys
G={'A':['capa','feliz2027','recusas','frase','olhar','roque','autoridade','maos','reel'],'B':['capa','autoridade','feliz2027','comentada','retrato','roque','peca','frase','miolo'],'C':['capa','autoridade','feliz2027','divisao','frase','peca','reel','roque','miolo']}
T={'A':'O que eu assino tem plano.','B':'Lance bom, lance ruim. Eu marco os dois.','C':'O nome é seu. O comando é meu.'}
def html(m):
    F='file:///tmp/claude-0/s/342089934394/scratchpad/build/'; im=''.join(f'<i style="background-image:url({m}-{n}.png)"></i>' for n in G[m])
    return f'''<!doctype html><meta charset=utf8><style>@font-face{{font-family:Ch;src:url(inst_Chivo_wght500.ttf)}}@font-face{{font-family:Ch6;src:url(inst_Chivo_wght600.ttf)}}*{{margin:0;padding:0;box-sizing:border-box}}body{{width:1080px;height:1920px;background:#fff;color:#111;font:500 35px/46px Ch;position:relative;overflow:hidden}}
#u{{position:absolute;left:56px;top:44px;font:600 42px/52px Ch6}}#a{{position:absolute;left:56px;top:132px;width:264px;height:264px;border-radius:50%;background:url({m}-avatar.png) center/cover}}#b{{position:absolute;left:366px;top:154px}}#b b{{font:600 40px/50px Ch6;display:block;margin-bottom:8px}}
#g{{position:absolute;left:0;top:448px;width:1080px;display:grid;grid-template-columns:repeat(3,357.33px);gap:4px}}#g i{{display:block;height:487px;background-size:cover;background-position:center}}</style><div id=u>o_estrategista.com.br</div><div id=a></div><div id=b><b>O Estrategista</b>Você atende. Eu desenho<br>e comando o seu lançamento.<br>Método em 5 Lances.</div><div id=g>{im}</div>'''
for m in sys.argv[1:] or 'ABC': open(f'{m}-perfil.html','w').write(html(m)); print(subprocess.run(['node','shot.js',f'{m}-perfil.html',f'{m}-perfil.png','1080','1920','1'],capture_output=True,text=True).stderr[-300:])
