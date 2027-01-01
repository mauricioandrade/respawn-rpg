# Roadmap

Meta da primeira versão jogável: fases 0 a 5, com a região 1 completa para um herói.

- [x] **0. Base.** Projeto Godot, pastas, cena de teste com luz, sombra, glow e desfoque, Binga em `Sprite3D`, GUT rodando.
  *Pronto quando:* o sprite aparece nítido, projeta sombra e o teste da fórmula de dano passa.
- [x] **1. Andar.** Salas 1A e 1D de `LEVEL_DESIGN.md`, com colisão, câmera e o Binga nas 4 direções.
  *Pronto quando:* dá para atravessar as salas sem travar em quina, a 60 quadros por segundo.
- [x] **2. Seleção.** Tela do mockup, herói e modo de dificuldade, um save por herói.
  *Pronto quando:* cada um dos três entra no mapa sozinho e o save volta certo.
- [x] **3. Regras de batalha.** Só `core/` e testes: 2 ações por turno, intenção do inimigo, os três recursos, os modos. Portar `tools/simular_combate.py`.
  *Pronto quando:* a simulação em GDScript fica a até 5 pontos das tabelas de `DIFICULDADE.md`.
- [x] **3.5. Mapa vivo.** Examinar pontos do mapa com a fala de cada herói, grama e lanternas que reagem.
  *Pronto quando:* os três heróis comentam todos os pontos das salas 1A e 1D.
- [x] **4. Tela de batalha.** Cena que anima os eventos de `core/`, com os quadros de ataque prontos.
  *Pronto quando:* dá para vencer, perder e fugir de uma batalha da região 1.
- [x] **4.5. Habilidades e efeitos.** Animação própria para cada habilidade e golpe, montada por dados, e a primeira habilidade "mais tarde" de cada herói.
  *Pronto quando:* toda habilidade e todo golpe da região 1 têm animação própria e as três novas funcionam em `scenes/battle/teste_habilidades.tscn`.
- [ ] **5. Fatia vertical.** Prólogo do Binga, salão do Deus, região 1 inteira, Javali de Musgo.
  *Pronto quando:* alguém que nunca viu o jogo termina sem ajuda.
- [x] **5.5. Build e fusão.** Escolher no acampamento quais habilidades levar e liberar fusões (ver `GDD.md`).
  *Pronto quando:* cada herói tem pelo menos uma fusão que funciona e a simulação continua dentro das metas com qualquer build.
- [x] **5.6. Tela de início.** Logo, cena do lago com os nove de costas e menu Continuar, Novo jogo e Sair.
  *Pronto quando:* o jogo abre nela, Continuar volta à campanha mais recente e Esc na seleção retorna.
- [x] **6. Dodo, Daniel, Gustavo, Serginho, Rael, Mauricio, Anderson e Pedro na região 1.** Prólogos e rotas exclusivas. O Gustavo entra do zero: regras da Mira Torta e da Dívida, seleção, falas nos pontos do mapa, roupa da Terra e balanceamento. O Serginho, o Rael, o Mauricio, o Anderson e o Pedro também: fechar as habilidades sugeridas no `GDD.md`, regras, seleção, falas, prólogo e balanceamento. **[sugestão]** Dividir em 6a (Dodo e Daniel), 6b (Gustavo e Serginho) e 6c (Rael, Mauricio, Anderson e Pedro), e deixar dois ou três heróis abrirem a mesma passagem, cada um do seu jeito.
  - [x] **6a. Dodo e Daniel:** prólogo da sala de aula e do quarto, início próprio, rota exclusiva com Silêncio na Sala e Lag. As fusões dos dois já podem ser criadas na campanha.
  - [x] **6b. Gustavo e Serginho:** regras da Mira Torta, da Dívida e do Estoque, prólogos do beco e do estoque, inícios próprios, rotas com Trem Desgovernado e Pilha de Refri, e as fusões Calote Geral e Queima de Estoque. A seleção agora anda de lado para caber todo mundo.
  - [x] **6c. Rael, Mauricio, Anderson e Pedro.** Em duas partes.
    - [x] **Parte 1, Rael e Mauricio:** regras de marcas, maldições e Rotação, prólogos da serraria e da mesa de estudos com escolhas de fala, inícios próprios, rotas com Corte Final e Prisão Preventiva, e as fusões Pé na Bunda e Trânsito em Julgado.
    - [x] **Parte 2, Anderson e Pedro:** regras de tintas, doses e cartas, prólogos da loja de impressoras e da academia, inícios próprios, rotas com Fórmula Verde e Mais Uma Repetição, e as fusões Tinta Preta e Chuva de Cartas.
- [x] **7. Regiões 2 a 5.** Uma por vez, jogáveis com os nove antes de passar para a próxima.
  - [x] **7a. Região 2, Vila do Recreio.** Em duas partes.
    - [x] **Parte 1:** magia que se interrompe, ajuda entre inimigos, veneno e proibições por etapa; quatro inimigos, a Diretora Espectral e as sete salas comuns, do portão à Diretoria, com falas dos nove.
    - [x] **Parte 2:** três rotas compartilhadas (Biblioteca, Laboratório e Quadra), uma habilidade nova por herói e o balanceamento final da região.
    - [x] **Fusões:** uma segunda fusão por herói, que usa a habilidade da rota da escola e pode ser criada na fogueira da Sala dos Professores.
  - [x] **7b. Região 3, Deserto de Óleo Negro.** Em duas partes.
    - [x] **Parte 1:** óleo e fogo no chão, inimigo que mergulha; cinco inimigos, o Verme da Refinaria e as sete salas comuns, da Diretoria ao tanque principal, com falas dos nove.
    - [x] **Parte 2:** três rotas compartilhadas (Casa das Válvulas, Poço em Chamas e Tempestade), uma habilidade nova por herói e o balanceamento final da região.
  - [x] **7c. Região 4, Torre dos Espíritos.** Em duas partes.
    - [x] **Parte 1:** escudo, sopro de magia, habilidade trancada e espelho; cinco inimigos, o Rival de cada herói, as sete salas comuns com falas dos nove e a música da torre.
    - [x] **Parte 2:** três rotas compartilhadas (Arquivo Morto, Elevador e Portaria), uma habilidade nova por herói e o balanceamento final da região.
  - [x] **7d. Região 5, Castelo do Rei Demônio.** Em quatro partes.
    - [x] **Parte 1:** cinco inimigos, a ponte, a Ala do Óleo, a fogueira com o mural e a Ala da Guarda, com falas dos nove e a música do castelo.
    - [x] **Parte 2:** os nove generais, um por herói, com golpes que tiram parte da vida, roubo de moedas e estados novos, e a sala deles, decorada para cada um.
    - [x] **Parte 3:** as três entradas (Portão, Fornalhas e Cripta), a última habilidade de cada herói, que vale uma vez por luta, e os generais medidos de novo.
    - [x] **Parte 4:** a antessala, o trono, o Rei Demônio em três etapas, a escolha entre voltar e ficar, os dezoito finais e o verdadeiro, que abre depois dos nove.
- [ ] **8. Acabamento.** Em três partes.
  - [x] **8a. Exportação:** pacotes de Windows e Linux por `tools/exportar.sh`, com ícone, instruções e licenças.
  - [x] **8b. Som.** Em três partes.
    - [x] **Batalha:** um som em cada efeito, mais dano, cura, estados, fim de luta e menu de batalha.
    - [x] **Mundo e menus:** passos por tipo de piso, passagens, baús, fogueira, lições, fusões, começo de luta, falas e todas as listas.
    - [x] **Música:** título, uma por região, luta e chefe.
  - [x] **Opções:** volume da música e dos efeitos, tela cheia (F11) e sair para o início. Esc abre em qualquer lugar.
  - [x] **Conquistas:** vinte na época, com aviso durante o jogo e tela própria no título (ver `GDD.md`).
  - [x] **Mais fusões:** duas novas por herói, com as habilidades das regiões 3 e 4 (ver `GDD.md`).
  - [x] **Lembranças da Terra:** nove, uma por herói, achadas na 2E ou liberadas ao zerar, e trocadas na fogueira.
  - [x] **Falas do caminho:** pensamentos na fogueira, recados dos outros heróis, a história do Cogu e a entrega da poção (ver `FALAS.md`).
  - [x] **Loja do Cogu:** visual de mercador, saudações por herói, itens de luta, marmitas, peças únicas e costura das lembranças (ver `LOJA.md`).
  - [x] **Falas na luta:** conversa com os cinco chefes no meio da luta e frases curtas dos heróis (ver `FALAS_CHEFES.md`).
  - [x] **Sons de batalha:** refeitos em estéreo e em camadas, três versões dos golpes comuns e um som para cada tipo de magia (ver `SONS.md`).
  - [x] **Vozes dos inimigos:** entrada e queda por família, e voz própria para os generais e os cinco chefes (ver `SONS.md`).
  - [x] **Som dos lugares:** dez fundos contínuos no mapa, com volume próprio nas opções (ver `SONS.md`).
  - [x] **Músicas novas:** Rei Demônio (cresce com as etapas da luta), Rival, finais e loja do Cogu (ver `SONS.md`).
  - [x] **Detalhes de som:** letra das falas com um tom por personagem, e sons próprios da compra, da marmita, da costura, da conquista e do balão de fala.
  - [x] **Tela de título nova:** masmorra em ruínas, com raios sobre o castelo do Rei, chuva e trovão.
  - [x] **Tom mais sério:** criaturas e golpes com nomes novos nas cinco regiões e nome inteiro na mira; nome do monstro na placa, em cima da barra de vida; falas de monstro sérias, com a piada só no herói; redesenhados o Lodo Devorador, o Corvo Carniceiro, o Javali Flagelo, o Condenado da Última Fila e o Olho do Exame; escurecidos os detalhes da Sentinela Esquecida, do Aríete de Betume, do Servo da Brasa e da Amortalhada.
  - [x] **Mundo sério, piada só no herói:** narrador, Deus, Cogu, os nove generais, o Rei Demônio (golpes, ofertas, carimbo de ferro, selo em brasa) e os quadros do castelo, as placas e os quadros da escola à torre, os nomes das conquistas e o modo difícil, que agora se chama Provação.
  - [x] **Controle:** analógico e direcional, Start nas opções e dicas com o nome do botão em uso.
  - [x] **Primeira luta explicada:** um aviso no turno 1 e, no turno 2, o herói conta a regra dele (ver `FALAS.md`).
  - [ ] **8c. Balanceamento com pessoas:** ajustar com o que os testadores contarem.
- [x] **9. Forja.** Os monstros deixam material e o ferreiro melhora a arma em três caminhos (ver `FORJA.md`). A 8c continua aberta, à espera dos testadores.
  - [x] **9a. Regras:** materiais, caminhos, save e testes, sem tela.
  - [x] **9b. Téo Ferraz:** desenho, retrato e falas.
  - [x] **9c. Tela da forja** e as armas do Binga, do Dodo e do Daniel.
  - [x] **9d. Os outros seis heróis** e a medição final.
- [x] **10. Árvore de habilidades.** Subir de nível dá pontos, e o jogador escolhe em que o herói é especialista (ver `ARVORE.md`).
  - [x] **10a. Regras:** pontos, ramos, save e testes, sem tela.
  - [x] **10b. Tela da árvore** e os ramos do Binga, do Dodo e do Daniel, com as Maestrias deles.
  - [x] **10c. Os outros seis heróis** e a medição.
  - [x] **10d. Inimigos mais fortes** a partir da região 2, com a campanha simulada de novo já com a árvore.

## Próximas fases (propostas, a decidir)
A lista completa, com o motivo de cada item, está em `MELHORIAS.md`.
- [ ] **11. Upgrade visual.** Só a primeira parte foi aprovada.
  - [x] **11a. Céu e luz** da mata, da vila, da escola e do deserto, no mapa e nas lutas.
  - [x] **11b. Câmera da luta,** ícones no menu, símbolos nos golpes e o anoitecer da torre.
  - [x] **11c. Heróis com mais quadros,** os nove, com derrota e vitória desenhadas.
- [ ] **12. Mecânica.**
  - [x] **12a. Luta em 2x,** nas opções. Só os golpes aceleram.
  - [x] **12b. "No Ponto",** o botão na hora do golpe. O desenho está em `NO_PONTO.md`.
  - [x] **12c. Livro de criaturas,** na fogueira e no título, com 50 páginas (ver `LIVRO_DE_CRIATURAS.md`).
  - [x] **12d. Fichas Trocadas:** lutas opcionais contra os generais dos outros heróis, depois do Rei (ver `DESAFIOS.md`).
  - [x] **12e. Fila dos Vencidos:** os seis grandes chefes em sequência (ver `DESAFIOS.md`).

## Primeiro prompt para o Claude Code
```
Você vai começar o desenvolvimento do Respawn, um JRPG solo em HD-2D feito em Godot 4.

Antes de qualquer código, leia CLAUDE.md e todos os .md de docs/. Depois olhe as imagens em docs/mockups/ e o protótipo em docs/prototipo-hd2d/index.html: ele é a referência de aparência, câmera e luz.

Nesta sessão, faça SOMENTE a fase 0 do docs/ROADMAP.md:
1. Se o git ainda não existir, inicie o repositório.
2. Crie o projeto Godot na raiz, com a estrutura de pastas do CLAUDE.md.
3. Monte scenes/world/teste_luz.tscn: chão, uma parede, uma lanterna, sol baixo vindo do fundo com sombra, glow e desfoque.
4. Coloque o Binga (assets/herois/binga.png) como Sprite3D, parado, projetando sombra.
5. Instale o GUT e escreva um primeiro teste em tests/, para a fórmula de dano do docs/GDD.md, implementada em core/.

Regras:
- Me mostre o plano em até 10 linhas e espere meu ok antes de criar arquivos.
- Use a arte que já está em assets/. Não recrie nem altere nenhum PNG.
- Não adiante nada das fases seguintes.
- Se algo em docs/ estiver ambíguo ou contraditório, pergunte em vez de supor.

Ao terminar: rode os testes, abra a cena para checar erros, me diga exatamente como conferir na tela, marque a fase 0 no ROADMAP e sugira os commits (convencionais, em inglês, um assunto por commit). Só faça commit depois que eu aprovar.
```

## Prompt para as fases seguintes
```
Leia CLAUDE.md e os docs ligados à próxima fase aberta do ROADMAP. Faça só essa fase.
Plano em até 10 linhas primeiro, espere meu ok. No fim: testes, como conferir na tela, ROADMAP marcado e commits sugeridos.
```

## 📚 Estudo: por que separar `core/` das cenas
É a mesma ideia da Clean Architecture. `core/` é o domínio: calcula dano sem saber que existe tela. A cena de batalha faz o papel do controller: recebe a entrada, chama a regra e mostra o resultado. `data/` funciona como um repositório de Records imutáveis. O ganho é rodar milhares de batalhas em segundos para balancear, sem abrir o jogo.
