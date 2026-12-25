# Dificuldade

Duas escolhas independentes: **quem** você joga e **em que modo**.

## Modos
| Modo | Vida do inimigo | Dano do inimigo | Extra |
|---|---|---|---|
| História | x0,85 | x0,75 | Se perder, pode tentar com 20% a mais de vida |
| Aventura | x1 | x1 | Padrão |
| Isekai Raiz | x1,05 | x1,12 | Chefes com um golpe a mais, sem cura completa no acampamento |

Dá para baixar o modo a qualquer momento. Subir, só em campanha nova. Isekai Raiz já vem liberado.

## Valores iniciais: chefe da região 1
Nível 5, com 3 poções que curam 40%.

| | Vida | Magia | Ataque | Defesa |
|---|---|---|---|---|
| Dodo | 110 | 20 | 24 | 24 |
| Binga | 96 | 60 | 36 | 14 |
| Daniel | 106 | 52 | 27 | 17 |
| Javali de Musgo | 240 | | 30 | 18 (poder 36, Investida x2 a cada 3 turnos) |

## Resultado da simulação
4.000 lutas por casa, com um jogador que erra uma em cada quatro ações (`tools/simular_combate.py`). O teste `tests/simulation/` repete a conta com as regras do jogo e aceita até 5 pontos de diferença.

| | História | Aventura | Isekai Raiz |
|---|---|---|---|
| Dodo | 100% | 88% | 52% |
| Binga | 100% | 76% | 31% |
| Daniel | 100% | 75% | 23% |

As vitórias levam de 7 a 12 turnos. O golpe a mais do Isekai Raiz ainda não entra na conta. É uma conta de primeira tentativa e só cobre este chefe; gente de verdade vai aprender e se sair diferente. Serve para começar perto do lugar certo, não para substituir teste com pessoas.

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
