# Dificuldade

Duas escolhas independentes: **quem** você joga e **em que modo**.

## Modos
| Modo | Vida do inimigo | Dano do inimigo | Extra |
|---|---|---|---|
| História | x0,85 | x0,75 | Se perder, pode tentar com 20% a mais de vida |
| Aventura | x1 | x1 | Padrão |
| Provação | x1,05 | x1,03 | Chefes com um golpe a mais, o acampamento só recupera até 70% |

Dá para baixar o modo a qualquer momento. Subir, só em campanha nova. A Provação já vem liberada.

## Valores iniciais: chefe da região 1
Nível 5, com 3 poções que curam 40%. A bolsa não leva mais que 3: com 5, o chefe passa de 90% de vitória até na Provação para o Dodo e o Daniel.

| | Vida | Magia | Ataque | Defesa |
|---|---|---|---|---|
| Dodo | 110 | 20 | 24 | 24 |
| Binga | 96 | 60 | 36 | 14 |
| Daniel | 109 | 52 | 27 | 17 |
| Gustavo | 104 | 30 | 31 | 18 |
| Serginho | 106 | 40 | 27 | 17 |
| Rael | 102 | 30 | 29 | 17 |
| Mauricio Joker | 100 | 22 | 27 | 17 |
| Anderson Cagnin | 96 | 24 | 27 | 16 |
| Pedro Polises | 96 | 22 | 27 | 16 |
| Javali Flagelo | 240 | | 30 | 18 (poder 36, Investida x2 a cada 3 turnos) |

**Musgo seco:** quando o Binga encharca o Javali e queima, a defesa cai de 18 para 13 naquele turno e no seguinte. **Golpe a mais (Provação):** Coice, poder 4, junto de cada golpe.

## Resultado da simulação
4.000 lutas por casa, com um jogador que erra uma em cada quatro ações. Quem manda é `tests/simulation/`, que usa as regras do próprio jogo e aceita até 5 pontos de diferença desta tabela. O `tools/simular_combate.py` foi o rascunho inicial e não conhece o musgo seco nem o Coice.

| | História | Aventura | Provação |
|---|---|---|---|
| Dodo | 100% | 87% | 49% |
| Binga | 100% | 89% | 53% |
| Daniel | 100% | 80% | 32% |
| Gustavo | 97% | 86% | 61% |
| Serginho | 100% | 89% | 47% |
| Rael | 100% | 92% | 68% |
| Mauricio Joker | 100% | 89% | 35% |
| Anderson Cagnin | 100% | 83% | 27% |
| Pedro Polises | 100% | 83% | 49% |

As vitórias levam de 7 a 12 turnos. É uma conta de primeira tentativa e só cobre este chefe; gente de verdade vai aprender e se sair diferente. Serve para começar perto do lugar certo, não para substituir teste com pessoas.

## Builds
`tests/simulation/test_builds.gd` luta contra o Javali com todas as builds que enchem os espaços, já com as fusões e a habilidade da rota da região 1. São 1.500 lutas por casa. Limites: 74 a 96% em Aventura e 15 a 75% na Provação.

| Build | Aventura | Provação |
|---|---|---|
| Dodo com as três | 79% | 45% |
| Binga sem Curto-Circuito | 88% | 52% |
| Binga sem Poça | 90% | 60% |
| Binga sem Reabastecer | 93% | 69% |
| Binga sem Faísca | 77% | 28% |
| Binga sem Jato | 79% | 25% |
| Daniel com as quatro | 84% | 45% |
| Gustavo com as quatro | 82% | 51% |
| Serginho com as quatro | 93% | 66% |
| Rael sem Pé na Bunda | 91% | 59% |
| Rael sem Corte Final | 88% | 53% |
| Rael sem Cantada | 91% | 57% |
| Rael sem Puxar a Corda | 95% | 72% |
| Rael sem Corte Serrado | 78% | 31% |
| Mauricio, a melhor das 15 | 95% | 67% |
| Mauricio, a pior das 15 | 85% | 22% |
| Anderson, a melhor das 5 (sem Vermelha) | 93% | 56% |
| Anderson, a pior das 5 | 76% | 24% |
| Pedro com as quatro | 93% | 71% |

Quem deixa espaço vazio pode ficar bem mais fraco: é escolha do jogador e não entra na conta. Para fechar a faixa, a Poça passou a custar 8 (era 10) e a ter poder 14 (era 8).

## O caminho até o chefe
`tests/simulation/test_region_path.gd` joga a região 1 inteira em Aventura, do nível 1 ao chefe, levando de uma luta para a outra o que sobrou. São 600 campanhas por herói. Supõe que o jogador vence todas as lutas, descansa no acampamento antes das ruínas, antes do Minotauro e antes do chefe e compra poção até ter 3, com as moedas que ganhou.

| | Pior luta comum | Presa-Rubra | Minotauro | Vence o chefe |
|---|---|---|---|---|
| Dodo | -19% de vida | -19% | -18% | 88% |
| Binga | -21% | -23% | -22% | 90% |
| Daniel | -21% | -21% | -20% | 79% |
| Gustavo | -24% | -16% | -20% | 85% |
| Serginho | -19% | -21% | -19% | 89% |
| Rael | -21% | -21% | -20% | 94% |
| Mauricio Joker | -19% | -20% | -20% | 88% |
| Anderson Cagnin | -16% | -22% | -19% | 81% |
| Pedro Polises | -19% | -22% | -19% | 85% |

Limites do teste: 25% nas lutas comuns, 30% na luta opcional da rota exclusiva, 35% nas duas lutas de elite (Presa-Rubra e Minotauro) e chegar ao chefe no nível 5. O Presa-Rubra passou a dar 24 de experiência (era 42), porque o Minotauro dá 20.

As duas criaturas opcionais ficam fora do teste. Medição à parte, 150 lutas por herói, em Aventura:

- **Hidra da Água Morta:** no nível 3 todos vencem e perdem de 17 a 27% da vida.
- **Dragão da Última Reserva:** no nível 5 vence de 0 a 11% das vezes; no 6, de 0 a 31%; no 8, de 35% (Anderson) a 93% (Binga); no 9, de 54 a 99%. Não dá para fugir dele.

## A árvore e os inimigos
A árvore dá pontos a todo mundo, e somava de 6 a 11 pontos nos chefes das regiões 2 a 5. Por isso os inimigos dessas regiões subiram, e as medições a partir daqui já contam com ela: um terço das campanhas simuladas segue cada ramo.

- **Chefes:** só mais vida, de 0 a 12%. O Rei, os Rivais e os generais têm uma vida para cada herói, então cada luta foi acertada sozinha.
- **Lutas comuns:** quase todas com 4 a 12% a mais de vida e 4 a 35% a mais de ataque. Só vida deixaria a luta mais longa, e não mais perigosa. O dano sobe menos que o ataque, por causa da defesa do herói.
- **Região 1** não mudou: até o Javali são só 2 pontos.
- Quem não gastar os pontos vai achar o jogo mais difícil do que antes.
- **O Rei do Rael tem um degrau:** de 645 para 650 de vida, a chance dele cai uns 20 pontos. Ficou em 645.
- **O Rael foi enfraquecido depois disso.** A build Corte Serrado, Textão, Deu Match e Sofrência vencia o Rei em mais de 90%, e mais vida derrubava antes as outras. Cada marca do Sangramento caiu de 8% para 7,5% do ataque, e o Textão passou a enfraquecer 10%, e não 25%. O Corte Final subiu de 8,5 para 10 por marca, para o começo do jogo não ficar mais difícil. O Rival e o Tokinho dele perderam um pouco de vida.

## Região 2
`tests/simulation/test_region_two_path.gd` joga a região nos três modos, 500 campanhas por casa. Cada herói chega no nível 6, com a habilidade da rota da região 1, a fusão e três poções. Na rota da escola ele aprende a segunda lição e na fogueira seguinte cria a segunda fusão, que passa a levar. O jogador simulado bate primeiro em quem prepara magia e erra uma ação em cada quatro. Aceita até 7 pontos de diferença.

| Vitória contra a Diretora | História | Aventura | Provação |
|---|---|---|---|
| Dodo | 100% | 75% | 25% |
| Binga | 100% | 75% | 38% |
| Daniel | 100% | 63% | 24% |
| Gustavo | 97% | 62% | 50% |
| Serginho | 100% | 65% | 22% |
| Rael | 100% | 62% | 41% |
| Mauricio Joker | 100% | 78% | 50% |
| Anderson Cagnin | 99% | 67% | 15% |
| Pedro Polises | 100% | 73% | 43% |

Em Aventura as vitórias levam de 11 a 17 turnos, e 20 com o Daniel. Ficam entre 62 e 78% com a combinação de habilidades do teste, para uma meta de 65 a 80%. Outras combinações passam disso: a mais forte de cada herói ganha de 76 a 93% (medido antes de as fusões de Daniel, Gustavo e Serginho enfraquecerem um pouco para a região 3). O Suporte caiu de 7% para 4% de cura por turno para a luta do Daniel encurtar, então sem o Carry ele fica bem mais fraco (17%). As lutas comuns custam até 25% da vida; a da rota e a do Carniçal, até 35%.

- **Concentração é parte da vida máxima.** Ao dar mais vida a um chefe, baixe a parte, senão o ataque básico deixa de quebrar a magia e a chance de vitória despenca.
- **O nível 9 vem no Carniçal**, a última luta antes da Diretora, com ou sem a rota. Subir de nível cura tudo, e isso compensa o acampamento de 70% da Provação.

| | Vida | Ataque | Defesa |
|---|---|---|---|
| Condenado da Última Fila | 53 | 26 | 13 |
| Algoz do Corredor | 68 | 27 | 14 |
| Amortalhada | 60 | 30 | 13 |
| Carniçal da Cozinha | 165 | 32 | 15 |
| Diretora Espectral | 485 | 38 | 17 |

## Região 3
`tests/simulation/test_region_three_path.gd` joga o caminho principal nos três modos, 400 campanhas por casa. Cada herói chega no nível 10, com as duas lições, as duas fusões e três poções, faz a rota da encruzilhada, aprende a terceira lição e encontra o Verme no nível 13. Depois da rota ele leva a habilidade nova. O jogador simulado espera o Verme mergulhar para acender o óleo e erra uma ação em cada quatro. Aceita até 7 pontos de diferença.

| Vitória contra o Verme | História | Aventura | Provação |
|---|---|---|---|
| Dodo | 98% | 65% | 29% |
| Binga | 98% | 63% | 39% |
| Daniel | 100% | 67% | 42% |
| Gustavo | 95% | 64% | 42% |
| Serginho | 99% | 80% | 62% |
| Rael | 99% | 65% | 44% |
| Mauricio Joker | 99% | 68% | 38% |
| Anderson Cagnin | 98% | 59% | 34% |
| Pedro Polises | 99% | 70% | 51% |

A meta em Aventura é de 60 a 75%. O Serginho passa dela (80%), e o Anderson fica logo abaixo (59%).

Em Aventura as vitórias levam de 10 a 15 turnos, e 18 com o Serginho. As lutas comuns custam até 25% da vida; a da rota e o Escaravelho de Guerra, até 35%.

- **Nenhum golpe do Verme passa de 60% da vida**, nem a Emboscada saindo do fogo, que é o mais forte. O teste confere isso com os nove heróis no nível 13.
- **O fogo do chão** tira 4% da vida máxima do herói e 11 de cada inimigo por turno, durante 3 turnos.
- **As fusões pesam mais que as lições.** Carry, Calote Geral, Nome Limpo e Leve 3 Pague 2 perderam um pouco de força para Daniel, Gustavo e Serginho voltarem à meta. Isso também vale na região 2, que foi medida de novo.

| | Vida | Ataque | Defesa |
|---|---|---|---|
| Sanguessuga de Óleo | 68 | 27 | 15 |
| Aríete de Betume | 37 | 25 | 44 (13 no fogo) |
| Incendiário | 48 | 25 | 13 (cura 12% por turno no fogo) |
| Touro Acorrentado | 74 | 26 | 16 |
| Escaravelho de Guerra | 184 | 43 | 60 (15 no fogo) |
| Verme da Refinaria | 455 | 48 | 18 |

## Região 4
`tests/simulation/test_region_four_path.gd` joga o caminho principal nos três modos, 400 campanhas por casa, com o mesmo jogador simulado: ele erra uma ação em cada quatro. Cada herói chega no nível 14, com as três lições, as duas fusões e três poções. Ele passa pela rota dele, aprende a quarta lição e descansa antes da subida. A subida tem três lutas seguidas entre uma fogueira e outra, e ninguém sobe de nível no meio dela. O Rival aparece no nível 16. Aceita até 7 pontos de diferença.

| Vitória contra o Rival | História | Aventura | Provação |
|---|---|---|---|
| Dodo | 98% | 55% | 24% |
| Binga | 100% | 62% | 31% |
| Daniel | 99% | 59% | 24% |
| Gustavo | 97% | 60% | 26% |
| Serginho | 97% | 61% | 40% |
| Rael | 100% | 61% | 14% |
| Mauricio Joker | 100% | 56% | 18% |
| Anderson Cagnin | 99% | 64% | 22% |
| Pedro Polises | 100% | 60% | 18% |

A meta em Aventura é de 50 a 65%. Quem não erra nenhuma ação vence quase sempre: o Rival cobra atenção, não sorte.

Em Aventura as vitórias levam de 12 a 17 turnos, e 18 com o Daniel. As lutas comuns custam até 25% da vida; as das rotas e o Carcereiro das Almas, até 35%.

- **Nenhum golpe do Rival passa de 60% da vida**, nem o Espelho no máximo.
- **O Espelho** devolve 1,5 vez o último dano do herói, com um mínimo e um máximo. Terminar o turno com um golpe fraco, ou defender, é a resposta.
- A vida e o ataque do Rival mudam conforme o herói, porque cada classe tem um ritmo. A defesa é 20 para todos.

| | Vida | Ataque | Defesa |
|---|---|---|---|
| Alma Sem Chamado | 79 | 28 | 16 |
| Círio dos Mortos | 63 | 38 | 14 |
| Guardião da Cripta | 66 | 29 | 18 |
| Escriba do Juízo | 94 | 40 | 15 |
| Carcereiro das Almas | 248 | 68 | 20 |
| O Rival | 422 a 572 | 40 a 100 | 20 |

## Região 5
`tests/simulation/test_region_five_path.gd` joga a entrada de cada um, onde ele aprende a última habilidade, as duas alas e o general nos três modos, 400 campanhas por casa, com o mesmo jogador simulado. Cada herói chega no nível 17 com 120 moedas e descansa na fogueira da 5F antes da Ala da Guarda. Ninguém sobe de nível entre a fogueira e o Gerente; o nível 18 vem com a vitória sobre ele.

Em Aventura, as lutas comuns custam até 18% da vida e o Capataz, de 17 a 28%.

### Generais
Cada herói enfrenta só o próprio general, descansado, na fogueira da 5H. Vitórias do jogador simulado:

| Herói | História | Aventura | Provação |
|---|---|---|---|
| Dodo | 99% | 61% | 22% |
| Binga | 100% | 61% | 32% |
| Daniel | 100% | 62% | 28% |
| Gustavo | 98% | 54% | 30% |
| Serginho | 98% | 62% | 39% |
| Rael | 100% | 56% | 25% |
| Mauricio Joker | 99% | 58% | 18% |
| Anderson Cagnin | 99% | 54% | 12% |
| Pedro Polises | 100% | 59% | 22% |

A meta em Aventura é de 50 a 65%, e as lutas levam de 14 a 17 turnos. Os números já contam com a última habilidade, usada uma vez. Com a vida antiga dos generais, ela somava de 12 a 24 pontos, então a vida deles subiu.

Quem pula a entrada enfrenta o general sem essa ajuda, e vence só de 15 a 49% em Aventura. A fala de chegada na 5A avisa que uma das três cede ao jeito dele.

- **Os golpes tiram uma parte da vida do herói**, e não um valor fixo. Por isso a vida do general é o que regula a luta: ataque 50 e defesa 20 para todos.
- O golpe comum tira 18%. Os avisados tiram de 30 a 50%.
- **Uma porcentagem deixa a chance de vencer muito sensível:** 3% a mais de dano custam uns 20 pontos. Por isso o golpe extra da Provação tira só 0,4% da vida.

| General | Vida |
|---|---|
| Tarkrysio (Dodo) | 425 |
| Seu Completa (Binga) | 800 |
| Rito Jogos (Daniel) | 460 |
| Tonho Strala (Gustavo) | 632 |
| Vraunelas (Serginho) | 466 |
| Tokinho (Rael) | 540 |
| Bolsolauro (Mauricio) | 562 |
| Hepson (Anderson) | 535 |
| Cariri (Pedro) | 542 |

### Gigantes opcionais
Três lutas fora do caminho, que só começam quando o herói desafia. Não dá para fugir delas. Medição à parte, em Aventura, com 100 lutas por casa, vida cheia, três poções e a última habilidade. Vitórias nos níveis 18 e 20:

| Herói | Senhor da Fornalha | Devorador de Nomes | Regente do Abismo |
|---|---|---|---|
| Dodo | 27% e 63% | 63% e 85% | 76% e 89% |
| Binga | 93% e 96% | 96% e 100% | 46% e 71% |
| Daniel | 15% e 40% | 26% e 53% | 25% e 46% |
| Gustavo | 85% e 98% | 93% e 95% | 68% e 71% |
| Serginho | 77% e 91% | 74% e 92% | 80% e 81% |
| Rael | 96% e 97% | 90% e 99% | 94% e 97% |
| Mauricio Joker | 58% e 78% | 72% e 87% | 72% e 82% |
| Anderson Cagnin | 20% e 71% | 51% e 74% | 72% e 84% |
| Pedro Polises | 91% e 94% | 85% e 95% | 82% e 85% |

O Senhor da Fornalha fica no fosso da Ponte, na chegada. Quem o enfrenta logo ali, no nível 17 e ainda sem a última habilidade, tem bem menos chance: ele é para voltar depois.

- **Senhor da Fornalha:** derrama óleo e acende com o golpe forte. O fogo cura 1% da vida dele por turno.
- **Devorador de Nomes:** tranca a última habilidade usada e se cura com parte do dano que causa.
- **Regente do Abismo:** suga magia, derruba barreira e, com 40% da vida, proíbe itens.
- **Nenhum golpe deles passa de 60% da vida**, nem no Binga, o mais frágil. O teste confere isso no nível 17.

### Rei Demônio
`tests/simulation/test_king_fight.gd` joga a luta com cada herói no nível 20, descansado na fogueira da 5I, com três poções e a última habilidade. Vitórias do jogador simulado:

| Herói | História | Aventura | Provação | Vida do Rei |
|---|---|---|---|---|
| Dodo | 98% | 44% | 29% | 505 |
| Binga | 97% | 48% | 8% | 985 |
| Daniel | 98% | 47% | 26% | 545 |
| Gustavo | 91% | 46% | 33% | 740 |
| Serginho | 98% | 54% | 43% | 605 |
| Rael | 100% | 46% | 13% | 645 |
| Mauricio Joker | 100% | 39% | 20% | 670 |
| Anderson Cagnin | 99% | 51% | 12% | 690 |
| Pedro Polises | 100% | 49% | 28% | 660 |

A meta em Aventura é de 40 a 55%. O Mauricio fica logo abaixo (39%). As lutas levam de 14 a 21 turnos. O jogador simulado erra uma jogada a cada quatro; quem presta atenção aos avisos vence mais.

- **A vida muda com o herói** porque o dano dos nove é muito diferente. Os golpes e as etapas são os mesmos, em `data/enemies/rei/`; cada `data/enemies/rei_<herói>.tres` traz só a vida e a oferta daquele herói.
- **O Minuto Parado** não dá dano. É a folga de cada ciclo, para curar ou preparar o próximo golpe.
- **Os itens são proibidos na Hora Extra.** Vale entrar nela com a vida alta.
- **Quem perde** volta para a 5I com os itens que gastou. As moedas roubadas somem.

| | Vida | Ataque | Defesa |
|---|---|---|---|
| Servo da Brasa | 74 | 46 | 16 |
| Muralha de Chifres | 69 | 47 | 20 |
| Ceifador de Plantão | 72 | 46 | 16 |
| Cobrador de Sangue | 85 | 44 | 18 |
| Capataz de Garras | 265 | 82 | 64 (20 com o paletó em chamas) |
| Senhor da Fornalha | 625 | 60 | 19 |
| Devorador de Nomes | 655 | 60 | 18 |
| Regente do Abismo | 665 | 62 | 20 |

## Criaturas opcionais das regiões 1 a 4
Sete criaturas que só lutam com quem desafia, sem fuga. Vitórias em %, no modo Aventura, com vida cheia e três poções. Entre parênteses, os dois níveis medidos: quem arrisca cedo e quem volta mais tarde.

| Herói | Sentinela (6, 8) | Grimório (8, 10) | Olho (8, 10) | Aberração (11, 13) | Lagarto (11, 13) | Mercador (14, 16) | Ladrão (14, 16) |
|---|---|---|---|---|---|---|---|
| Dodo | 61, 76 | 70, 88 | 69, 87 | 68, 84 | 44, 70 | 40, 71 | 66, 87 |
| Binga | 84, 99 | 100, 100 | 60, 71 | 97, 98 | 98, 100 | 94, 100 | 85, 97 |
| Daniel | 67, 92 | 77, 95 | 30, 65 | 76, 93 | 60, 93 | 53, 87 | 24, 49 |
| Gustavo | 75, 89 | 72, 85 | 54, 72 | 51, 70 | 58, 83 | 78, 86 | 95, 96 |
| Serginho | 81, 95 | 85, 92 | 68, 91 | 62, 91 | 59, 91 | 93, 97 | 88, 100 |
| Rael | 84, 99 | 83, 95 | 71, 82 | 47, 83 | 56, 91 | 91, 100 | 96, 97 |
| Mauricio Joker | 88, 95 | 76, 92 | 53, 68 | 59, 92 | 52, 86 | 65, 90 | 79, 96 |
| Anderson Cagnin | 58, 84 | 25, 68 | 52, 81 | 21, 65 | 5, 64 | 23, 76 | 68, 94 |
| Pedro Polises | 82, 98 | 69, 93 | 71, 78 | 58, 85 | 71, 84 | 71, 95 | 83, 92 |

Nenhum golpe tira mais de 60% da vida (`tests/simulation/test_optional_creatures.gd`).

| Criatura | Vida | Ataque | Defesa | Experiência | Moedas |
|---|---|---|---|---|---|
| Sentinela Esquecida | 355 | 38 | 17 | 45 | 60 |
| Grimório Faminto | 415 | 41 | 17 | 80 | 70 |
| Olho do Exame | 455 | 42 | 16 | 80 | 70 |
| Aberração do Tanque | 590 | 48 | 18 | 110 | 90 |
| Lagarto de Combustão | 530 | 48 | 18 | 110 | 90 |
| Mercador de Óbitos | 560 | 53 | 19 | 130 | 110 |
| Ladrão de Lembranças | 615 | 54 | 19 | 130 | 110 |

## Fusões das regiões 3 e 4
`tests/simulation/test_late_fusions.gd` põe cada uma das 18 fusões numa boa combinação do herói, no nível 18, com três poções, em Aventura, contra o próprio general. As duas do Binga e a Black Friday são medidas no Mercador de Óbitos, no nível 14: contra o Vraunelas a Black Friday, que é para grupos, cai para 37% ou menos, e o Seu Completa quase não perde para combinações de água e óleo. São 420 lutas por casa, com a árvore. Limite: 45 a 97%.

| Fusão | Vitórias | Turnos |
|---|---|---|
| Vazamento | 88% | 11 |
| Maço Inteiro | 90% | 15 |
| Dever de Casa | 91% | 13 |
| Recuperação | 80% | 15 |
| Raid | 90% | 12 |
| Speedrun | 90% | 15 |
| Rolar a Dívida | 63% | 16 |
| O Fiador Fugiu | 85% | 16 |
| Lote Vencido | 64% | 20 |
| Black Friday | 58% | 29 |
| Churrasco | 56% | 16 |
| Textão | 65% | 16 |
| Liminar | 65% | 16 |
| Dívida Ativa | 60% | 16 |
| Impressão em Lote | 85% | 16 |
| Recarga Pirata | 75% | 18 |
| Drop Set | 66% | 15 |
| Treino Completo | 62% | 15 |

- **Nenhuma virou a única escolha boa.** Foram medidas as combinações de 4 habilidades de cada herói com as fusões novas, e perto de dois terços das que não as usam. As melhores antigas ganham de 58 a 87% dos generais, e as melhores com fusão nova, de 53 a 89%, fora as do Binga, que quase não vencem o Seu Completa.
- **Daniel e Pedro foram os que mais ganharam.** A melhor combinação do Daniel foi de 59 para 89%, e a do Pedro, de 61 para cerca de 70%.
- **Black Friday e as duas do Binga são para grupos.** Contra um chefe sozinho há escolhas melhores.
- Números que baixaram na medição: a força do Speedrun, o preço do Raid, o dano devolvido no Dever de Casa, o veneno do Lote Vencido e a força do Drop Set.

## Lembranças da Terra
As metas das regiões foram medidas **sem** lembrança. A coluna do general já conta com a árvore e a vida nova; a do Mercador é de antes. Quem leva uma joga mais fácil a partir da região 2. Porcentagem de vitórias em Aventura com a própria lembrança, sem ela e com ela: contra o próprio general no nível 18 (`tests/simulation/test_keepsakes_balance.gd`, 420 lutas) e contra o Mercador de Óbitos no nível 14 (250 lutas).

| Herói | Lembrança | General | Mercador |
|---|---|---|---|
| Binga | Flanela do Posto | 59 para 72 | 99 para 98 |
| Dodo | Caneta Vermelha | 81 para 90 | 46 para 60 |
| Daniel | Headset | 58 para 71 | 82 para 90 |
| Gustavo | Boleto Vencido | 71 para 81 | 86 para 94 |
| Serginho | Crachá do Mercado | 71 para 74 | 88 para 90 |
| Rael | Foto da Ex | 57 para 64 | 94 para 96 |
| Mauricio Joker | Carimbo | 58 para 75 | 86 para 93 |
| Anderson Cagnin | Cartucho Reserva | 58 para 81 | 70 para 70 |
| Pedro Polises | Garrafa de Whey | 55 para 75 | 95 para 97 |

- Com todos os heróis, a média sobe de 4 a 14 pontos contra os generais, e 20 com o Cartucho Reserva: os generais usam muitos estados ruins. Contra o Mercador, ele não muda nada.
- A primeira versão era mais forte, e seis baixaram: Caneta, Boleto, Crachá, Foto, Carimbo e Garrafa.

## No Ponto
Apertar o botão na hora do golpe dá 5% a mais no ataque e tira 5% do que chega. Os inimigos não mudaram, e as outras tabelas deste documento valem para quem joga sem ele. Aqui, a média de vitórias dos nove heróis em Aventura, pela parte dos golpes acertada na hora:

| Chefe | Sem apertar | Acerta metade | 8 em 10 | Todos | Meta |
|---|---|---|---|---|---|
| 1. Javali Flagelo | 86% | 91% | 92% | 94% | 75 a 90% |
| 2. Diretora | 69% | 80% | 84% | 87% | 65 a 80% |
| 3. Verme | 67% | 76% | 79% | 81% | 60 a 75% |
| 4. Rival | 60% | 70% | 76% | 79% | 50 a 65% |
| 5. Generais | 59% | 71% | 77% | 79% | |
| 5. Rei Demônio | 47% | 59% | 64% | 67% | 40 a 55% |

- **Na Provação**, acertar metade soma de 9 a 15 pontos: o Rei vai de 24% para 33%, e de 40% para quem acerta todos. História já ficava perto de 100%.
- **Passar da meta foi aceito:** é a recompensa de quem acerta, e o Rei ainda vence uma em cada três de quem não erra nenhum.
- As lutas da região 1 até o chefe continuam dentro dos limites com qualquer acerto.
- São as lutas dos testes de cada região, com `BattleSimulator.press_chance`. `tests/simulation/test_on_time_balance.gd` guarda os números do Rei.

## Fichas Trocadas
Vida de cada general contra cada herói, achada por medição: nível 20, três poções, árvore completa, modo Aventura, sem forja, lembrança nem No Ponto. Meta: 50 a 70% de vitória.

| General | Binga | Dodo | Daniel | Gustavo | Serginho | Rael | Mauricio | Anderson | Pedro |
|---|---|---|---|---|---|---|---|---|---|
| Seu Completa | — | 400 | 480 | 610 | 560 | 590 | 530 | 530 | 580 |
| Tarkrysio | 880 | — | 490 | 640 | 600 | 610 | 550 | 560 | 620 |
| Rito Jogos | 830 | 380 | — | 600 | 550 | 570 | 490 | 490 | 560 |
| Tonho Strala | 900 | 450 | 510 | — | 590 | 600 | 560 | 580 | 640 |
| Vraunelas | 700 | 380 | 450 | 520 | — | 530 | 460 | 480 | 520 |
| Tokinho | 880 | 420 | 470 | 470 | 550 | — | 510 | 570 | 480 |
| Bolsolauro | 890 | 420 | 510 | 660 | 630 | 610 | — | 580 | 620 |
| Hepson | 880 | 410 | 490 | 630 | 590 | 600 | 540 | — | 580 |
| Cariri | 780 | 400 | 490 | 610 | 510 | 600 | 510 | 510 | — |

- **Aventura:** as 72 lutas ficaram entre 49 e 69%, com 12 a 22 turnos (300 lutas cada).
- **Com a arma forjada até o fim,** no primeiro caminho: metade das lutas passa de 68%.
- **História:** de 88 a 100%. **Provação:** de 5 a 48%, com metade abaixo de 23%. Nestes três casos foram 60 lutas cada, então os extremos variam bastante.
- O Tarkrysio e o Tonho Strala se curam com as moedas que levam. Quem entra sem nenhuma moeda vence mais (de 84 a 90% contra o Tarkrysio nos três heróis medidos); de 200 a 3000, não muda nada.
- `tests/simulation/test_swapped_records_balance.gd` guarda as 72 entre 40 e 80%.

## Fila dos Vencidos
Quem chega ao fim em Aventura, com nível 20, árvore completa e três poções. Forjado é com a arma no último nível do primeiro caminho e a própria lembrança. São 150 tentativas por caso, então cada número pode variar uns 8 pontos.

| Herói | Sem forja | Forjado | Turnos |
|---|---|---|---|
| Binga | 31% | 51% | 37 a 41 |
| Dodo | 25% | 50% | 35 a 38 |
| Daniel | 29% | 52% | 33 a 35 |
| Gustavo | 35% | 61% | 36 a 42 |
| Serginho | 37% | 57% | 47 a 50 |
| Rael | 27% | 44% | 39 a 41 |
| Mauricio | 43% | 65% | 35 a 39 |
| Anderson | 41% | 65% | 40 a 42 |
| Pedro | 25% | 58% | 35 a 37 |

- A meta de 30 a 50% foi dividida entre os dois casos: sem forja perto de 30%, e a forja como recompensa.
- Quase todos caem no Rei. O Binga é a exceção: perde 4 em cada 10 tentativas no Verme.
- **História:** de 92 a 100% terminam. **Provação:** de 2 a 10% sem forja e de 12 a 37% forjado. Foram 60 tentativas por caso.
- `tests/simulation/test_queue_balance.gd` guarda os números com folga.

## Metas para as próximas regiões
| Região | Vitória no chefe (Aventura, primeira tentativa) | Turnos |
|---|---|---|
| 1 | 75 a 90% | 9 a 13 |
| 2 | 65 a 80% | 10 a 14 |
| 3 | 60 a 75% | 10 a 14 |
| 4 | 50 a 65% | 12 a 16 |
| 5 | 40 a 55% | 15 a 20 |

Batalha comum: 2 a 4 turnos e no máximo 25% da vida perdida.

## Regras de justiça
1. Golpe forte sempre é anunciado um turno antes.
2. Nenhum golpe tira mais de 60% da vida em Aventura.
3. Dificuldade vem de decisão, não de inflar a vida do inimigo.
4. Todo chefe pode ser vencido pelos três sem subir nível extra.
