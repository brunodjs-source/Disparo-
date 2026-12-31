# Livros de design gráfico: regras checáveis para a nova identidade

Convenção: **[LIVRO]** = está na fonte lida. **[DERIVADO]** = conta ou decisão minha a partir da regra. **[NÃO VERIFICADO]** = conhecimento geral, sem confirmação nesta rodada.

## 1. O que foi lido de fato

| Obra | Status | O que li | URL |
|---|---|---|---|
| Vignelli, The Vignelli Canon (PDF oficial, 96 p.) | parcial (quase todo) | Parte 1 a partir de Pragmática e toda a parte 2 de regras concretas. Introdução e Semântica só de passagem | https://www.rit.edu/vignellicenter/sites/rit.edu.vignellicenter/files/documents/The%20Vignelli%20Canon.pdf |
| Müller-Brockmann, Grid Systems (1981) | parcial | Só o capítulo "Grid and Design Philosophy", reproduzido na web. Capítulos de coluna, entrelinha e margens: não acessados | https://neugraphic.com/muller-brockmann/muller-brockmann-text2.html |
| Müller-Brockmann, medida de 10 palavras | resumo de terceiro | Relato de quem leu o livro | https://vasilis.nl/nerd/old/the-polder-measure/ |
| Ruder, "The Typography of Order" (Graphis 85, 1959) | integral | Artigo inteiro. O livro Typographie: não acessado | https://neugraphic.com/ruder/ruder-text2.html |
| Tschichold, Penguin Composition Rules | integral | Transcrição de 4 páginas (faltam alguns algarismos por falha de extração) | https://cdn.jsdelivr.net/gh/ezgranet/mywebsite/docs/tsch.pdf |
| Paul Rand, Logos, Flags, and Escutcheons (1991) | integral | Ensaio inteiro | https://www.paulrand.design/writing/articles/1991-logos-flags-and-escutcheons.html |
| Bringhurst, Elements of Typographic Style | parcial | Regras 2.1.2, 2.1.6, 2.2.1 e 3.2.2 citadas em site de aplicação à web | http://webtypography.net/2.1.6 |
| Bringhurst, escala clássica | resumo de terceiro | Artigo que transcreve a escala | https://spencermortensen.com/typographic-scale |
| Albers, Interaction of Color | parcial | Trechos citados em resenha | https://www.themarginalian.org/2013/08/16/interaction-of-color-josef-albers-50th-anniversary/ |
| Hofmann, Graphic Design Manual | resumo de terceiro | Artigo sobre obra e método | https://madegooddesigns.com/armin-hofmann/ |
| Lupton, Thinking with Type | resumo de terceiro | Só resumo de busca. O site oficial derrubou a conexão | https://issuu.com/papress/docs/thinking_with_type |
| Samara, Design Elements | resumo de terceiro | Só resumo de busca (item 4 da lista: no máximo duas fontes). Página deu 403 | https://www.oreilly.com/library/view/design-elements/9781592532612/xhtml/ch06_bm01.html |
| Dondis, A Primer of Visual Literacy | não acessado | Só achei um roteiro de aula que lista os termos equilíbrio, tensão, nivelamento, aguçamento e ambiguidade | https://vds-fa25.cargo.site/a-primer-of-visual-literacy |
| Butterick, Practical Typography (apoio, fora do cânone) | integral nas páginas usadas | Entrelinha, espacejamento, caixa alta, mistura de fontes | https://practicaltypography.com/ |

PDFs integrais de livros sob direito autoral apareceram na busca e não foram abertos.

## 2. Regras por tema

### Grade
- **[LIVRO] Vignelli:** existem infinitas grades e só uma é a mais apropriada ao problema. Módulo pequeno demais equivale a não ter grade; grande demais prende. Margem externa estreita cria tensão entre borda e conteúdo; larga traz serenidade. Espaço entre colunas e módulos bem justo, idealmente a altura de uma linha de texto.
- **[LIVRO] Müller-Brockmann:** a altura do campo corresponde a um número exato de linhas de texto. A distância vertical entre campos é de uma, duas ou mais linhas. A menor imagem ocupa o menor campo. Quanto menos diferença de tamanho entre imagens, mais calma a impressão. Ele afirma que a ordem dá credibilidade à informação e induz confiança (ele diz "cientificamente provado" quanto à leitura e memória, sem citar estudo no trecho).
- **[LIVRO] Ruder:** numa série, a unidade formal vale para o conjunto, e a altura de início se repete em todas as páginas.

**[DERIVADO] Grade proposta, 1080 x 1350**
- Margens laterais 72. Área útil 936. 6 colunas de 136, calha 24. (6 x 136 + 5 x 24 = 936)
- Unidade de base 8 px. Topo 72, base 78. 6 linhas de módulo de 160, intervalo 48. (6 x 160 + 5 x 48 = 1200)
- 48 é a entrelinha do texto, então o intervalo entre campos é exatamente uma linha.
- Inícios de coluna (x): 72, 232, 392, 552, 712, 872. Inícios de linha (y): 72, 280, 488, 696, 904, 1112.
- Story 1080 x 1920: mesmas colunas; bloco de 1200 começando em y = 256. Deixa 464 livres na base para a interface. Zonas seguras exatas do Instagram: [NÃO VERIFICADO].
- Se a grade do perfil cortar em 3:4, somem cerca de 34 px de cada lado; a margem de 72 sobrevive. [NÃO VERIFICADO]

### Número de fontes e tamanhos
- **[LIVRO] Vignelli:** no máximo um ou dois tamanhos por página, com exceções. O grande costuma ser o dobro do pequeno (10 e 20 pt). Quatro famílias bastaram para uma exposição inteira da obra dele (Garamond, Bodoni, Century Expanded, Helvetica): importa o que se faz com o tipo. Peso serve a função fixa, nunca para gritar.
- **Samara (terceiro):** duas fontes no máximo. **Butterick:** a segunda é tolerável, a terceira raramente; cada fonte com papel constante.
- **Lupton (terceiro):** diferença pequena de tamanho parece erro; diferença grande parece decisão.
- **Bringhurst (terceiro):** escala clássica 6 7 8 9 10 11 12 14 16 18 21 24 30 36 48 60 72. O autor do artigo mostra que ela dobra a cada cinco passos.

**[DERIVADO] Escala única: 36 / 72 / 144 / 288** (razão 2)

| Papel | Corpo / entrelinha | Razão |
|---|---|---|
| Texto e rótulo | 36 / 48 | 1,33 |
| Título médio | 72 / 72 | 1,00 |
| Manchete | 144 / 136 | 0,94 |
| Palavra ou número imagem | 288 / 256 | 0,89 |

Cada peça usa 36 mais UM dos outros. O terceiro tamanho só entra quando número ou palavra é a própria imagem (ex.: "2027"). 36 px em 1080 equivale a cerca de 13 px numa tela de 390 px de largura: é o piso de leitura.

### Entrelinha e largura de linha
- **[LIVRO] Vignelli:** 8/9, 9/10, 10/11 até 70 mm; 12/13, 14/16 até 140 mm; 16/18, 18/20 acima. Razões de 1,08 a 1,14: mais fechado do que o padrão da web.
- **Butterick:** 120% a 145% para texto corrido. Os dois discordam; para leitura em celular adoto 1,33 no texto e o fechado de Vignelli para baixo em títulos.
- **[LIVRO] Ruder:** linha com mais de 60 letras é difícil. **Bringhurst:** 45 a 75, ideal 66; 40 a 50 em várias colunas. **Müller-Brockmann (terceiro):** no máximo 10 palavras em média.
- **[DERIVADO]** Texto em 36 px, letra média de cerca de 18 px: 5 colunas (776 px) dão cerca de 43 caracteres; 6 colunas (936 px), cerca de 52. Ficar entre 4 e 6 colunas.

### Caixa alta
- **[LIVRO] Tschichold:** maiúsculas sempre espacejadas, e nas linhas importantes igualadas oticamente. Espaço entre palavras em maiúsculas nunca passa de meio eme. Versaletes levemente espacejados.
- **[LIVRO] Bringhurst 2.1.6:** 5% a 10% do corpo em sequências de maiúsculas e em números longos. **Butterick:** 5% a 12%; se cabe outra letra no vão, passou do ponto; caixa alta só até uma linha.
- **[LIVRO] Bringhurst 3.2.2:** versalete falso (maiúscula encolhida) é paródia. Desligar síntese: `font-synthesis: none`.
- **[DERIVADO]** Rótulo em 36 px: +0,06em. Manchete em caixa alta de 144 px ou mais: 0 a +0,02em e pares ajustados à mão (AV, LA, TO, RA, 2027). Espacejamento de 0,2em ou mais, típico de modelo pronto "luxo", fica proibido.

### Alinhamento
- **[LIVRO] Vignelli:** à esquerda na maior parte do tempo, controlando o contorno da direita. Centralizado para texto lapidar, convite, retórica. Justificado é artificial. O layout assimétrico transmite modernidade. O texto "pendura" no fio: fica mais perto do fio de cima.
- **[DERIVADO]** Eixo único à esquerda. Quebra de linha feita à mão pelo sentido, sem palavra sozinha no fim. Centralizado só se um modelo inteiro for lapidar por conceito.

### Alinhamento ótico
- **Fontes de apoio (resumo de busca):** letras redondas ultrapassam a linha em cerca de 1% a 3% da altura para parecerem iguais. Aspas e pontuação saem para a margem. https://en.wikipedia.org/wiki/Overshoot_(typography)
- **[DERIVADO]** Em 288 px, a lateral branca embutida da letra aparece: recuar a manchete até o traço bater em x = 72 junto do texto pequeno. Redondas (O, C, 2) podem avançar 2 a 4 px. Medir pelo contorno do glifo (fontTools), não pela caixa CSS.

### Contraste e tensão
- **[LIVRO] Vignelli:** força vem de diferença de escala na mesma página e de peso pesado contra leve. Impacto sozinho não é força e costuma ser vulgar.
- **Hofmann (terceiro):** uma forma dominante. Preto e branco primeiro. O fundo vira forma ativa. Tipo como imagem: enorme, cortado, girado.
- **[LIVRO] Ruder:** tipografia e imagem ou se igualam na intensidade do traço, ou contrastam de propósito.
- **[LIVRO] Vignelli:** relações entre partes em 1:2 ou 1:3, nunca tamanho casual; disco dentro de disco com metade ou um terço do diâmetro.
- **[DERIVADO]** Elemento dominante ocupa pelo menos 3 das 6 linhas ou 4 das 6 colunas; o segundo elemento tem no máximo metade.

### Espaço branco
- **[LIVRO] Vignelli:** o branco importa mais que o preto do tipo. Num mundo em que todos gritam, o silêncio se nota. Layout ruim não deixa respiro.
- **[LIVRO] Ruder:** o branco dentro e entre as letras tem valor próprio; intervalo estreito parece mais branco e intenso.
- **[DERIVADO]** Reservar no mínimo 12 dos 36 módulos (33%) sem texto nem objeto, contíguos, e não espalhados. O número é meu, não dos livros.

### Cor
- **[LIVRO] Vignelli:** cor é sinal ou identificador, não enfeite. Paleta curta. Adequação manda.
- **[LIVRO] Albers:** cor quase nunca é vista como é; a mesma cor parece duas sobre fundos diferentes. Prática vem antes da teoria.
- **[DERIVADO]** Duas neutras e uma cor de sinal por modelo. A cor de sinal cobre até 10% da área, ou assume a peça inteira como fundo chapado. Sempre chapada, nunca em degradê. Aferir a cor sobre cada fundo real e guardar um hexadecimal por fundo quando precisar.

### Marca
- **[LIVRO] Rand:** logo identifica, não descreve. Precisa ser reproduzível em uma cor e em tamanho muito pequeno. Critérios: distinção, visibilidade, usabilidade, memorabilidade, universalidade, durabilidade, atemporalidade. Desenho complexo carrega autodestruição. O sentido vem da qualidade do serviço.
- **[LIVRO] Vignelli:** identidade é sistema, não só logo. Diversidade demais fragmenta; identidade demais entedia. Marca com história merece retoque, não descarte.
- **[DERIVADO]** A torre pode ficar como patrimônio, redesenhada em geometria própria e uma cor. Teste: 32 px em preto sobre branco e invertida. O modelo do sistema tem elementos fixos (eixo, fonte, cor, assinatura) e um variável (foto ou forma).

## 3. Por que a identidade antiga falha nestas regras
1. Três fontes, com dois tipos de aparato e um neutro: acima do limite de duas.
2. Ouro em degradê e brilho: cor como enfeite, não como sinal.
3. Moldura fina: contém a página e anula a tensão da borda, sem separar informação alguma.
4. Cinzel é tipo de inscrição romana. Centralizado e muito espaçado, vira linguagem de convite.
5. Tudo em tamanho médio: falta uma forma dominante.

Os itens 3 a 5 são leitura minha com base nas regras e na descrição do briefing; não vi as peças.

## 4. Como cada modelo pode apoiar-se num mestre diferente
- **A. Ordem (Müller-Brockmann, Vignelli):** uma grotesca só, grade visível no alinhamento, foto real recortada em módulos exatos, uma cor primária de sinal.
- **B. Cartaz (Hofmann):** preto e branco, foto em alto contraste ou meio-tom, palavra ou "2027" cortada pela borda, fundo como forma.
- **C. Livro (Tschichold, Ruder):** serifa de texto com desenho de livro, papel claro e tinta, versalete verdadeiro, fios com função, muito branco.

Os três partilham grade, escala e eixo para comparação justa, e diferem em fonte, cor, tratamento de foto e símbolo.

## 5. Post "Feliz 2027" (exemplo com medida)
- "2027" em 288/256 com lateral ótica em x = 72; medir a largura na fonte escolhida e ajustar para ocupar 6 colunas (936 px).
- Foto A recortada, em 4 colunas (x = 392 a 1008), sobrepondo um único algarismo. Resolução original de 2272 x 3024 sobra para esse tamanho.
- Uma frase em 36/48, à esquerda, em 3 a 4 colunas, no máximo 4 linhas.
- Assinatura em 36 no mesmo eixo, última linha de módulo. Sem moldura, sem brilho, sem ícone.

## 6. Checklist de aprovação (sim ou não)
1. No máximo duas famílias?
2. No máximo dois tamanhos, mais um se for imagem?
3. Razão entre tamanhos igual ou maior que 2?
4. Todo bloco começa numa coluna e numa linha da grade?
5. Um único eixo vertical dominante?
6. Uma forma dominante identificável em miniatura de 150 px?
7. Funciona em preto e branco puro?
8. Pelo menos 12 módulos vazios contíguos?
9. Caixa alta entre 0 e +0,10em, e só até uma linha por frase?
10. Lateral ótica da manchete bate com a do texto?
11. Cor de sinal até 10% ou fundo total, sempre chapada?
12. Todo fio separa informação de verdade?
13. Símbolo legível em 32 px e uma cor?
14. Zero degradê, brilho, moldura, tipo deformado e versalete falso?

## 7. Conflitos e limites
- Vignelli abomina deformar o tipo; Hofmann corta e gira. Cortar pela borda não é deformar. Esticar é proibido nos dois casos.
- Vignelli defende pouquíssimas famílias; adotar Helvetica ou Inter por reflexo também dá cara genérica. A distinção que Rand pede deve vir da escolha da fonte e do desenho do logotipo.
- Grade garante consistência, não emoção: Vignelli diz isso. A emoção vem da foto real, do corte e da escala.
- Os números dos livros são para papel. As conversões para 1080 px são minhas e precisam de teste no celular.
- Dondis, Samara e Lupton não sustentam nenhuma decisão sozinhos aqui.
