# Identidade 2027 · três modelos para escolher

Situação em 31/12/2026: proposta. Nenhum modelo foi aprovado e nada foi publicado.

| Pasta | O que tem |
|---|---|
| `A-gravura`, `B-notacao`, `C-viga` | peças em PNG, numeradas. `foto-de-perfil-400.png` é a versão pequena do avatar. `logotipos/` tem os arquivos em vetor (SVG) |
| `psd` | peças principais em camadas nomeadas, 2160 x 2700. O texto está em curvas, não é digitável |
| `pagina` | página de apresentação com os três lado a lado (`index.html`) |
| `pesquisa` | briefing de partida e relatórios. A ideia central e as regras valem. Os três modelos da seção 10 e o símbolo da seção 8 foram substituídos por Gravura, Notação e Viga durante o trabalho |
| `fonte/letras` | arquivos das letras. Lance e Viga Condensada são derivadas feitas para a marca, sob a mesma licença livre (OFL) das originais |
| `fonte` | código que monta as peças, como registro do processo. Ele usa caminhos da máquina em que as peças foram montadas e não roda direto desta pasta |
| `fonte/fotos` | as fotos do Bruno já recortadas e tratadas em preto e branco, antes de virar linha, ponto ou grão |
| `legendas-ano-novo.md` | legenda do post de Ano Novo de cada modelo |
| `de-onde-veio.jpg` | a inspiração de cada modelo ao lado da peça que saiu dela. As imagens antigas estão em domínio público |

## Regras que valem para os três
- Nenhuma imagem gerada por IA. As fotos são do Bruno, e o tratamento (linha, ponto ou grão) é calculado em cima delas. A torre e o rei da Gravura são modelos 3D construídos por código e gravados com a mesma linha.
- Duas famílias de letra e três tamanhos por peça, no máximo, sem contar a assinatura e o numeral ou sinal gigante. As folhas de marca, do plano do cliente, da partida comentada e da assinatura ao lado da marca do cliente fogem da regra de propósito.
- Cores chapadas, sem brilho, degradê ou moldura.
- Margem de texto de 68 px em 1080 x 1350. A grade do Instagram corta 34 px de cada lado.
- A checagem automática (`checa.py`) acusa texto a menos de 40 px da borda e colisão de texto. A margem de 68 px é a regra do desenho.
- Nas peças "ao lado da marca do cliente", Gilda Display, Marcellus e Jost são só o exemplo da letra de cada cliente fictício. Não fazem parte da marca.

## O que ainda falta
- Escolha do modelo e aprovação da ideia central ("Seu nome é o rei. A torre joga por ele.").
- Abrir os PSDs no Photoshop. Até aqui foram conferidos por programa.
- Consulta de marca no INPI. A busca feita foi só na internet.
- Depois da escolha: trocar no `CLAUDE.md` as regras antigas de preto com dourado, Cinzel e Playfair.
