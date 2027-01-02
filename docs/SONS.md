# Proposta para os sons

**As cinco partes estão no jogo.** As amostras saem de `referencias/scripts_sons/amostras.py` para `referencias/previa_sons/`.

## O que existia antes da parte 1
88 sons e 8 músicas, todos sintetizados do zero.

| Ponto | Medida | O que causa |
|---|---|---|
| Sons abafados | Os 88 são mono, a 22 kHz: nada acima de 11 kHz | Falta brilho e espaço perto da música, que é estéreo |
| Repetição | `conjura` está em 90 dos 278 efeitos | Magias diferentes começam iguais |
| Uma versão de cada | Só o tom varia 5% | O décimo golpe soa como o primeiro |
| Lugar sem som | Só a fogueira tem som contínuo no mapa | Floresta, deserto e torre só têm música e passos |
| Criaturas mudas | Nenhum inimigo tem voz | O dragão entra e cai em silêncio |
| Chefes iguais | Uma música para os cinco | O Rei Demônio toca a mesma do Javali |
| Finais | Usam a música do título | O fim da história não tem tema próprio |

## O que fazer, em ordem
### 1. Batalha com mais peso (feita)
- Refazer a síntese a 44,1 kHz, em estéreo, com camadas (movimento, impacto, resto) e um eco curto.
- Três versões dos golpes mais comuns, sorteadas.
- Trocar o `conjura` único por um para cada tipo de magia: fogo, água, sombra, luz, papel e tinta, metal, raio e natureza.

### 2. Voz das criaturas (feita)
- Um som de entrada e um de queda para 13 famílias: lobo, ave, gigante, réptil, óleo, inseto, osso, alma, papelada, pedra, máquina, demônio e diabrete. Os nove generais dividem uma voz, com fúria.
- Som próprio para os cinco chefes, também na troca de etapa. No Rival, o som do herói ao contrário.
- O som fica na ficha do inimigo (`.tres`), sem regra por nome.

### 3. Som do lugar (feita)
- Dez fundos: floresta, lago, pátio da escola, escola com relógio, deserto com bombas de óleo, casa das válvulas, tempestade, torre com sininho, ponte de lava e castelo com máquinas de escrever.
- Volume próprio nas opções, ao lado de música e efeitos.

### 4. Músicas novas (feita)
- Rei Demônio, com o motivo da batalha crescendo a cada etapa.
- Rival, com o tema da luta do avesso.
- Finais e a loja do Cogu.
- Lutas comuns: uma variação do tema por região.

### 5. Detalhes (feita)
- Letra das falas com um som e um tom por personagem: grave para o Rei, agudo para o Cogu, com eco para o Rival. Ficam em `letter_sound` e `letter_pitch`, na ficha de quem fala.
- Sons da loja, das marmitas, da costura, da conquista e do balão de fala.

## Vale a pena usar sons prontos?
Para golpes, metal, portas e passos, pode valer: gravação de verdade é difícil de imitar. Para magias, menus e músicas, não: a síntese combina com o pixel art e já tem a cara do jogo.

| Fonte | Licença | Uso aqui |
|---|---|---|
| Kenney | CC0: uso livre, crédito opcional | A melhor opção |
| Freesound | Cada som tem a sua | Só os marcados CC0 |
| Sonniss GDC | Livre dentro do jogo, mas parece proibir repassar os arquivos soltos | Evitar: o projeto fica num repositório no GitHub. Ler a licença oficial antes de qualquer uso |

Cada som de fora entraria numa lista de créditos com origem e licença.

**Sugestão:** seguir com a síntese melhorada. Se algum golpe ou passo ainda não convencer, trocar só aquele por um CC0.
