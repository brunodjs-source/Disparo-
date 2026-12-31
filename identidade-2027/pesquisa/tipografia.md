# Tipografia: 16 aprovadas, testadas com arquivo na mão

Base: `/tmp/claude-0/s/342089934394/scratchpad/research/fonts/` (abaixo, `F/`).
Provas: `F/especime.png` (36 linhas), `F/especime-g1.png`, `F/especime-g2.png`, `F/especime-g3.png`, `F/combinacoes.png` (3 pares em 1080x1350; é prova de tipografia, não proposta de identidade).

Método: baixei o arquivo e a licença, conferi no fontTools os acentos do português, numerais, tnum, kern e fsType, renderizei no Chromium e julguei olhando. As 16 aprovadas têm todos os acentos, º, ª, R$, % e aspas curvas. Julgamento de caráter é opinião minha; número é medição.

## Decisão recomendada: 3 pares

| | Título | Apoio | Efeito |
|---|---|---|---|
| A. Cartaz | Archivo wdth 62, wght 800 | Chivo 500 | Impresso, direto, comando. O 2027 ocupa 952 px com corpo de 580 px |
| B. Editorial | Libre Caslon Condensed 700 + itálico 500 | Schibsted Grotesk 500 | Capa de revista ou livro. Melhor para médico e advogado |
| C. Clarendon | Besley 800 | STIX Two Text 400 | Jornal e tratado de xadrez. O 2 e o 7 em gota já são um desenho de marca |

Troca possível sem refazer o sistema: em A, Special Gothic Condensed One; em C, TeX Gyre Schola Bold. Para um modelo mais ousado, Ortica Angular Bold.

Cuidado: creme com serifa e um acento terracota ou verde também já virou fórmula. A fonte sozinha não resolve; a cor precisa vir de outra decisão (opinião minha).

## Medidas para montar as peças

px952 = corpo em que "O ESTRATEGISTA" enche 952 px (1080 menos margem de 64 de cada lado). Entrelinha segura = menor line-height em que a cedilha de cima não toca o til de baixo, em caixa alta. Abaixo disso, só com conferência a olho.

| Fonte | px952 | "2027" em 952 px | entrelinha segura CA | caixa alta / corpo | hífen (em) |
|---|---|---|---|---|---|
| League Gothic | 215 | 686 | 1,09 | 0,75 | 0,16 |
| Archivo 62/800 | 159 | 580 | 1,09 | 0,69 | 0,27 |
| Archivo 125/900 | 84 | 299 | 1,11 | 0,70 | 0,27 |
| Special Gothic Cond | 181 | 580 | 1,06 | 0,72 | 0,25 |
| Special Gothic Exp | 93 | 297 | 1,11 | 0,72 | 0,42 |
| Cooper Hewitt 800 | 122 | 397 | 1,19 | 0,78 | 0,30 |
| Sofia Sans XCond 900 | 176 | 579 | 1,05 | 0,66 | 0,28 |
| TG Heros Cn Bold | 135 | 522 | 1,17 | 0,72 | 0,25 |
| Besley 800 | 89 | 368 | 1,30 | 0,75 | 0,36 |
| Libre Caslon Cond 700 | 124 | 509 | 1,23 | 0,77 | 0,27 |
| Ortica Angular | 101 | 376 | 1,19 | 0,72 | 0,38 |
| TG Schola Bold | 98 | 415 | 1,17 | 0,73 | 0,27 |
| Newsreader 72/600 | 104 | 370 | 1,17 | 0,72 | 0,23 |
| Young Serif | 100 | 427 | 1,27 | 0,75 | 0,39 |
| Chivo 500 | 117 | 387 | 1,11 | 0,69 | 0,28 |
| Schibsted 500 | 115 | 412 | 1,14 | 0,70 | 0,36 |
| STIX Two Text | 118 | 481 | 1,05 | 0,67 | 0,25 |
| Source Serif 4 (opsz automático) | 132 | 506 | 1,08 | 0,67 | 0,23 |

## Grupo 1: grotesca e condensada de cartaz

**1. Archivo (variável, wdth 62 a 125, wght 100 a 900).** `F/archivo/Archivo[wdth,wght].ttf`, OFL.
Caráter: referência declarada às americanas do fim do século 19; o condensado é firme, com Q e R de personalidade. Combina: Chivo (mesma fundição, Omnibus-Type), STIX. Um arquivo dá cartaz, expandida e texto, com tnum.
Defeito: o espaço entre palavras no wdth 62 é estreito ("É O LANCE" quase cola): usar word-spacing 0,06em. Em wdth 100 fica neutra.

**2. League Gothic.** `F/leaguegothic/LeagueGothic[wdth].ttf`, OFL.
Caráter: revival da Alternate Gothic de Morris Fuller Benton (ATF, 1903), cartaz de verdade. Combina: Besley, TG Schola. Defeito: um peso só, sem tnum, sem seta; muito usada em cartaz de filme e YouTube; ruim abaixo de 40 px.

**3. Special Gothic Condensed One.** `F/specialgothiccondensedone/SpecialGothicCondensedOne-Regular.ttf`, OFL.
Caráter: encomenda de um estúdio de publicidade, relê as góticas do início do século 20; mais fina e tensa que Archivo. Tem tnum, setas e №. Combina: Libre Caslon Condensed. Defeito: peso único, sem Black.

**4. Special Gothic Expanded One.** `F/specialgothicexpandedone/SpecialGothicExpandedOne-Regular.ttf`, OFL.
Caráter: larga e pesada, boa para assinatura e selo de uma linha. Combina: Special Gothic Condensed, STIX. Defeito: o hífen é o maior de todos (0,42em) e em "Xeque-mate" parece travessão; expandida pesada também é moda de startup, usar pouco.

**5. Cooper Hewitt Heavy.** `F/cooperhewitt/cooper-hewitt-latin-800-normal.ttf` (também 400 e 700), OFL.
Caráter: fonte do museu de design do Smithsonian, cantos retos por fora e contraformas quadradas; numerais já tabulares. Combina: Newsreader, Source Serif. Defeito: convertida de woff2 do pacote Fontsource, subconjunto latino; sem seta; nome reservado. Não apareceu OTF no repositório público do museu.

**6. TeX Gyre Heros Condensed Bold.** `F/texgyre/texgyreheroscn-bold.otf`, GUST.
Caráter: clone da Helvetica Condensed, cara de anúncio de agência dos anos 70 e 80. Tabular, versalete. Combina: Libre Caslon Condensed, TG Schola. Defeito: neutra; exige composição forte. fsType 12 (ver licenças).

Reserva: **Sofia Sans Extra Condensed 900** `F/sofiasansextracondensed/` (OFL, tnum, setas; cantos macios a deixam simpática demais).

## Grupo 2: serifa de título com caráter

**7. Besley 800 (variável 400 a 900, com itálico).** `F/besley/Besley[wght].ttf`, OFL.
Caráter: inspirada na Clarendon de Robert Besley; terminais em gota, 2027 inesquecível. Combina: STIX, League Gothic. Defeito: larga (89 px para encher a linha), por isso quebrar "O / ESTRATEGISTA"; hífen alto e longo; sem seta. Tracking de -0,02em em corpo grande.

**8. Libre Caslon Condensed 700 (400 a 700, com itálico).** `F/librecasloncondensed/`, OFL.
Caráter: serifa condensada, rara em licença aberta; pés assimétricos e t com bandeira. tnum, lnum, onum, dlig. Combina: Schibsted, Special Gothic Condensed. Defeito: a condensação partiu da Caslon Text; o g fica apertado em corpo pequeno. Usar acima de 40 px. Itálico só em frase curta, nunca como "palavra bonita" no meio do título (é o tique da identidade rejeitada).

**9. Ortica Angular Bold.** `F/ortica/OrticaAngular-Bold.otf`, OFL.
Caráter: só segmentos retos, inspirada no tcheco Vojtech Preissig; parece talhada em madeira, conversa com peça de xadrez e gravura. É a mais autoral da lista. Combina: Chivo, Archivo 100. Defeito: cansa em parágrafo; acima de 60 px; sem tnum; pode soar medieval com enfeite. Não usar moldura nem brilho.

**10. TeX Gyre Schola Bold.** `F/texgyre/texgyreschola-bold.otf`, GUST.
Caráter: linhagem da Century Schoolbook, livro jurídico e escolar; autoridade sem luxo falso. Tabular, versalete, itálicos. Combina: Heros Condensed. Defeito: discreta em cartaz, precisa de tamanho; fsType 12.

**11. Newsreader 600, opsz 72.** `F/newsreader/Newsreader[opsz,wght].ttf`, OFL.
Caráter: desenho da Production Type; serifas pontiagudas no corte display. Combina: Cooper Hewitt. Defeito: exige `font-variation-settings:'opsz' 72` em título; sem o eixo vira texto comum. Já é popular em sites editoriais.

**12. Young Serif.** `F/youngserif/YoungSerif-Regular.ttf`, OFL.
Caráter: pesada, na linha de Plantin Infant e ITC Italian Old Style, quente. Combina: Schibsted. Defeito: 2027 sai em algarismo antigo (dança na linha): obrigatório `font-variant-numeric: lining-nums`. Tom acolhedor, menos comando. Peso único.

## Grupo 3: texto e números

**13. Chivo 400 a 700.** `F/chivo/Chivo[wght].ttf`, OFL. Grotesca com ossatura, R$ limpo, numerais tabulares por padrão. Defeito: sem seta; um pouco larga.

**14. Schibsted Grotesk.** `F/schibstedgrotesk/SchibstedGrotesk[wght].ttf`, OFL. Fonte de grupo de jornal, melhor que Inter nos detalhes de a, g, t. Defeito: com tnum, ponto e vírgula também ficam largos ("1 . 1 1 1 , 00"): tnum só em coluna, nunca em preço solto. Hífen 0,36em.

**15. STIX Two Text.** `F/stixtwotext/STIXTwoText[wght].ttf`, OFL. Serifa de publicação científica: autoridade de artigo revisado. Numerais tabulares por padrão, versalete, compacta. Defeito: abaixo de 28 px no Instagram os finos somem em fundo escuro; usar peso 500. Peso máximo 700.

**16. Source Serif 4 (opsz 8 a 60).** `F/sourceserif4/SourceSerif4[opsz,wght].ttf`, OFL. A mais completa: setas, №, versalete, tnum. Inspirada em Fournier. Defeito: correta, pouco memorável; é infraestrutura, não rosto.

## Reprovadas e por quê

- **Bagnard**: linda, mas faltam %, #, +, º, ª e reticências; o próprio README pede melhorar espaço e kerning; fsType 4. Só para palavra desenhada em curva.
- **Mazius Display**: numerais só antigos, sem lnum; "2027" quica. Acentos completos, serve para palavra isolada.
- **Apfel Grotezk**: sem tnum, o 1 colapsa ("1.111"); cara de startup.
- **Gloock, Libre Caslon Display, Castoro Titling**: alto contraste ou inscrição fina. Voltam para perto de Playfair e Cinzel, justamente o que foi rejeitado.
- **Roboto Flex 25/1000**: contornos entupidos, com linhas claras visíveis nas sobreposições.
- **Barlow Condensed, Big Shoulders**: boas, mas hífen longo com cara de travessão e aparência de placa; Barlow é muito comum.
- **TG Bonum, Bevan, Familjen, Public Sans, Plex Condensed, Libre Caslon Text, Ancízar Serif**: utilizáveis, sem vantagem sobre as escolhidas. Libre Caslon Text tem o mesmo problema de tnum largo.
- Não baixadas: Oswald, Latin Modern, fontes da Velvetyne (o site só devolveu a casca em JavaScript e os endereços que tentei no GitHub não existem).

## Regras de composição

1. Vetar: Inter, Playfair, Cinzel, Space Grotesk, Instrument Serif, Fraunces, Montserrat, Poppins. Os três primeiros são os da identidade rejeitada; Inter e Space Grotesk são apontados por duas fontes de 2026 ou por uma delas como marca de IA; o resto é julgamento meu.
2. No máximo 2 famílias por modelo, 3 tamanhos por peça. Razão entre título e apoio de 5:1 ou mais (na prova A: 172 px contra 30 px).
3. Hífen: conferir "Xeque-mate" sempre. Em caixa alta ligar `case` onde existir. Se parecer travessão, reduzir o glifo (55 a 70%) ao converter em curva.
4. Caixa alta com ç e ã na mesma coluna: nunca abaixo da entrelinha segura sem olhar. Em Archivo funcionou a 0,98 porque o acento não caiu sob a cedilha.
5. 2027: kern à mão no par 2-7 e 0-2; alinhar pelo desenho e não pela caixa (o 2 da Besley entra cerca de 24 px à esquerda no corpo 400).
6. Texto mínimo de 28 px em 1080. Nada de texto em dourado com gradiente, contorno fino ou brilho.
7. Não quebrar palavra com hífen no título (a prova B quebra "aber-tura" só para testar o glifo).
8. Logotipo: converter em curvas e alterar pelo menos uma letra. É isso que tira a cara de fonte baixada.

## Licenças

- OFL: uso comercial livre em peça, logo, vídeo e PSD. Não vender a fonte sozinha; levar o arquivo de licença junto ao entregar a fonte. Cooper Hewitt tem nome reservado: modificar a fonte exige outro nome. Usar letras em curva num logo não é modificar a fonte.
- GUST (LPPL): uso comercial permitido; renomear derivado é pedido, não exigência legal, segundo o próprio texto.
- fsType: TeX Gyre traz bit 12 e Bagnard 4 (marca técnica de incorporação). A licença é permissiva, mas algum programa pode se recusar a embutir em PDF; solução: converter em curvas.

## Fontes

| Fonte | Lido |
|---|---|
| Arquivos e textos de licença no repositório google/fonts, Collletttivo, CTAN, Fontsource | arquivos analisados; licença GUST parcial, OFL só cabeçalho |
| Descrições oficiais em google/fonts (DESCRIPTION e ARTICLE) | parcial (primeiros 650 caracteres) |
| aiskill.market, Banning Inter, 07/06/2026 | parcial |
| 925studios.co, AI slop design tells, 14/06/2026 | parcial |
| creativeboom.com, 15 typefaces 2026 | parcial (4 primeiras e a introdução) |
| collletttivo.it, Ortica | parcial |
| agtechdata.uga.edu, serifas e IA | nao acessado (erro TLS); só trecho de busca |

Alerta de contradição: o mesmo artigo que veta Inter recomenda Fraunces e Instrument Serif. Não segui, por julgar que viraram o novo padrão. A pesquisa da Creative Boom põe Inter entre as favoritas de designers em 2026: o problema é a escolha automática, não a qualidade da fonte. São textos de opinião, não estudo medido.
