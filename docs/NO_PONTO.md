# No Ponto

**Aprovado em 01/01/2027: caminho A, 5% e 5%, ligado de fábrica.** É a parte 12b do `ROADMAP.md`.

## Em uma frase
Apertar o botão na hora em que o golpe acerta dá **um pouco mais de dano** no seu golpe e **um pouco menos** no do inimigo.

## Como funciona
- **Um aperto por golpe.** Só o primeiro conta, para não valer apertar sem parar.
- **O botão é o de confirmar:** Enter, E, Espaço o botão de baixo do controle ou o clique do mouse.
- **O sinal:** um anel fino se fecha no alvo e encosta nele na hora certa. Sem clarão.
- **A janela:** 0,20 segundo, de 0,15 antes do impacto a 0,05 depois. Em 2x ela continua com 0,20 segundo de relógio.
- **Acertou:** aparece "No Ponto!", com um som próprio.
- **Errou ou não apertou:** nada acontece. O golpe sai como hoje.
- **Nas opções:** "No Ponto < sim / não >".

| Vale em | Não vale em |
|---|---|
| Ataque básico e habilidade com dano, um aperto mesmo que acerte todos ou várias vezes | Cura, defesa, item, barreira e invocação |
| Golpe do inimigo que tira vida, junto com Defender | Veneno, sangramento, fogo do chão, espíritos e golpe extra da Provação |

## O valor
Medido com o jogador simulado de sempre, no nível e com as builds dos testes, contra o primeiro e o último chefe. Cada número é a média de vitórias dos nove heróis. "Acerta metade" quer dizer metade dos apertos, no ataque e na defesa.

| | Javali, Aventura | Javali, Provação | Rei, Aventura | Rei, Provação |
|---|---|---|---|---|
| **Hoje** | 86% | 47% | 47% | 24% |
| **5%, acerta metade** | 91% | 62% | 56% | 33% |
| **5%, acerta 8 em 10** | 93% | 70% | 65% | 38% |
| **5%, acerta todos** | 94% | 73% | 68% | 41% |
| 10%, acerta metade | 93% | 73% | 67% | 40% |
| 10%, acerta 8 em 10 | 96% | 82% | 78% | 53% |
| 10%, acerta todos | 97% | 87% | 83% | 62% |
| 15%, acerta metade | 95% | 80% | 76% | 53% |
| 15%, acerta todos | 98% | 95% | 92% | 78% |
| *Meta* | *75 a 90%* | | *40 a 55%* | |

- **Pouco já muda muito.** As lutas de chefe são apertadas, e 10% acertando metade já somam 20 pontos contra o Rei.
- **Ataque e defesa pesam igual:** 10% só no ataque ou só na defesa dão 58% contra o Rei, acertando metade.
- Foram 1.000 lutas por herói contra o Javali e 400 contra o Rei. Os chefes do meio não foram medidos.

A medição final, com os chefes das cinco regiões, está em `DIFICULDADE.md`.

## Os dois caminhos
**A. 5% e 5%, sem mexer nos inimigos (recomendado).** Quem acerta metade fica logo acima da meta, e quem acerta tudo ainda perde um terço das vezes para o Rei. Quem desliga joga exatamente o jogo de hoje. O ponto fraco: num golpe de 30 são só 1 ou 2 de dano, então a graça vem mais do anel, do som e do aviso do que do número.

**B. 10% e 10%, com os inimigos mais fortes.** Dá para sentir no número. Em troca, todos os chefes e lutas comuns das cinco regiões precisam ser acertados de novo, e quem desligar ficaria em desvantagem. Para ser justo, desligado teria de valer como acertar metade, sozinho.

O caminho A pode virar o B depois. O contrário joga trabalho fora.

## O que muda no código
Hoje `Battle.act` calcula o turno inteiro de uma vez, inimigos incluídos, e só depois a tela anima. Com o botão, o resultado depende do aperto:
- **Golpe do herói:** a tela anima até o impacto, vê se o aperto valeu e só então chama a regra, com essa informação na `BattleAction`.
- **Golpe do inimigo:** a vez deles passa a ser calculada um golpe por vez. Esta é a parte mais delicada, porque mexe no fim do turno.
- **Valores e janela** ficam em `data/combat_config.tres`. `core/` só recebe "valeu ou não", sem saber de botão nem de tempo.
- **Golpes rápidos:** o impacto vem de 0,22 a 1,06 segundo depois do começo do golpe do inimigo, e de 0,36 a 1,33 no do herói. Em 28 dos 156 golpes de inimigo e 6 dos 44 do herói são menos de 0,45 segundo. Nesses, e em 2x, o anel precisa começar antes do golpe para dar tempo de reagir.

## Em partes
1. **Regras e testes:** golpe um por vez e o bônus. Sem aperto, as simulações têm de dar os números de hoje.
2. **Tela:** anel, aviso, som, opção e uma lição curta na primeira luta. Sai uma versão para você testar o tempo do botão.
3. **Medição final** nas cinco regiões e a tabela em `DIFICULDADE.md`.

## Decidido
1. Caminho **A**: 5%, sem mexer nos inimigos.
2. Vem **ligado** de fábrica: quem não aperta não perde nada.
