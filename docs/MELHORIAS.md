# O que pode melhorar

Lista de propostas, em ordem de prioridade. **Só o que está marcado como feito foi aprovado.** O que for aprovado vira fase no `ROADMAP.md`. As respostas dos testadores (8c) podem mudar a ordem.

## Visual
O que se vê hoje, olhando o mapa e uma luta de cada região:

| # | O que se vê | Proposta | Tamanho |
|---|---|---|---|
| V1 (feita) | A mata, a vila e o deserto têm o mesmo pôr do sol, o mesmo lago e o mesmo castelo ao fundo. Na escola, o céu aparece por cima da parede | Céu, luz e neblina próprios de cada região, e teto ou penumbra nas salas fechadas | Médio |
| V2 (feita) | O herói tem 2 quadros parado e 3 de ataque. Os inimigos comuns e os chefes têm 4 e 5 | Folha de batalha do herói com 12 quadros ou mais, com pose de derrota e de vitória | Grande, são nove heróis |
| V3 (feita) | Na luta a câmera só treme | Aproximar no golpe forte, abrir na entrada do chefe e parar um instante no impacto | Pequeno |
| V4 (feita) | A lista de habilidades da luta é só texto | Usar os ícones da árvore na lista, e um ícone para o tipo de golpe que o inimigo anuncia | Pequeno |
| V5 (feita) | O deserto, a escola e a torre têm muito chão vazio | Mais objetos na frente e no fundo, poeira, folhas e brasas no ar, raio de luz nas janelas | Médio |
| V6 (feita) | A caminhada tem 2 passos | 4 passos por direção | Médio |
| V7 (feita) | O Rival usa a folha curta, a mesma do herói escurecida | Vem junto com a V2, porque ela sai da folha do herói | Junto com a V2 |

Começar por **V1, V3 e V4**: mexem no jogo inteiro sem redesenhar personagem. Depois a **V2**, um herói de cada vez, com prévia para aprovar.

Cuidados: medir os quadros por segundo numa placa de vídeo simples antes e depois da V1 e da V5; nada de clarão repetido; tremor e aproximação devem poder ser desligados nas opções.

## Mecânica
O combate já tem 2 ações, golpe anunciado, magia que se quebra, recurso próprio de cada herói, build, fusão, forja e árvore. Falta menos regra nova e mais participação durante a luta.

| # | Problema | Proposta | Tamanho |
|---|---|---|---|
| M1 (feita) | Depois de escolher a ação, o jogador só assiste | **No Ponto:** apertar o botão na hora do golpe dá um pouco mais de dano; na hora do golpe do inimigo, tira um pouco do que chega. Quem erra não perde nada, e dá para desligar | Médio, mais o balanceamento |
| M2 (feita) | Lutas comuns quase nunca derrotam ninguém, e a animação tem uma velocidade só | Opção de luta em 1x ou 2x | Pequeno |
| M3 | Não há onde rever o que cada inimigo faz | **Feito:** livro de criaturas, com golpes já vistos, pontos fracos e material (`LIVRO_DE_CRIATURAS.md`) | Médio |
| M4 | Zerar com um herói não muda a campanha do seguinte, fora as lembranças e o final verdadeiro | Desafios opcionais para quem já zerou, como enfrentar os chefes em sequência. O plano está em `DESAFIOS.md` | Médio |
| M5 | Na exploração, o herói anda, examina e abre passagem | Um uso da habilidade do herói por região, fora da rota dele, com um baú ou uma fala de prêmio. O plano está em `HABILIDADES_NO_MAPA.md` | Grande |

A proposta da M1, com os valores medidos, está em `NO_PONTO.md`.

Começar pela **M2**, que é barata, e depois a **M1**. A M1 deve ser medida como a árvore foi: o jogador simulado acerta parte das vezes, e a chance de vencer continua nas metas de `DIFICULDADE.md`.

## Balanceamento
- Ouvir os testadores da 0.6.0 (8c). As porcentagens de hoje vêm de um jogador simulado, não de gente.
- Com loja e forja completas, Binga, Rael, Mauricio e Pedro passam de 90% contra o Rei.
- Quem não gasta os pontos da árvore acha o jogo mais difícil que antes. Ver se o aviso na fogueira basta.

## Som
- A mesma música de luta toca nas cinco regiões. Uma variação por região já ajudaria.
