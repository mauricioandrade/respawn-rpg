# Documento do jogo

Título provisório: **Respawn**

## Em uma frase
Um frentista, um professor, um cara que joga o dia todo no PC e um que foge de agiota morrem no mesmo dia. Você escolhe um deles, ganha a classe que um Deus sem paciência decidiu e zera o jogo sozinho até o Rei Demônio.

## Pilares
1. **Um herói, uma campanha.** Quem você escolhe é quem você joga do começo ao fim. Sem grupo, sem troca.
2. **A vida antiga vira poder.** Toda habilidade nasce da profissão ou mania do herói.
3. **Vale zerar quatro vezes.** Mesmas regiões, com rotas, soluções de chefe e história próprias de cada um.

## Ciclo do jogo
Explorar → escolher rota → batalha por turnos → acampamento (salvar, melhorar) → chefe → nova região.

## Os heróis

| | Dodo (Douglas) | Binga | Daniel |
|---|---|---|---|
| Classe | Guerreiro | Mago | Invocador espiritualista |
| Na Terra | Professor | Frentista | Gamer que não sai de casa |
| Para quem | Primeira vez | Quem gosta de planejar | Quem quer desafio |
| Equipamento | Armadura de placas, espada, escudo com livro dourado, capa | Chapéu, túnica com murça, cajado de chama | Casaco longo com runas, contas espirituais, headset, grimório |
| Recurso | Autoridade (0 a 5) | Magia e estado Encharcado | Tilt (0 a 100) |
| No mapa | Empurra e quebra | Queima e ilumina | Manda o espírito atravessar |

### Dodo: aguenta e devolve
- **Espadada:** dano, +1 Autoridade.
- **Escudo:** reduz o dano do turno, +1 Autoridade se for atingido.
- **Reprovado** (3 Autoridade): dano alto, maior quanto menos vida o alvo tiver.
- Mais tarde: **Silêncio na Sala** (3 Autoridade, cancela o golpe anunciado), **Prova Surpresa** (atordoa), **Conselho de Classe** (acerta todos).

### Binga: prepara e explode
- **Jato:** dano baixo, deixa o alvo Encharcado.
- **Faísca** (magia): causa o dobro em alvo Encharcado e consome o estado.
- **Reabastecer:** recupera magia.
- Mais tarde: **Poça** (magia, dano baixo e encharca todos), **Barreira de Calor** (defesa que queima quem bate), **Tanque Cheio** (explode todos os encharcados).

### Daniel: controla o caos
- **Invocar** (magia): até 2 espíritos por 3 turnos. Eles atacam sozinhos e absorvem parte do dano.
- **Respira Fundo:** zera o Tilt e recupera magia.
- **Tilt:** sobe a cada golpe recebido e fortalece os espíritos. Em 100, ele perde o próximo turno.
- Mais tarde: **Lag** (magia, o golpe anunciado fica para o turno seguinte), **Suporte** (espírito que cura), **Carry** (gasta todo o Tilt num ataque só).

### Gustavo Grobau: erra com estilo (fase 6)
Arqueiro ruim de mira. Na Terra, vivia fugindo de agiota. Usa óculos aviador e nunca os tira.
- **Mira Torta:** antes de atirar, o jogo mostra se a próxima flecha vai certa ou torta. A torta ricocheteia: acerta outro inimigo ou volta fraca no mesmo. Nunca é sorteio escondido.
- **Dívida** (0 a 100): em 100, os agiotas aparecem na luta e cobram em vida.
- **Flechada:** dano, segue a Mira Torta e abate um pouco da Dívida.
- **Pega Emprestado:** a próxima flecha sai certeira e muito forte. Dívida +35.
- **Agora Vai, Uai:** gasta a ação mirando, e as próximas 2 flechas vão certas.
- Mais tarde: **Trem Desgovernado** (chuva de flechas tortas em todos), **Passa o Pix** (joga a Dívida no inimigo e os agiotas cobram dele).
- A definir: atributos, o que ele faz no mapa e a rota exclusiva.

## Combate solo por turnos
- 1 herói contra 1 a 3 inimigos.
- O herói tem **2 ações por turno**. É o que faz lutar sozinho ser interessante: dá para preparar e bater, ou bater e se proteger.
- **Intenção visível:** cada inimigo mostra o que fará no próximo turno. Perder tem que parecer erro seu, não azar.
- Um inimigo que perdeu a vez não pode perder a seguinte, para ninguém ficar travado a luta toda.
- Ações comuns: Atacar, Habilidade, Item, Defender. Fugir gasta o turno todo e não funciona em chefe.
- Dano: `max(1, poder * ataque / (ataque + defesa) * elemento * modo * variação)`, com variação de 0,95 a 1,05.
- Derrota: volta ao último acampamento com uma bronca do Deus. Não perde itens: o que gastou na luta perdida volta para a bolsa.

## Progressão
- Níveis 1 a 25, cerca de 5 por região. Nível controlado: inimigo muito abaixo dá pouco XP. Os números ficam em `data/campaign_config.tres`.
- Vida, magia e bolsa passam de uma luta para a outra. Vencer devolve um pouco; subir de nível recupera tudo.
- Habilidade nova ao fim de cada região e uma escondida na rota exclusiva.
- Equipamento: arma, roupa e uma *lembrança da Terra* (efeito único).

## Build e fusão (fase 5.5)
Vale para todas as classes.
- **Build:** o herói aprende mais habilidades do que pode levar. No acampamento, escolhe quais equipar (umas 4).
- **Fusão:** ter as habilidades X e Y libera a Z, sem perder as duas.
- Receitas feitas à mão, 3 ou 4 por herói, cada uma com efeito e piada próprios. Não é todo par que combina.
- O acampamento mostra a receita incompleta ("??? + Faísca"), para dar vontade de procurar a que falta.

Primeiras ideias, com nomes provisórios:

| Herói | X + Y | Z |
|---|---|---|
| Binga | Poça + Faísca | **Curto-Circuito:** o raio salta entre todos os encharcados |
| Dodo | Silêncio na Sala + Reprovado | **Expulso de Sala:** cancela o golpe anunciado e bate forte |
| Daniel | Invocar + Lag | **Espírito Bugado:** o espírito atrasa o inimigo a cada ataque |

## Zerar mais de uma vez
- Cada herói tem save próprio.
- Zerar com um libera uma lembrança para os outros.
- Zerar com os quatro libera o final verdadeiro.

## Fora do escopo
Grupo jogável, multiplayer, mundo aberto, criação de itens, personagens modelados em 3D, câmera livre, dublagem, mobile.
