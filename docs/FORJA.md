# Forja

**Desenho aprovado em 30/12/2026.** O que já está no jogo aparece no `ROADMAP.md`, fase 9. Os números são o ponto de partida da simulação e mudam com ela.

## Em uma frase
Os monstros deixam material, o ferreiro melhora a arma três vezes na campanha, e cada caminho dá uma vantagem e cobra um preço.

## O ferreiro: Téo Ferraz
Engenheiro da Terra, dono de oficina. Testou um gerador que todos disseram que ia explodir. Explodiu. Neste mundo ele se recusou a lutar, montou uma bigorna e descobriu que todo mundo que luta precisa dele.

**Aparência:** cabelo preto bagunçado, cavanhaque, casaco escuro comprido por cima de meia armadura de ferro vermelho, feita por ele e ainda sem terminar, com as engrenagens à mostra. O braço direito é todo de metal. Na palma e no peito, uma brasa de forja acesa, laranja. A referência é só de clima: nome, armadura e falas são nossos.

**Jeito:** convencido, rápido, dá apelido a todos e tem razão quase sempre. **É a única exceção à regra do mundo sério**, e tem motivo: ele também veio da Terra. A graça nunca é sobre a morte de alguém, e ele fica sério uma vez, na última forja.

### Primeiro encontro
Já está no jogo, em `data/dialogues/teo_encontro.tres`. Acontece uma vez, na primeira fogueira em que os dois conversarem. Ao trocar uma fala, mude aqui e lá.

1. Cuidado com a faísca, com o ferro quente e comigo. Nessa ordem.
2. A conversa da tabela.
3. Téo Ferraz, engenheiro. Da Terra, igual a você. Meu último gerador foi um sucesso por quatro segundos.
4. Aqui me chamaram para a guerra. Recusei e montei uma bigorna. Todo mundo que luta precisa de mim.
5. Os monstros deixam material bom para trás. Vá juntando. O que você tem na mão pode ficar muito melhor.

| Herói | Téo | Herói |
|---|---|---|
| Binga | Fogo no cajado e cigarro na boca. Você é um acidente de trabalho com chapéu. | Vinte anos de posto e só explodi uma vez. E você? |
| Dodo | Professor! Eu fui expulso de três escolas. Duas ainda têm o teto. | A terceira eu imagino. Senta direito. |
| Daniel | Fone de ouvido em mundo medieval. Finalmente alguém com prioridades. | Você tem tomada aqui? É sério. Você tem? |
| Gustavo | Óculos escuros à noite. Ou é estilo, ou é dívida. | Uai, moço, pode ser os dois. |
| Serginho | Você acabou de alinhar os meus martelos. Por tamanho. Eu me sinto invadido. | Estavam por cor. Por cor, moço. |
| Rael | Uma serra circular. No braço. E dizem que o exagerado sou eu. | Ela foi a única que nunca me deixou. |
| Mauricio | Um juiz. Tudo o que eu construí aqui é legal. Quase tudo. Aquilo ali, não olhe. | Já olhei. Conste nos autos. |
| Anderson | Um técnico! Diga que você lê o manual antes de abrir a máquina. | Leio depois, para saber o que sobrou. |
| Pedro | Quarenta quilos de braço para jogar baralho. O universo tem senso de humor. | E você pula o treino de perna! Dá para ver daqui! |

### Frases soltas
Uma por visita, em ordem, ao abrir a forja, em `data/dialogues/*_teo_*.tres`.

| Fogueira | Frases |
|---|---|
| 2E, escola | Pode olhar. Tocar custa um dedo. Seu, não meu. / O último que duvidou de mim virou aquele cabide ali. |
| 3E, deserto | Boa notícia: não explodiu. Má notícia: eu tinha apostado que ia. / O Cogu vende. Eu crio. Não conte a ele que eu disse isso. Pode contar. |
| 4E, torre | Eu poderia explicar como funciona, mas aí nós dois perderíamos tempo. / Eu não sou modesto. Já tentei. Era bom demais nisso também. |
| 5F, castelo | Se o Rei perguntar quem fez a sua arma, diga o meu nome. Soletre, se for preciso. / Metade da armadura está pronta. A outra metade é confiança. |

### Com a forja aberta
Em `data/forge/teo_forja.tres`.

| Quando | Fala |
|---|---|
| Forja I | Pronto. De nada. Pode admirar em silêncio. |
| Forja II | Ficou perfeito. Eu diria que é sorte de principiante, mas olha para mim. |
| Têmpera | Está quente. Também está bonito. Está quente e bonito, como o autor. |
| Troca de caminho | Mudar de ideia é sinal de inteligência. Eu não saberia: acerto de primeira. |
| Falta material | Genialidade eu tenho de sobra. Material, não. Volte com mais. |
| Têmpera ou troca longe do castelo | Isso pede fogo de verdade. Só na fogueira do castelo. Aqui eu derreto a bigorna. |

### Na terceira forja, sério
"Esta é a melhor coisa que eu já fiz. Eu fiz para alguém voltar para casa. Então volte."

## Materiais
Cada luta é vencida uma vez só, então a conta é fechada: ninguém repete luta para juntar material.

| Tipo | Quem deixa | Para que serve |
|---|---|---|
| **Couro Bruto** | Monstros da região 1 | Forja I |
| **Osso Negro** | Monstros da região 2 | Forja II |
| **Betume Vivo** | Monstros da região 3 | Forja III |
| **Alma** | Javali, Diretora e Verme, uma de cada | Só o caminho do Ofício, uma por forja |
| **Relíquia** | As treze criaturas opcionais | Têmpera e troca de caminho |

- Cada luta comum vale 1 material, não importa quantos inimigos tenha. Cada forja pede 4. O caminho de todo herói dá pelo menos isso, e a rota dá sobra.
- **Não usa moedas.** O Cogu já consome quase tudo o que a campanha rende, e assim a forja não disputa com a loja.
- As relíquias têm nome e desenho próprios, mas valem igual:

| Região | Relíquias |
|---|---|
| 1 | Chifre do Errante, Cabeça da Hidra, Escama da Última Reserva, Coração da Sentinela |
| 2 | Lente do Olho, Página do Grimório |
| 3 | Pistão do Lagarto, Lodo da Aberração |
| 4 | Selo do Mercador, Memória Engarrafada |
| 5 | Brasa do Senhor da Fornalha, Língua do Devorador, Coroa do Regente |

## Onde e quando
O Téo aparece ao lado da fogueira, com a bigorna.

| Fogueira | O que dá para fazer |
|---|---|
| 2E, sala dos professores | Forja I |
| 3E, deserto | Até a Forja II |
| 4E, torre | Até a Forja III |
| 5F, castelo | Têmpera e troca de caminho. Dá para fazer a forja que ficou para trás |

## Os três caminhos
O herói escolhe um na Forja I, e as seguintes fortalecem o mesmo.

| Caminho | I | II | III | Preço |
|---|---|---|---|---|
| **Fúria** | bate 3% mais | 5% | 7% | recebe 2%, 3% e 4% a mais de dano |
| **Guarda** | recebe 2% menos | 4% | 6% | bate 1%, 3% e 5% mais fraco |
| **Ofício** | muda o recurso do herói | mais | mais | um por herói, na tabela abaixo |

- **Daniel tem números próprios.** A Fúria vale também para os espíritos, que são quem mais bate. A Guarda dele cobra 1%, 2% e 3%, porque ele já bate pouco.
- **Têmpera:** gasta uma relíquia e corta o preço do caminho pela metade. Uma vez por arma.
- **Troca de caminho:** gasta uma relíquia, mantém o nível e perde a têmpera. Para o Ofício, precisa ter as almas. Quem sai do Ofício recebe as almas de volta.
- Quem não forja nada continua conseguindo zerar: nenhum inimigo muda.

## As 27 armas
| Herói | Arma | Fúria | Guarda | Ofício |
|---|---|---|---|---|
| Dodo | Espada | Lâmina Rubra | Lâmina do Bastião | Palavra Final |
| Binga | Cajado | Cajado da Fornalha | Cajado de Cinza | Cajado da Maré |
| Daniel | Grimório | Grimório da Ira | Grimório do Véu | Voz do Além |
| Gustavo | Arco | Arco do Fugitivo | Arco do Cerco | Corda Firme |
| Serginho | Estiletes | Presas Gêmeas | Fios da Sombra | Fio do Estoque |
| Rael | Serra | Serra Voraz | Serra de Ferro | Dente Fundo |
| Mauricio | Malhete | Malhete do Carrasco | Malhete do Tribunal | Peso da Lei |
| Anderson | Frascos | Bico Ardente | Bico Blindado | Bico Duplo |
| Pedro | Baralho | Baralho de Sangue | Baralho de Ferro | Marca d'Água |

### O Ofício de cada um
| Herói | I | II | III | Preço |
|---|---|---|---|---|
| Dodo | Começa a luta com 2 de Autoridade | 3 | 4 | 4 de magia máxima a menos |
| Binga | O golpe em alvo Encharcado causa 2% mais dano | 3% | 5% | 6 de magia máxima a menos |
| Daniel | Espíritos ficam 1 turno a mais | e batem 3% mais | 5% | Começa a luta com 40, 50 e 60 de Tilt |
| Gustavo | Nunca erra duas flechas seguidas | ricochete 10% mais forte | 20% | Começa a luta com 20 de Dívida |
| Serginho | Começa a luta com 2 latas | 3 | 4 | Pega no Fundo escapa de 4% a menos |
| Rael | Cada marca de sangramento tira 8,5% do ataque, e não 8% | 9% | 9,5% | Os golpes diretos saem 5% mais fracos |
| Mauricio | Os inimigos entram com 1 ano de Pena | 2 | 3 | 2 de magia máxima a menos |
| Anderson | A cada três Jatos, um repõe 2 doses | a cada dois | todos | Aguenta 2 efeitos bebidos, e não 3 |
| Pedro | Vê mais 1 carta do baralho | 2 | 3 | Embaralhar devolve 1 de magia, e não 3 |

A têmpera também corta estes preços pela metade. Só o do Anderson não tem metade: ele volta a aguentar 3 efeitos.

## Balanceamento
Hoje, com tudo da loja, o Pedro vence o Rei em 92% das lutas e o Mauricio em 90%. A forja não pode empurrar isso para 100%.

Metas em Aventura, no nível 20 e com a própria lembrança:
- Só a forja, sem loja: até 12 pontos acima de não comprar nada. Com têmpera, que pede uma criatura opcional, até 20.
- Forja e loja juntas: até 95%.
- Entre os três caminhos do mesmo herói: até 8 pontos de diferença, para nenhum ser a escolha óbvia. Ainda não fechou em todos, ver abaixo.

Se passar do teto, diminuem os números da forja. Os inimigos não sobem, para não punir quem não forja.

### Medido
Vitórias contra o Rei, em %, com a arma no último nível: sem loja / com tudo da loja. São 300 lutas por caso, então 5 pontos para cima ou para baixo são sorteio. `tests/simulation/test_forge_balance.gd` guarda as duas primeiras metas, com essa margem.

| Herói | Sem forja | Fúria | Guarda | Ofício | Fúria temperada | Guarda temperada | Ofício temperado |
|---|---|---|---|---|---|---|---|
| Binga | 63/87 | 73/89 | 64/85 | 74/90 | 78/89 | 72/87 | 77/89 |
| Dodo | 58/56 | 69/62 | 55/53 | 53/73 | 70/71 | 59/62 | 53/73 |
| Daniel | 48/62 | 54/62 | 48/77 | 57/75 | 63/69 | 52/79 | 62/87 |
| Gustavo | 48/81 | 63/85 | 53/75 | 55/75 | 69/86 | 57/81 | 48/78 |
| Serginho | 49/78 | 58/69 | 49/71 | 58/78 | 61/74 | 52/78 | 58/78 |
| Rael | 63/83 | 65/86 | 62/83 | 79/88 | 82/87 | 72/89 | 77/90 |
| Mauricio | 62/90 | 57/90 | 62/94 | 56/90 | 65/93 | 73/95 | 54/88 |
| Anderson | 53/71 | 57/73 | 47/78 | 54/72 | 67/80 | 54/79 | 54/72 |
| Pedro | 62/90 | 57/90 | 65/95 | 62/90 | 71/96 | 73/96 | 62/90 |

O que ainda fica em aberto, para acertar com quem joga:
- **Caminhos do mesmo herói:** com a loja, Daniel e Dodo ainda têm mais de 8 pontos entre o melhor e o pior.
- **Mauricio, Pedro e Anderson:** o Ofício fica igual a não forjar para o jogador simulado. Ele não planeja a Pena, as cartas que vêm nem as tintas a mais.
- **Serginho:** com tudo da loja, a Fúria rende 9 pontos a menos do que não forjar. Ele vive de escapar, e o preço pesa mais.

## Na tela
- A arma muda de cor e de forma por caminho, no mapa e na luta: vermelho na Fúria, azul-aço na Guarda, dourado no Ofício. O nível não muda o desenho. O grimório forjado do Daniel flutua na frente dele, e o fantasma acompanha a cor.
- O Anderson luta com frascos até a primeira forja. Dela em diante, dispara com a pistola de tinta.
- O leque forjado do Pedro tem cinco cartas, e a cor de cada uma continua no centro, porque vale na luta.
- A tela da forja mostra o antes e o depois, com vantagem e preço lado a lado, antes de confirmar.
- Os materiais aparecem na tela de vitória e na forja. Não ocupam a bolsa.

## No código
- `ForgeConfig`, `MaterialData` e `WeaponForge` em `core/progress/`; `WeaponPathData` e `WeaponData` em `core/combat/`, com um `.tres` por caminho em `data/forge/`. Sem `if` por herói.
- Os multiplicadores são os mesmos que as lembranças já usam. Só os Ofícios pedem regra nova, e cada regra serve a qualquer herói.
- O save guarda o caminho, o nível, a têmpera e quantas relíquias foram gastas. O que foi ganho sai da lista de lutas vencidas, então **campanhas antigas já chegam com o material**.

## Etapas
1. Regras, materiais, save e testes, sem tela. **Pronta.**
2. Téo: desenho, retrato, falas e o som do martelo. **Pronta.** As falas de forjar entram com a tela.
3. Tela da forja e armas do Binga, do Dodo e do Daniel. **Pronta.** O desenho está em `tools/armas.py` e `tools/materiais.py`.
4. Os outros seis heróis. Medir de novo. **Pronta.** O desenho está em `tools/armas_seis.py`.
5. **[sugestão]** Conquistas da forja. A roupa fica para depois.
