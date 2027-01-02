# Guia de arte

Estilo: **HD-2D**. A referência principal é o protótipo em `docs/prototipo-hd2d/` (`docs/mockups/hd2d.png` é uma captura dele).
`docs/mockups/selecao.png` vale para interface e seleção.

## Por que HD-2D
- Luz, sombra e profundidade vêm do motor. No 2D iluminado, no estilo Sea of Stars, a arte precisa ser preparada para reagir à luz.
- O cenário nasce de formas simples com texturas de 32 px, que o Claude Code consegue montar.
- O custo: câmera, colisão e desempenho em 3D dão mais trabalho que num mapa 2D.

## Medidas
| Item | Tamanho | Arquivo |
|---|---|---|
| Interface | 480x270 (4x = 1080p) | |
| Escala dos personagens | 24 px = 1 unidade | |
| Escala do cenário | 16 px = 1 unidade | |
| Texturas do cenário 3D | 32x32, repetidas | `docs/prototipo-hd2d/tex/` |
| Tile | 32x32 | `assets/tiles/base.png` |
| Caminhada | 80x96 por quadro, pé em y=91 | `assets/herois/<nome>.png` |
| Caminhada com roupa da Terra | 80x96 por quadro | `assets/herois/<nome>_terra.png` |
| Batalha | 128x96 por quadro, pé em y=91 | `assets/herois/<nome>_batalha.png` |
| Efeito | varia, em uma linha | `assets/efeitos/<nome>.png` |
| Retrato | 96x96 | `assets/retratos/<nome>.png`; com a roupa da Terra, `<nome>_terra.png` |
| NPC | 80x96 por quadro, em uma linha, pé em y=91 | `assets/npcs/<nome>.png` |
| Fonte | 8 px (Press Start 2P, licença OFL) | `assets/fonts/` |

## Tela de início
O logo e o subtítulo saem de `tools/titulo.py` para `assets/titulo/`. As letras de RESPAWN são desenhadas ali, com pena larga e relevo de ouro. O subtítulo usa a Jacquard 12 (licença OFL), que fica em `tools/fontes/` e não vai no jogo. O ícone é o R do logo e sai de `tools/icone.py`.

O fundo é `scenes/ui/title_backdrop.tscn`: os nove de costas num salão de masmorra em ruínas, com a tempestade e o castelo do Rei lá fora. Céu, raios, castelo, piso e corrente saem de `tools/titulo_fundo.py`. `Storm` sorteia um raio a cada 5 a 9 segundos. O clarão sobe uma vez e some devagar, sem piscar, por causa de quem é sensível à luz. Chuva e trovão usam o volume "Ambiente".

## Folha de batalha
Heróis (3328x96, 26 quadros), virados para a esquerda, de `tools/<nome>_luta.py`, com as peças comuns em `luta_longa.py`: 4 de guarda, 1 piscando, 3 de preparo, 2 de golpe, 2 de volta, 1 de dano, 4 canalizando, 2 soltando a magia, 4 de derrota e 3 de vitória. As armas forjadas têm a mesma folha, com o rastro na cor delas. O jogo ainda aceita a folha curta antiga (1152x96, 9 quadros) e reconhece cada uma pela proporção.
Inimigos (768x96), virados para a direita: só os 6 primeiros.

## Efeitos de batalha
- Folhas horizontais em `assets/efeitos/`, geradas por `tools/efeitos.py`, na mesma escala dos personagens. O que tem direção aponta para a direita.
- Cada animação é um `EffectData` em `data/effects/`, montado com peças (`EffectStep`): desenho, luz, fagulhas, tremor. Uma habilidade nova pode juntar peças de outras.
- Para ver tudo: abrir `scenes/battle/teste_habilidades.tscn` e apertar F6.

## Folha de caminhada (720x384)
Colunas: parado e mais 8 quadros andando. Linhas: baixo, esquerda, direita, cima. Uns 16 quadros por segundo; o pé toca o chão nos quadros 2 e 6.

## Tiles em `base.png` (8 colunas)
Linha 1: grama ×4 (a quarta tem flores), terra ×3, água. Linha 2: piso de pedra ×3, parede ×3, laje ×2.
O chão do protótipo é uma textura única (`tex/ground.png`) com as bordas já misturadas, gerada por `tools/texturas_3d.py`.

## Estilo
- Luz sempre do alto, à esquerda
- Contorno dos personagens na cor escura da própria roupa, não preto puro
- Rampas de 4 a 6 cores por material, definidas em `tools/pixelkit.py`
- Pontilhado só no cenário; personagens em cores chapadas
- Cor de identidade: Binga roxo e dourado, Dodo prata, azul e vermelho, Daniel grafite e verde-água, Gustavo verde e couro, Serginho laranja queimado e creme, Rael preto, couro e amarelo de máquina, Mauricio toga preta com bordô e dourado, Anderson jaleco branco com ciano, magenta e amarelo, Pedro azul-noite com forro âmbar
- Proporção de umas 3 cabeças de altura

## Traços que não podem sumir
- **Binga:** cabelo preto cheio com franja repicada, sem barba, chapéu de mago
- **Dodo:** topete, barba cheia e escura, ombreiras largas
- **Daniel:** cabelo crespo curto, testa alta, bigode e barba rala, contas e fantasma
- **Gustavo:** óculos aviador sempre, cabelo castanho curto para trás, barba cheia aparada, corrente, arco e aljava
- **Serginho:** cabelo preto bem curto, rosto cheio, barba preta rala, corpo mais gordinho, capuz laranja abaixado, dois estiletes
- **Rael:** careca, óculos retangulares pretos, barba cheia e comprida, sorriso aberto, corpo grande, avental de couro, serra circular, fivela de coração
- **Mauricio Joker:** cabelo preto curto com volume, óculos escuros sempre, bigode fino, antebraços tatuados, placa de militar, malhete-machado
- **Anderson Cagnin:** boné branco sempre, bigode fino e cavanhaque pequeno, corrente prateada, frascos e três cartuchos de tinta nas costas
- **Pedro Polises:** cabelo castanho escuro curto e penteado para cima, barba rala, sorriso largo, porte atlético, capa longa de gola alta, cartas vermelha, amarela e azul. Nunca usa chapéu

## Abertura
Deus, cliente, carro, texturas do posto e do salão e o bipe da bomba saem de `tools/abertura.py`. A bomba do posto é a mesma da região 1, só que nova.

A turma, o fantasma, as texturas e os sons da sala de aula e do quarto saem de `tools/prologos.py`.

Os cobradores, as caixas, as prateleiras, as bancas da feira, o alvo, o espantalho e os sons do beco e do estoque saem de `tools/beco_e_estoque.py`. As mesmas texturas servem aos prólogos e às salas do Gustavo e do Serginho. Os cobradores são capangas sem nome: o Tonho Strala, general do Gustavo, não aparece aqui.

A cliente e o marido, as toras, a serraria, o quarto de estudo, o posto da guarda, o tribunal e os sons deles saem de `tools/serraria_e_concurso.py`. A cliente e o marido são inventados, sem referência em ninguém.

Os três alunos, a impressora, a loja, a academia, o laboratório, a taverna, a engrenagem e os sons deles saem de `tools/impressora_e_academia.py`. Os alunos são inventados, sem referência em ninguém.

## Céu e luz de cada região
`scenes/world/ambience.tscn` tem o sol e a luz da frente. O resto (céu, neblina, lago, morros, castelo e partículas) é o fundo, uma cena de `scenes/world/backdrops/` escolhida em `Ambience.backdrop`. O palco da luta usa o mesmo fundo da sala, e `tests/world/test_ambience.gd` confere.

| Fundo | Onde | Clima |
|---|---|---|
| `mata` | Região 1 | Pôr do sol com nuvens, castelo longe |
| `vila` | 2A e 2B, luta em `battle_vila.tscn` | Noite de lua com neblina |
| `escola` | 2C a 2J | A mesma noite nas janelas, sem neblina dentro |
| `deserto` | Região 3 | Sol pálido, poeira e fumaça de óleo |
| `torre` | 4A, a entrada | Anoitecer, a última luz atrás das dunas |
| `entardecer` | Castelo, prólogos e título, onde não há outro por cima | O pôr do sol do protótipo |

- O castelo cresce de uma região para a outra.
- Sala fechada leva `props/dark_ceiling.tscn` em cima da parede, senão o céu aparece. As lâmpadas levam `lamp_glow.tscn`, e as janelas da escola, `moon_beam.tscn`.
- As cores do céu (`region_sky.gdshader`) são lineares: valores baixos já ficam claros na tela.

## Peças soltas do cenário
`scenes/world/props/scatter.gd` desenha muitas peças pelo custo de uma. Em cada sala da escola, do deserto e da torre há dois nós dele: `Pieces`, com as grandes postas à mão (`spots`: x, z, quadro e tamanho), e `Bits`, com as miudezas sorteadas dentro de uma área. No deserto elas só caem na areia. A Sala das Válvulas (3H) não tem nenhum dos dois.
- **Sem colisão:** peça grande fica fora das paredes invisíveis, atrás de onde o herói anda ou na frente, perto da câmera. Na frente, no máximo 1,4 unidade de altura, para não cobrir o herói.
- **Dunas:** a peça assenta sozinha na duna que estiver embaixo dela.
- **No ar:** `sand_wind.tscn` é a areia rasteira, `tumbleweed.tscn`, o mato que rola, `embers.tscn`, as brasas da refinaria, e `papers.tscn`, as folhas soltas da escola e da torre. O luar das janelas é `moon_beam.tscn` na escola e `tower_beam.tscn` na torre.
- **Desenhos:** `deserto_grandes.png`, `deserto_miudezas.png` e `mato_rolante.png` saem de `tools/deserto.py`; `escola_*`, `torre_*` e `papel_voando.png`, de `tools/pecas_soltas.py`.

## Ícones da luta
- **Habilidades:** 24x24, em `SkillData.icon`. Quem já tinha nó na árvore usa o mesmo desenho; os outros saem de `tools/habilidades.py` para `assets/habilidades/`. O menu mostra o da opção apontada.
- **Golpes dos inimigos:** `golpes.png`, um símbolo de 9x9 por `EnemyMoveData.Kind`: espada (golpe comum), explosão (forte), estrela (magia), caveira (deixa um mal ou leva algo) e cruz (ajuda os inimigos).

## Câmera da luta
Começa perto do chefe e abre, se aproxima com `EffectData.zoom` e dá um tranco nos golpes com `is_big`. "Câmera viva" nas opções desliga tudo isso, tremor incluído.

"Ritmo da luta" nas opções passa os golpes em 2x (`BattleScene.FAST_SPEED`). Menu, conversas, gritos de chefe, balões e fim de luta ficam no tempo normal.

## No Ponto
O anel (`PressRing`) fecha no alvo em meio segundo e encosta na hora do golpe. Amarelo enquanto espera, branco quando o botão veio no ponto e cinza quando veio cedo. Com 1x ou 2x, o tempo dele é o mesmo; golpe mais rápido que o anel espera por ele. A janela e os valores ficam em `data/combat_config.tres`.

## Região 1
Os chãos das salas, o Cogu (vendedor) e o fogo saem de `tools/regiao1.py`. O Lodo Devorador, o Corvo Carniceiro e o Javali Flagelo saem de `tools/inimigos_mata.py`, em 12 quadros; o Javali com o musgo seco é uma troca de cor. Os lobos saem de `tools/inimigos.py`, junto com a gosma e o corvo pequenos, que só aparecem nos finais. O Presa-Rubra tem desenho próprio.

As criaturas mitológicas (Minotauro Errante, Hidra da Água Morta e Dragão da Última Reserva) saem de `tools/mitologicos.py`, em quadros de 224x160 com o pé a 4 px da borda de baixo. A batalha e o mapa aceitam quadro de qualquer tamanho. O dragão tem também uma folha dormindo, de 2 quadros de 176x88, usada só no mapa.

**Quadros dos inimigos** (`scenes/battle/frame_set.gd`): a folha longa tem 12 e é a de todos os inimigos comuns, dos gigantes, da Diretora e do Rei Demônio: 4 parado, 5 de ataque (2 de preparo, golpe, 2 de volta), 1 de dano e 2 de derrota. A curta tem 6 (2, 3 e 1) e ainda serve aos rivais dos heróis de folha curta; nela, quem perde é girado inteiro. O jogo reconhece a folha pela proporção. As poses do meio são misturadas no próprio desenho por `tools/quadros.py`, a partir das poses-chave de cada inimigo.

Os inimigos da região 2 (Algoz do Corredor, Amortalhada e Carniçal da Cozinha) saem de `tools/inimigos_escola.py`, em 12 quadros de 192x144, junto com o Repetente antigo, que só aparece no final da escola do Dodo. O Condenado da Última Fila e o Olho do Exame, criatura opcional, saem de `tools/condenado_e_olho.py`. `tools/inimigos_regiao2.py` guarda só as peças que os outros geradores reaproveitam. A Diretora Espectral sai de `tools/diretora.py`, em 12 quadros de 248x188; na derrota ela some e sobra o vestido vazio.

Os chãos, as placas, os armários, as portas, os quadros e o retrato da Diretora saem de `tools/escola.py`. As lutas dentro da escola usam `scenes/battle/battle_escola.tscn`: cada sala escolhe o cenário no campo `battle_stage`.

Os inimigos da região 3 (Sanguessuga de Óleo, Aríete de Betume, Touro Acorrentado, Incendiário e Escaravelho de Guerra) e o Verme da Refinaria saem de `tools/inimigos_deserto.py`, em 12 quadros; cada um tem o seu tamanho. `tools/inimigos_regiao3.py` guarda só as peças que os outros geradores reaproveitam. O Besouro e o Escaravelho têm uma segunda folha, `besouro_quente.png` e `escaravelho_quente.png`, usada enquanto o fogo amolece o casco.

A areia das salas, a poça de óleo, a chapa enferrujada, o cacto, a ossada, o manômetro, as placas, a planta dos oleodutos e as peças das três rotas (portas, painel, bigorna, carroça e mala) saem de `tools/deserto.py`. As lutas do deserto usam `scenes/battle/battle_deserto.tscn`. O óleo e o fogo no chão da batalha são montados em `scenes/battle/floor_view.gd`, e os efeitos deles saem de `tools/efeitos.py`.

Os inimigos da região 4 (Alma Sem Chamado, Círio dos Mortos, Guardião da Cripta, Escriba do Juízo e Carcereiro das Almas) saem de `tools/inimigos_torre.py`, em 12 quadros. `tools/inimigos_regiao4.py` guarda só as peças que os outros geradores reaproveitam. O Rival sai de `tools/rival.py`, que escurece a folha de cada herói e põe um contorno azul: quem mudar um herói deve gerar o Rival de novo.

Os pisos, o tijolo, os guichês, a senha, as cadeiras, as portas, o placar, o espelho e as peças das três rotas (estantes, mesa, polias, painel, balcão e catracas) saem de `tools/torre.py`, junto com a lápide que marca quem o Guarda protege. As lutas da torre usam `scenes/battle/battle_torre.tscn`. As velas de chama azul são a cena `scenes/world/props/soul_candles.tscn`.

Os inimigos comuns da região 5 (Servo da Brasa, Muralha de Chifres, Ceifador de Plantão, Cobrador de Sangue e Capataz de Garras, com a versão do paletó em chamas) saem de `tools/inimigos_castelo.py`, em 12 quadros. `tools/inimigos_regiao5.py` guarda só as peças que os outros geradores reaproveitam. O piso, o basalto, as entradas, as baias, a cafeteira, os cartazes, o mural, as armaduras, o castelo ao longe e as peças das três entradas saem de `tools/castelo.py`. As lutas do castelo usam `scenes/battle/battle_castelo.tscn`.

Os três gigantes do castelo (Senhor da Fornalha, Regente do Abismo e Devorador de Nomes) saem de `tools/gigantes.py`, em 12 quadros de 224x160, com as mesmas regras das criaturas mitológicas.

As outras seis criaturas opcionais das regiões 1 a 4 (Sentinela Esquecida, Grimório Faminto, Aberração do Tanque, Lagarto de Combustão, Mercador de Óbitos e Ladrão de Lembranças) saem de `tools/criaturas.py`, em 12 quadros de 264 a 330 px de largura.

Os nove generais saem de `tools/generais_grandes.py`, em 12 quadros de 256x176, com o tigre, a garra de raiz e a carteira dos golpes deles; o Expedito, de `tools/generais.py`. O gelo, as estacas e o planeta dos golpes deles saem de `tools/efeitos_generais.py`. Os efeitos das últimas habilidades dos heróis saem de `tools/efeitos_castelo.py`. A Sala do General reaproveita texturas das outras regiões: cada filho de `Props/Decor` em `room_5h.tscn` tem o id de um herói, e só o de quem joga aparece.

O Rei Demônio sai de `tools/rei_demonio.py`, em três folhas de 12 quadros de 370x192, uma por etapa: Entrevista, de terno e capa; Hora Extra, em brasa; Contraproposta, já de uniforme. De lá saem também os dois retratos dele: com a coroa e, depois da derrota, sem ela. O Expedito e o retrato dele saem de `tools/generais.py`. Quando a cabeça passa da altura da placa, ela vai para o lado do inimigo. A antessala e o trono saem de `tools/castelo.py`, e a luta usa `scenes/battle/battle_trono.tscn`.

## Finais
O dragão, as placas, a lata torta, a muda, a mesa do posto e o relógio das 18:01 saem de `tools/finais.py`. Cada final é um `.tres` em `data/endings/`: ele pega emprestado o cenário de um prólogo ou de uma sala, sem inimigos nem interface, e põe as figuras dele por cima. O Expedito é inventado, sem referência em ninguém.

## Regerar
```
python3 -m venv .venv && . .venv/bin/activate
pip install -r tools/requirements.txt
./tools/gerar_tudo.sh
```
Quem retocar um sprite à mão deve tirá-lo do script, senão a próxima geração apaga o retoque.

## Falta criar
Animação de queda, ataque com roupa da Terra, demais NPCs, ícones.

## Som
Os sons de batalha e de menu saem de `tools/sons_batalha.py` para `assets/sons/batalha/`, e os do mapa, de `tools/sons_mundo.py` para `assets/sons/mundo/`. As peças de síntese ficam em `tools/sintese.py`. São sintetizados do zero, sem gravação de terceiros, e todos têm o mesmo volume percebido; a tabela `SOFTER` de cada arquivo diz quais ficam mais baixos.

- **Batalha:** 44,1 kHz, estéreo, em camadas (estalo, corpo e resto) e com o eco da tabela `ROOMS`. Os do mapa continuam em mono, a 22 kHz.
- **Versões:** golpe, golpe forte, golpe no herói, baque, corte, garras e mordida têm três cada. Use o `.tres` de mesmo nome, que sorteia uma, e não o `.wav`.
- **Magias:** o começo toca o som do tipo dela: `conjura_fogo`, `_agua`, `_natureza`, `_sombra`, `_luz`, `_papel`, `_metal` ou `_raio`.
- **Vozes:** saem de `tools/sons_vozes.py` para `assets/sons/vozes/`. Cada família e cada chefe tem uma ficha em `data/voices/`, com entrada, fúria (troca de etapa) e queda, e o inimigo aponta para ela em `EnemyData.voice`. A do Rival é o som do herói ao contrário. O teste recusa inimigo sem voz.
- **Fundo:** saem de `tools/sons_fundo.py` para `assets/sons/fundo/`, em OGG de 40 s que repete sem emenda. Cada sala diz o seu em `Room.ambience` (o padrão é floresta). Toca no canal `Ambiente`, segue de sala em sala e para nas lutas.
- **Efeito:** o som fica na peça (`EffectStep.sound`), então toca junto com o desenho dela. Uma habilidade nova escolhe os sons no próprio `.tres`. O teste recusa efeito sem som.
- **Resultado:** dano, cura, estados e fim de luta têm sons próprios, tocados por `battle_scene.gd`.
- **Passos:** cada sala diz o som do piso em `Room.step_sound`. O padrão é grama.
- **Listas:** toda tela de escolha usa `MenuSounds`.
- **Quem toca:** `AudioBus.play(som, volume)`, no canal `Efeitos` de `default_bus_layout.tres`. Um limitador na saída impede que muitos sons juntos estourem.
- **Música:** sai de `tools/musica.py` para `assets/musica/`, em OGG (precisa do pacote `soundfile`). Cada tema é uma lista de acordes e notas escrita no próprio arquivo, sem melodia de terceiros, e repete sem emenda: no import, `loop` fica ligado. `AudioBus.play_music` toca no canal `Musica`, mais baixo que os efeitos. O volume que o jogador escolhe em `Settings` é somado ao de cada canal.
- **Lutas comuns:** uma por região (`batalha_1` a `batalha_5`), de `tools/batalhas.py`. A melodia é a mesma; mudam os instrumentos, o ritmo e, no deserto, a escala. O cenário da luta diz a sua em `BattleScene.music`.
- **Temas:** chefe (mi menor, mais rápido ainda), título (o motivo da batalha em tom maior), região 1 (flauta e harpa), região 2 (valsa de caixinha de música), região 3 (palheta e tambor de mão), região 4 (música de sala de espera, com coro e o sininho da senha) e região 5 (marcha com batida de máquina de escrever). Os do mapa são mais baixos que os das lutas.
- **Rei Demônio:** três versões do mesmo tamanho (`rei_1` a `rei_3`), uma por etapa em `EnemyPhaseData.music`. `AudioBus.change_music` passa de uma para a outra no mesmo ponto. Um inimigo sem etapas pode ter a sua em `EnemyData.music`.
- **Outras:** Rival (a da batalha do avesso, em `EnemyData.music`), finais (o tema do título bem devagar) e loja do Cogu. `AudioBus.cross_music` entra e sai da loja sem corte.
- **Quando toca:** cada sala diz a sua em `Room.music`; ela segue de sala em sala e, depois da luta, volta de onde parou. A do chefe toca quando há um inimigo com `is_boss`. A abertura não tem música.

As nove lembranças da Terra (64x64), a caixa de achados e perdidos e a flanela que aparece na luta saem de `tools/lembrancas.py`.

Os quatro recados dos outros heróis e a poção embrulhada saem de `tools/recados.py`.

O Cogu tem 6 quadros de 112x96 em `tools/regiao1.py`: respira, pisca, abre o casaco e mostra a mercadoria. Os ícones da loja, de 40x40, saem de `tools/loja.py`.
