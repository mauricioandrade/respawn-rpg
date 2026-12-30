# Falas com os chefes e frases de batalha

As conversas ficam em `data/dialogues/` (`1h_meio`, `2g_meio`, `3g_meio`, `4g_meio_<herói>` e `5j_proposta_<herói>`). As frases curtas ficam em `data/battle_lines/`, e a chance de cada uma em `data/chatter_config.tres`. O retrato do Rival sai de `tools/rival.py`.

Limite de 120 letras por fala de chefe e de 45 por frase de batalha.

## 1. Conversas no meio da luta
As falas de chegada e de vitória continuam como estão. Estas tocam uma vez, quando o chefe cai para metade da vida. Na revanche, não repetem.

### Javali Flagelo (região 1)
Ele não fala. Aviso: "O Javali bufa, risca o chão com a pata e olha para você de outro jeito."

| Herói | Resposta |
|---|---|
| Binga | Calma, parceiro. Eu também acordo assim no turno da noite. |
| Dodo | Bufou para o professor? Isso vai para a agenda. |
| Daniel | Segunda fase. Eu sabia. Sempre tem segunda fase. |
| Gustavo | Uai, ficou bravo? Moço, eu nem cheguei a pedir emprestado. |
| Serginho | Está riscando o piso. Alguém vai ter que encerar isso. |
| Rael | Esse olhar eu conheço. É de quem vai embora sem explicar. |
| Mauricio | Conste nos autos: o réu bufou. |
| Anderson | Barulho novo. Barulho novo nunca é coisa boa. |
| Pedro | Isso! Respira! Agora solta tudo na próxima! |

### Diretora Espectral (região 2)
Diretora: "Cem anos nesta sala e ninguém nunca me interrompeu. Quem o senhor pensa que é?"

| Herói | Resposta |
|---|---|
| Binga | Alguém que também ficou depois do horário. Só que eu vou para casa. |
| Dodo | Um professor. A senhora também era, antes de trancar a porta. |
| Daniel | O aluno que ninguém queria no grupo. Hoje eu vim fazer sozinho. |
| Gustavo | Depende, moça. A senhora está cobrando alguma coisa? |
| Serginho | O cara que apaga a luz no fim. Já passou da hora. |
| Rael | Alguém que ficaria mais cem anos, se a senhora pedisse direito. |
| Mauricio | A defesa. E a defesa pede a palavra. |
| Anderson | A manutenção. Me chamaram há cem anos. Desculpa a demora. |
| Pedro | Seu novo personal! E a primeira lição é descansar! |

### Verme da Refinaria (região 3)
Ele não fala. Aviso: "O Verme se enrola na válvula, tenta girar e não consegue. Depois se vira para você."

| Herói | Resposta |
|---|---|
| Binga | Ele quer fechar o tanque. Eu já tentei fechar um posto assim, na raça. |
| Dodo | Ele não está atacando a válvula. Presta atenção, turma. Presta atenção. |
| Daniel | Espera. O chefe está fazendo uma missão. Eu sou o chefe dele? |
| Gustavo | O bicho está trabalhando, e eu aqui atrapalhando. Que vergonha. |
| Serginho | Ele está tentando arrumar. Eu conheço esse desespero. |
| Rael | Ele abraça e ela não abraça de volta. Eu sei, amigo. Eu sei. |
| Mauricio | Surge um fato novo. Pena que o réu não para de me morder. |
| Anderson | Rosca espanada. Não vai girar assim. Deixa eu chegar perto! |
| Pedro | Pegada errada! Eu te ajudo na próxima, mas para de me morder! |

### Rival (região 4)
O reflexo fala uma coisa e o herói responde.

| Herói | O reflexo | O herói |
|---|---|---|
| Binga | Lá embaixo, todo mundo vai embora. Você só abastece. | E alguém tem que ficar com a luz acesa. Eu gosto da luz acesa. |
| Dodo | Eles nunca te ouviram. Nem na última frase. | Um ouviu. Um já paga o ano inteiro. |
| Daniel | A culpa sempre foi do seu time, não foi? | Foi minha. Ó, falei. Nem doeu. Doeu um pouco. |
| Gustavo | Você corre bem. Já pensou em parar? | Já. É por isso que eu ainda estou aqui conversando. |
| Serginho | Está tudo torto lá fora. Aqui dentro, não. | Eu sei. Eu vou aprender a deixar uma lata torta. Uma. |
| Rael | Ninguém ficou. Eu fico. | Você só fica porque é um espelho, cara. |
| Mauricio | Você estudou tanto que esqueceu para quê. | Para ninguém ser condenado sem defesa. Nem eu, por você. |
| Anderson | Você conserta tudo, menos o que é seu. | Está na fila. Eu atendo por ordem de chegada. |
| Pedro | Você ajuda todo mundo. Quem segura a sua barra? | Boa pergunta. Hoje eu vou pedir ajuda. Amanhã! Prometo! |

### Rei Demônio (região 5)
Na terceira etapa ele já faz uma proposta para cada herói. Hoje ninguém responde. Passam a responder:

| Herói | A proposta | Resposta |
|---|---|---|
| Binga | Um posto só seu. E nunca mais o turno da noite. | E quem fica na bomba? Não. Eu quero é a minha folga. |
| Dodo | Trinta alunos, em silêncio. | Turma em silêncio não aprendeu. Só desistiu de perguntar. |
| Daniel | Um time que nunca erra. | E eu ia jogar com quem? Prefiro os que erram comigo. |
| Gustavo | Eu pago tudo. Você só fica me devendo. | Essa eu já ouvi, moço. Foi assim que começou. |
| Serginho | Um estoque onde nada sai do lugar. | Se nada sai, é porque ninguém entrou. Isso é triste. |
| Rael | Alguém que nunca vai embora. Está no contrato. | Se está no contrato, não é amor. Anota isso. |
| Mauricio | Um trono de juiz, para sempre. Sem prova, sem edital. | Sem concurso? O senhor me ofende. |
| Anderson | Máquinas que nunca mais vão falhar. | Agora eu sei que é mentira. |
| Pedro | Resultado sem treino. | Aí não é resultado. É filtro! |

Os generais ficam para depois: as provocações são suas, e só faltaria a resposta de cada herói.

## 2. Frases curtas de batalha
Aparecem em cima do herói, sem parar a luta. Para não cansar: uma por luta comum, no máximo duas em chefe, e nunca a mesma duas vezes seguidas.

| Herói | Começa a luta | Vida no fim | Interrompe um golpe | Vence |
|---|---|---|---|---|
| Binga | Completa ou só vinte? | Estou na reserva. | Bomba desligada. | Volte sempre. Mentira. |
| Dodo | Peguem o caderno. | Quem apagou a luz? | Silêncio na sala! | Aula encerrada. |
| Daniel | Vamos com calma. Mentira. | Cadê o suporte? | Lagou, foi? | GG. Fácil. Não foi. |
| Gustavo | Uai, precisa disso? | Moço, vamos conversar. | Suspende a cobrança! | Fica por conta. |
| Serginho | Vou organizar isso aqui. | Minha coluna, não. | Fora do prazo! | Tudo no lugar. |
| Rael | Vai doer. Em mim também. | Já sofri pior. Quinta-feira. | Não termina assim! | Adeus. Me escreve. |
| Mauricio | Está aberta a sessão. | Peço vista do processo. | Indeferido! | Cumpra-se. |
| Anderson | Qual é o defeito? | Pouca tinta. Pouca mesmo. | Trabalho cancelado. | Chamado encerrado. |
| Pedro | Aquecimento primeiro! | Só mais uma! | Quebrei a sua série! | Shape! |

## O que eu preciso de você
- Marcar qualquer fala que não parece com a pessoa.
- Bordões de verdade dos seus amigos, para trocar pelas frases curtas.
