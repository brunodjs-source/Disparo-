# Técnica de designer sênior no Photoshop, traduzida para código

Alvo: post 1080x1350 e story 1080x1920. Motor testado em `tecnica/`. Medidas marcadas **[testado]** saíram de teste aqui; **[fonte]** vem de página lida; **[ofício]** é critério meu, sem fonte lida nesta rodada.

Foto de teste: retrato oficial de Leland Melvin, NASA, id 201101060002HQ (acervo de imagens da NASA). Só para teste técnico. Não publicar: a NASA restringe uso que sugira endosso.

## 1. O que separa júnior de sênior

| Tema | Júnior | Sênior | Teste objetivo |
|---|---|---|---|
| Recorte | borda dura ou halo do fundo antigo | matting + cor de frente reestimada; caneta onde não há contraste | recorte sobre branco, preto e vermelho puro a 200%: zero franja |
| Luz | aceita a foto como veio | compara luminância sem cor e corrige só a pessoa | ver a peça em cinza |
| Sombra | drop shadow preto | contato curto + projeção longa, cor do fundo escurecida | apagar a sombra: a pessoa precisa flutuar |
| Volume | filtro de nitidez | reforça luz que já existe | detalhe não muda a direção da luz |
| Cor | filtro pronto | 2 ou 3 paradas escolhidas | peça funciona em 3 cores |
| Textura | PNG de papel por cima de tudo | papel embaixo, tinta multiplicada, grão só no meio-tom | branco e preto continuam limpos |
| Tipo | texto sobre a foto | tipo atrás e na frente, com ordem de leitura | cada letra ainda identificável |

Resumo de ofício: **uma técnica gráfica dominante por peça**. Gravura + retícula + riso + grão forte na mesma arte denuncia amador.

## 2. Resultado dos testes (abertos e julgados)

| Arquivo | Nota | Julgamento |
|---|---|---|
| `t1_gravura.png` / `.svg` | 8,5 | Linhas acompanham testa e bochecha, olhos e dentes legíveis. Cara de cédula, não de filtro. Restos: colarinho com leve moiré de curva |
| `t2_duas_chapas.png` | 8 | Impresso de verdade. O fora de registro aparece só na borda, como deve ser |
| `t2_meiotom45.png` | 7,5 | Bom em 1 cor; pede retrato grande |
| `t3_duotone.png` | 8,5 | O mais versátil e o que melhor preserva a pessoa |
| `t4_integracao.png` | 7,5 | Tipo atrás e na frente convence. A letra "2" do meio some demais atrás da cabeça: erro de composição, deixado como alerta. Fonte Liberation é provisória |

O que falhou na primeira rodada e a correção (vale mais que o acerto):
1. **Gravura com relevo 62 e borrão 9 deformou a boca.** Corrigido: relevo 34, borrão 15. A linha segue o volume do rosto, nunca o detalhe.
2. **Linha e retícula engoliram olho e bigode.** Corrigido com camada de traço (diferença de gaussianas) somada como tinta sólida.
3. **Retícula de 9 px apagou o olhar.** Com 6 px voltou. Rosto do teste: cerca de 430 px de largura, ou seja, 70 pontos por rosto.
4. **Paletó preto em fundo preto quebrou o recorte automático.** Resolvido com caminho desenhado à mão (18 pontos) e pena de 0,8 px. Nenhum algoritmo resolve onde não há informação.
5. **Mediana do rosto em 0,55 clareou a pele.** Com 0,44 a pele ficou fiel. Regra fixa abaixo.
6. **Mancha de tinta de baixa frequência pareceu sujeira.** Removida; ficou só falha fina de 1,5% a 3%.

## 3. Procedimentos executáveis

### 3.1 Recorte (`comum.recorte`)
1. GrabCut a 50% com semente manual (cabeça e tronco certos = 1, fundo certo = 2).
2. Maior componente, fechamento 9x9, borrão 6 px e corte em 0,5 (tira o degrau).
3. Trimap: banda desconhecida de 6 px por lado em tecido e cabelo raspado; 14 a 20 px em cabelo volumoso.
4. `estimate_alpha_cf` e depois `estimate_foreground_ml` (PyMatting). O segundo passo é o "Decontaminate Colors": sem ele sobra franja.
5. Alfa: `(a-0,04)/0,92`.
6. Preto no preto: polígono manual.
- Foto A (2272x3024): recortar em resolução cheia, reduzir depois.
- Quadros de vídeo B e C: reduzir ruído antes (`cv2.fastNlMeansDenoisingColored`, h=3 a 5). Mão em movimento tem borrão real: banda de 15 px ali.

### 3.2 Tom e pele negra (`comum.tom`)
- Percentis 2 e 98,5 medidos **só na pessoa**; mediana do **rosto** em **0,42 a 0,46**. Acima de 0,50 clareia a pele, o que é erro de respeito e de fidelidade.
- Preservar o brilho especular da testa e do nariz: é o que dá volume.
- Nunca usar CLAHE forte: cria halo e cara de HDR.

### 3.3 Dodge and burn
No Photoshop: curva para cima, máscara invertida, pincel com dureza 0 e fluxo perto de 10% [fonte: PHLEARN]. A regra central é reforçar a luz que já existe, e fazer mais dodge do que burn.
Em código:
- Global: `L + 0,45*(L - borrão(L, 28 px))`, borrão normalizado pelo alfa. **[testado]**
- Luzes, equivalente ao Blend If com alça dividida: `m = smoothstep(0,55; 0,80; L)`; `L += 0,08*m*(1-L)`.
- Queima: máscara elíptica sob o queixo e na lateral oposta à luz, `L *= 1 - 0,12*m`, pena de 40 px.
- Não borrar a pele. Poro e ruga são prova de foto real.

### 3.4 Casar luz e cor
Diagnóstico [fonte: PHLEARN]: uma camada em preto e branco para comparar claridade e uma cor sólida em modo Saturação para exagerar diferença de cor.
Em código: comparar média e desvio de L, a, b da pessoa e do fundo. Aproximar no máximo 30% em a e b; transferir tudo mata a pele. Em fundo chapado de cor, a peça deve ir para duotone: resolve o conflito sem fingir cena.
Luz do fundo na borda: borrão 14 px, 22%, só dentro do alfa. Se for visível como brilho, está errado.

### 3.5 Sombra (`integracao.py`)
- Contato: deslocar 6,5 px, borrão 5, 34%.
- Projeção: deslocar 26,20 px, borrão 26, 20%.
- Cor: fundo escurecido (ex.: #4A3A30 sobre papel), multiplicada em luz linear. Nunca #000.
- Corpo inteiro (foto A): a sombra real sob o sapato vale mais que qualquer sombra fabricada. Extrair: `razao = L_foto / L_chao_limpo`, limitar a 0,3 a 1, multiplicar no fundo novo.
- Direção da sombra segue a luz do rosto. Conferir de que lado está o brilho do nariz.

### 3.6 Gravura (`gravura.py`)
`fase = (v - relevo*borrão(tom)) / período`; a tinta entra onde a distância ao centro da linha é menor que a espessura, e a espessura vem do tom.

| Parâmetro | 1080 px | Observação |
|---|---|---|
| Período | **4,6 px** (cerca de 235 linhas na largura) | rosto precisa de 90 ou mais linhas na altura; capa grande até 6; abaixo de 3,5 vira cinza |
| Ângulo principal | 12 graus | inclinado parece mão; 0 parece tela |
| Hachura cruzada | -48 graus, só com tom abaixo de 0,40 | 60 graus de diferença evita moiré |
| Relevo / borrão | 34 / 15 px | relevo acima de 45 deforma o rosto |
| Espessura | 10% a 88% do período | acima de 93% de luz: papel limpo |
| Preto chapado | tom abaixo de 0,05 | ancora a imagem |
| Traço | DoG 1,1 e 2,0 px, limiar -0,028 | devolve olho, boca e barba |
| Superamostragem | 4x | menos que 3x serrilha |

O tutorial da Spoon Graphics chegou à mesma lógica: linhas curvas de peso variável, seis telas, cortes em 80 a 180 e direções diferentes para sombra e luz [fonte]. A nossa versão troca seis degraus por espessura contínua.
SVG: 3,5 MB, abre no Chromium. Engrossa um pouco em relação ao PNG porque corta em 50%. Para impressão, gerar a cobertura a 2160 px antes de vetorizar.

### 3.7 Meio-tom (`meiotom.py`)
- 1 cor: **45 graus**, o ângulo menos visível. 2 cores: escura a 45, clara a 75 [fonte: The Print Guide]. Diferença mínima de 30 graus.
- Período: **largura do rosto / 70**, entre 5 e 10 px. Textura gráfica sem rosto: 14 a 24 px.
- Cobertura linearizada: tom 0,10 / 0,25 / 0,50 / 0,75 / 0,90 deu exatamente a mesma cobertura. **[testado]**
- Retícula real varia o tamanho do ponto. Uma grade de bolinhas iguais com opacidade variável é a falsificação mais comum.
- Não redimensionar depois de reticular: gera moiré. Cada formato é renderizado no tamanho final.

### 3.8 Duotone e mapa de degradê (`duotone.py`)
- 3 paradas interpoladas em **Lab**: 0 / 0,45 / 1. Preto nunca puro (#12110F), branco nunca puro (#F2ECDF).
- A parada do meio decide a pele. Meio esverdeado sobre fundo vermelho deixa a pessoa com cor de cadáver em rosto muito grande: preferir meio neutro quente (#6A625A) quando o objetivo é confiança.
- Vale evitar preto + laranja/dourado: é a identidade rejeitada.

### 3.9 Grão, papel, tinta, registro
- Grão: gaussiano, 0,7 px, força 0,02 a 0,032, **pico no meio-tom e quase zero no preto e no branco**. Monocromático. Com 0,045 ficou lixa em fundo chapado.
- Papel: força 0,014 a 0,022, três escalas de ruído mais fibra horizontal. Só embaixo da tinta.
- Tinta: multiplicar em luz **linear** (`comum.tinta`).
- Fora de registro: deslocar a **chapa inteira** 2 a 3 px, só a cor clara. Mais que 4 px parece erro. Nunca em texto: o guia da MICA desaconselha texto em mais de uma cor justamente por isso.
- Chapado grande: 85% de tinta em risografia real [fonte: MICA]. Útil só se for imprimir.

### 3.10 Tipo integrado
Ordem de camadas: fundo, tipo de trás, sombra da pessoa, pessoa, tipo da frente, grão único por cima (une tudo).
- Tipo de trás: altura de 25% a 35% da peça; cada letra com 60% ou mais visível. Em "2027", o "2" do meio foi o que falhou: deslocar a pessoa ou abrir o espaço central.
- A cabeça deve cruzar o topo das letras. Só encostar parece erro.
- Tipo da frente: sobre tecido escuro, nunca sobre mão, rosto ou gravata estampada (o "F" do teste perdeu contraste ali).
- Sem contorno, sem brilho, sem sombra no texto.

### 3.11 Hierarquia
Três níveis e só: rosto ou número, frase, assinatura. Razão de tamanho de 3x ou mais entre níveis. Prova: reduzir para 360 px (`folha_360px.png`) e para 120 px. Se a frase não sai em 360, cortar texto. Margem de 64 a 80 px; story com 250 px livres em cima e 340 embaixo [ofício, conferir na interface].

### 3.12 Exportação
- sRGB, PNG de origem. JPEG do teste em 1080x1351:

| Qualidade | Duas chapas | Gravura | Duotone |
|---|---|---|---|
| 75 | 366 KB | 403 KB | 178 KB |
| 88 | 561 KB | 586 KB | 279 KB |
| 95 | 867 KB | 867 KB | 462 KB |

(medido antes do último ajuste de recorte; ordem de grandeza vale)
- Linha e retícula sofrem mais com recompressão: subir qualidade 95, sem subamostragem de cor (`IMWRITE_JPEG_SAMPLING_FACTOR` 4:4:4).
- PSD: camadas separadas com nome (FUNDO, TIPO_ATRAS, SOMBRA_CONTATO, SOMBRA_PROJECAO, PESSOA, TIPO_FRENTE, GRAO) e modo Multiply onde couber.
- Nitidez final: raio 0,6, 40%, só na pessoa e só em duotone.

## 4. Qual técnica para qual foto
| Foto | Melhor uso | Evitar |
|---|---|---|
| A (corpo inteiro, alta) | herói de duotone, tipo atrás; gravura do busto; sombra real do chão | reduzir a pessoa a menos de 45% da altura |
| B (mesa, pensando) | duotone, retícula de 6 a 8 px | gravura em rosto menor que 400 px |
| C (reunião) | duas chapas, foto documental P&B com grão | recorte de quem está desfocado |
| D (palestra, baixa) | retícula grossa 10 a 14 px: transforma falta de resolução em linguagem | ampliar e deixar "limpo" |

Uma técnica por modelo de identidade: (1) gravura, autoridade de cédula e selo; (2) duotone com tipo gigante, cartaz contemporâneo; (3) duas chapas em papel, impresso editorial.

## 5. O que tira a cara de IA, em técnica
Poro visível, tecido com trama real, sombra coerente, borda imperfeita só onde a impressão erraria, cor chapada, fundo sem névoa, tipo com espaçamento ajustado à mão. Fora: brilho, borda luminosa, bokeh dourado, pele lisa, partículas, moldura fina, degradê metálico.

## 6. Fontes
| Fonte | URL | Lido |
|---|---|---|
| PHLEARN, Match Light and Color | https://phlearn.com/tutorial/30-days-photoshop-match-light-color/ | integral (texto; vídeo não) |
| PHLEARN, Dodge & Burn com Curves | https://phlearn.com/tutorial/how-to-dodge-and-burn-in-photoshop/ | parcial, maior parte do texto |
| PHLEARN, Risograph | https://phlearn.com/tutorial/risograph-effect-photoshop/ | parcial, maior parte do texto |
| PHLEARN, Magazine Cover | https://phlearn.com/tutorial/how-to-stylize-a-magazine-cover-in-photoshop/ | parcial |
| PHLEARN, Create Shadows | https://phlearn.com/tutorial/create-shadows-photoshop/ | parcial (página do curso pago) |
| PiXimperfect via Digital Synopsis | https://digitalsynopsis.com/design/photoshop-compositing-with-shadows-lighting/ | resumo de terceiro (capítulos; vídeo não visto) |
| Spoon Graphics, Money Effect | https://blog.spoongraphics.co.uk/tutorials/create-realistic-money-effect-photoshop | integral |
| The Print Guide, Screen Angles | https://the-print-guide.blogspot.ca/2009/05/halftone-screen-angles.html | parcial, maior parte |
| MICA, Risograph File Prep | https://www.mica.edu/campus-life-and-resources/places-and-spaces/maker-spaces-fabrication-studios/printmaking-studio/risograph-file-prep/ | integral |
| Fstoppers, Dodge & Burn parte 3 | https://fstoppers.com/post-production/ultimate-guide-dodge-burn-technique-part-3-curves-setup-more-9281 | parcial (início) |
| Wikipedia, Trap (printing) | https://en.wikipedia.org/wiki/Trap_(printing) | parcial |
| Creative Bloq, Engraving techniques | https://www.creativebloq.com/computer-arts/engraving-techniques-5069741 | integral, mas só introdução; tutorial em PDF não baixado |
| Adobe, Refine Edge | https://www.adobe.com/products/photoshop/refine-edge.html | não acessado (bloqueio); só trecho de busca |
| Shutterstock, Tuts+, Photopea | | não acessado |

## 7. Como rodar
`cd tecnica; ../../venv/bin/python teste.py; ../../venv/bin/python integracao.py CAMINHO_DA_FONTE.ttf; ../../venv/bin/python folha.py`
Para a foto real: trocar o caminho, as sementes, o polígono `lado` e a caixa do rosto `ros` em `teste.py`. Tempo da gravura: cerca de 4 s.
