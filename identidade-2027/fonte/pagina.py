"""Monta a pagina de apresentacao: converte pecas para WebP e preenche o modelo de pagina."""
import os,re,shutil
from PIL import Image
D='/home/user/Disparo-/identidade-2027/pagina/'; os.makedirs(D+'img',exist_ok=True); os.makedirs(D+'letras',exist_ok=True)
T={'marca':'logotipo, símbolo, letras e cores','feliz2027':'peça de Ano Novo 2027','capa':'capa de carrossel: Lançamento é xadrez. A maioria joga dama.','frase':'Você atende. Eu desenho e comando o seu lançamento.','autoridade':'peça de autoridade com retrato','recusas':'O que eu não assino.','olhar':'Eu começo ouvindo quem não comprou.','roque':'Seu nome é o rei. A torre joga por ele.','reel':'capa de reel: O dia que mais vende não é a abertura.','miolo':'página interna de carrossel: Abertura','cliente':'o que o cliente vê','lado':'a marca do cliente na frente e a assinatura O Estrategista embaixo','story':'story de Ano Novo 2027','comentada':'Partida comentada','retrato':'capa de reel: O dia que mais vende não é a abertura.','peca':'A peça que lança, não a peça que assiste.','divisao':'Seu: o conteúdo, a oferta, o preço. Meu: a pesquisa, a equipe, os números, o plano B.'}
M={'A':dict(id='a',nome='A Gravura',L=['marca','feliz2027','capa','autoridade','frase','olhar','recusas','roque','divisao','reel','miolo','cliente','lado','story']),
   'B':dict(id='b',nome='B Notação',L=['marca','feliz2027','capa','autoridade','frase','comentada','retrato','roque','peca','miolo','cliente','lado','story']),
   'C':dict(id='c',nome='C Viga',L=['marca','feliz2027','capa','autoridade','frase','divisao','peca','roque','reel','miolo','cliente','story'])}
ALT={'Ccliente':T['lado'],'Bautoridade':'Abrir a venda sem ouvir quem compra, com o sinal de erro grave','Cautoridade':'A aula é sua. O lançamento é comigo. Com retrato','Cdivisao':'Seu: o conteúdo, a oferta, o preço. Meu: a pesquisa, a equipe, os números, o plano B'}
exec(open('pagina_textos.py').read())
def web(n,w,q=84):
    im=Image.open(n+'.png').convert('RGB'); h=round(im.height*w/im.width); im.resize((w,h),Image.LANCZOS).save(D+f'img/{n}.webp','WEBP',quality=q,method=6); return w,h
h=open('/home/user/Disparo-/identidade-2027/pagina/modelo.html').read(); s=''
for m,d in M.items():
    x=TX[m]; im=''; web(f'{m}-perfil',720)
    for i,n in enumerate(d['L']):
        w,hh=web(f'{m}-{n}',1080 if n in('feliz2027','capa','marca','autoridade') else 900); im+=f'<img{" class=v" if n=="story" else ""} src="img/{m}-{n}.webp" width="{w}" height="{hh}" alt="{d["nome"]}: {ALT.get(m+n,T[n])}"'+(' loading="lazy"' if i>2 else '')+'>'
        if i==0: im+=f'<img class="v p" src="img/{m}-perfil.webp" width="720" height="1280" alt="Perfil no celular com o modelo {d["nome"]}">'
    s+=f'<section class="m" id="{d["id"]}"><div><img class="logo" src="img/{m}-logo.svg" alt="Logotipo O Estrategista no modelo {d["nome"]}"><div class="ideia"><h2>{d["nome"]}</h2>{"".join(f"<p>{p}</p>" for p in x["ideia"])}<div class="passa"><button class="volta" type="button">Voltar</button><button class="segue" type="button">Próximas peças</button></div></div></div><div class="rolo" tabindex="0" role="region" aria-label="Peças do modelo {d["nome"]}">{im}</div><div class="par"><div><h4>Onde ele ganha</h4><p>{x["ganha"]}</p></div><div><h4>O que ele exige</h4><p>{x["exige"]}</p></div><div><h4>Letras e cores</h4><p>{x["letras"]}</p></div></div></section>'
for m,a in (('A','A-logotipo-petroleo'),('B','B-logotipo-tinta'),('C','C-assinatura-branco')): shutil.copy(f'logos/{a}.svg',D+f'img/{m}-logo.svg')
lado=''
for n,t in (('capa','Capa de carrossel'),('roque','A ideia central'),('lado','Ao lado da marca do cliente')):
    q=lambda m: 'cliente' if n=='lado' and m=='C' else n
    lado+=f'<div><h4>{t}</h4><div class="tres">'+''.join(f'<img src="img/{m}-{q(m)}.webp" width="900" height="1125" loading="lazy" alt="{M[m]["nome"]}: {T[n]}">' for m in 'ABC')+'</div></div>'
h=h.replace('%%INTRO%%',INTRO).replace('%%MODELOS%%',s).replace('%%LADO%%',lado).replace('%%FIM%%',FIM); open(D+'index.html','w').write(h)
for f in os.listdir('../pagina/letras'): shutil.copy('../pagina/letras/'+f,D+'letras/'+f)
print(sum(os.path.getsize(os.path.join(r,f)) for r,_,F in os.walk(D) for f in F)/1e6,'MB')
