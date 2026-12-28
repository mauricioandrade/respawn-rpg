# Loja do Cogu

**Já está no jogo.** Os números ficam em `data/items/`, `data/meals/`, `data/gear/` e `data/keepsakes/`; as falas, em `data/shops/cogu.tres`; e o que cada filial vende, em `data/shops/loja_1.tres` a `loja_5.tres`.

## O problema
Uma campanha rende perto de 2.200 moedas até a sala do general, somando as lutas opcionais e os baús. Antes só existia a poção, a 8 moedas: comprando tudo em toda parada, o jogador gastava umas 250.

## Quem é o Cogu agora
Continua sendo o cogumelo que segue o freguês do avô. Agora anda de capuz, lenço no rosto, mochilão e um casaco comprido cheio de bolsos. Quando o herói chega perto, ele abre o casaco e mostra a mercadoria. A inspiração é o mercador de jogo de terror, só o jeito: o desenho, o nome e as falas são nossos.

## Saudações
O capuz tapa a visão, e ele só reconhece o herói no meio da frase. `{nome}` é o herói escolhido.

### Na primeira loja, uma para cada herói
| Herói | Fala do Cogu |
|---|---|
| Binga | Olá, estranh... quero dizer, Binga! Apaga isso aí. Metade do estoque pega fogo. |
| Dodo | Olá, estranh... quero dizer, professor Dodo! Eu fiz a lição. Um lobo comeu. |
| Daniel | Olá, estranh... quero dizer, Daniel! Não, não dá para pular esta conversa. |
| Gustavo | Olá, estranh... quero dizer, Gustavo! Fiado, não. Não é pessoal. É um pouco pessoal. |
| Serginho | Olá, estranh... quero dizer, Serginho! Não arruma o casaco. A bagunça tem método. |
| Rael | Olá, estranh... quero dizer, Rael! Não estou te olhando assim. É o capuz. |
| Mauricio | Olá, estranh... quero dizer, doutor Mauricio! Tenho nota de tudo. De quase tudo. |
| Anderson | Olá, estranh... quero dizer, Anderson! O caixa travou. Não, não era a tomada. |
| Pedro | Olá, estranh... quero dizer, Pedro! A mochila? Quarenta quilos. Faço série com ela, sim. |

### Nas visitas seguintes, uma por vez, junto com as frases soltas que já existem
1. Olá, estranh... quero dizer, {nome}! Chega mais. Hoje o casaco está cheio.
2. Saudações, forast... opa, {nome}! É o capuz. Não enxergo nada daqui de dentro.
3. É perigoso ir sozinho! Leva isto. Leva, mas paga, {nome}.
4. Pssst. Ei, você. É, você, {nome}. Tem mais alguém aqui?
5. Alto lá, viajan... ah, é {nome}. Pode passar. Pode comprar, também.
6. O que vai levar, estr... {nome}! Desculpa. Está escrito assim no manual da franquia.
7. Quanto tempo, estranh... {nome}! Cinco minutos? Para o caixa, foi uma eternidade.
8. Bom dia, aventur... {nome}. A matriz manda chamar de aventureiro. Eu acho frio.

### Ao comprar
1. He, he, he... Obrigado, {nome}.
2. Boa escolha. Eu diria isso de qualquer uma.
3. Sem troca, sem devolução, sem testemunha.
4. Esse aí era o meu preferido. Todos são, até vender.

## O que ele vende
### 1. Para a bolsa: usa na luta
A bolsa passa a ter 4 espaços no total. Continuam no máximo 3 poções, porque com 5 o primeiro chefe fica fácil demais.

| Item | Preço | O que faz | Máximo | Desde |
|---|---|---|---|---|
| Poção | 8 | Cura 40% da vida | 3 | Região 1 |
| Chá de Boldo | 10 | Tira todos os estados ruins | 1 | Região 1 |
| Café (requentado) | 14 | Devolve 40% da magia | 2 | Região 2 |
| Rojão | 30 | Dano pequeno e interrompe quem está conjurando | 1 | Região 3 |

### 2. Marmitas: o bônus
Come na hora e vale pelas próximas 4 lutas. Só uma por vez: comer outra troca a anterior.

| Marmita | Preço | O que faz |
|---|---|---|
| Marmitex | 40 | 7% mais vida máxima |
| Pastel de Pimenta | 45 | Seus golpes batem 6% mais forte |
| Caldo de Mocotó | 45 | Você recebe 6% menos dano |
| Rapadura | 40 | 25% mais magia máxima |

### 3. Costura: melhora a lembrança da Terra
Cada lembrança pode ser melhorada duas vezes, por 150 e depois por 350 moedas. Cada costura deixa o efeito dela perto de um terço maior, a partir da segunda loja. É o gasto grande do jogo e reforça a escolha de build.

Ao costurar: "Pronto. Ficou melhor do que era. Se não ficou, também era melhor."

### 4. Peça única: uma por loja
Compra uma vez e vale até o fim da campanha. Dá para voltar e comprar depois.

| Loja | Peça | Preço | O que faz |
|---|---|---|---|
| 1, floresta | Moeda da Sorte | 80 | As lutas rendem 10% mais moedas |
| 2, escola | Bolso Costurado | 150 | Mais um espaço na bolsa, menos para poção |
| 3, deserto | Bota de Borracha | 180 | O chão em chamas machuca 30% menos |
| 4, torre | Vela Reserva | 250 | Na primeira queda, levanta com 25% da vida. Depois apaga para sempre. Não acende contra o Rei |
| 5, castelo | Receita do Avô | 300 | As poções curam 50% em vez de 40% |

## A conta
| Gasto | Moedas |
|---|---|
| Bolsa cheia em toda parada | perto de 400 |
| Uma marmita por região | perto de 210 |
| As duas costuras | 500 |
| As cinco peças | 960 |
| **Tudo** | **perto de 2.070** |

Quem faz todas as lutas opcionais compra tudo, com pouca sobra. Quem vai direto ao Rei tem que escolher.

## Quanto ajuda
Vitórias em Aventura contra o Rei, no nível 20 e com a própria lembrança. É `tests/simulation/test_shop_balance.gd`, com 200 lutas por casa.

| | Sem comprar | Uma marmita (Caldo) | Duas costuras | Tudo |
|---|---|---|---|---|
| Binga | 62% | 72% | 72% | 84% |
| Dodo | 53% | 67% | 66% | 58% |
| Daniel | 42% | 54% | 44% | 62% |
| Gustavo | 48% | 59% | 62% | 80% |
| Serginho | 46% | 58% | 51% | 73% |
| Rael | 64% | 78% | 74% | 78% |
| Mauricio | 62% | 78% | 70% | 90% |
| Anderson | 52% | 59% | 60% | 70% |
| Pedro | 62% | 78% | 68% | 92% |

- As marmitas saíram mais fracas que no rascunho: com 8 a 12%, uma sozinha valia uns 20 pontos contra o Rei.
- A Vela Reserva levava a luta contra o Rei a mais de 90%, porque quem perde costuma cair com ele quase no fim. Por isso não acende lá. Contra um general ela leva a 90% ou mais, mas é uma vez no jogo inteiro.
- "Tudo" inclui o chá e o rojão, que o jogador simulado gasta em hora ruim: é o que derruba o Dodo.
- Quem não compra nada continua conseguindo zerar: nenhum inimigo mudou.
