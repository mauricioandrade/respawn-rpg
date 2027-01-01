# Respawn: Sararīman-tachi no bōken

*"A aventura dos assalariados".* JRPG solo em HD-2D: personagens em pixel art dentro de um cenário 3D, com luz, sombra e desfoque reais.

Nove trabalhadores brasileiros morrem de jeitos ridículos. Um Deus sem paciência carimba uma classe em cada um e devolve todo mundo para outro mundo. Você escolhe um deles e zera o jogo sozinho até o Rei Demônio.

![Tela de título](docs/capturas/titulo.png)

## Os heróis

| | Classe | Na Terra | Como luta |
|---|---|---|---|
| **Binga** | Mago | Frentista | Encharca o inimigo e depois acende |
| **Dodo** | Guerreiro | Professor | Aguenta, defende e devolve |
| **Daniel** | Invocador | Gamer que não sai de casa | Espíritos fortes e um Tilt para controlar |
| **Gustavo** | Arqueiro | Devia para todo agiota do bairro | A flecha pode sair torta, e a Dívida cobra em vida |
| **Serginho** | Ladino | Repositor de supermercado | Junta Estoque e gasta tudo em cortes |
| **Rael** | Guerreiro | Operador de serra | Serra circular e sangramento |
| **Mauricio Joker** | Juiz Carrasco | Servidor do tribunal e concurseiro | Condena, amaldiçoa e executa a sentença |
| **Anderson Cagnin** | Químico | Técnico de impressora | Mistura tintas para beber ou arremessar |
| **Pedro Polises** | Mago das Cartas | Personal trainer | A cor da carta decide o golpe |

![Seleção de personagem](docs/capturas/selecao.png)

## O jogo
- **Um herói, uma campanha:** sem grupo e sem troca. Cada um tem prólogo, começo, rotas, general e falas próprias, e um save separado.
- **Combate por turnos com 2 ações:** cada inimigo mostra o golpe que vem. Magia de inimigo pode ser interrompida, e cada herói tem um recurso só dele.
- **Build e fusão:** você leva até quatro habilidades e, na fogueira, junta duas para criar uma nova.
- **Árvore de habilidades:** a cada dois níveis, um ponto para gastar em três caminhos. Dá para refazer de graça.
- **Forja e loja:** os monstros deixam material para o ferreiro Téo Ferraz, e o Cogu vende itens, marmitas e peças únicas.
- **Três modos de dificuldade**, da História à Provação.
- **Teclado ou controle**, com o nome do botão certo na tela.

![Exploração](docs/capturas/mapa.png)
![Batalha](docs/capturas/batalha.png)
![Acampamento, com a forja e a loja](docs/capturas/acampamento.png)
![Árvore de habilidades](docs/capturas/arvore.png)

## O que já tem
**Versão atual: 0.6.0.** A campanha está completa, do prólogo ao final, com os nove heróis.

| Região | Chefe |
|---|---|
| 1. Beira do Lago e Ruínas | Javali Flagelo |
| 2. Vila do Recreio | Diretora Espectral |
| 3. Deserto de Óleo Negro | Verme da Refinaria |
| 4. Torre dos Espíritos | O Rival, a sombra do seu herói |
| 5. Castelo do Rei Demônio | O general do seu herói e o Rei Demônio, em três etapas |

- 65 salas, com rotas que só alguns heróis abrem
- 36 fusões, 108 melhorias na árvore e 27 armas, tudo dividido entre os nove
- Criaturas opcionais em todas as regiões, para quem quiser desafio
- 19 finais: dois por herói e um verdadeiro, para quem zerar com todos
- 22 conquistas e nove lembranças da Terra, que mudam o jeito de lutar
- Um livro com 50 criaturas, que se enche com o que você enfrenta e vale para todos os heróis
- Música, sons e arte feitos para o jogo, gerados por código em `tools/`

## O que pode melhorar
- **Dificuldade:** foi acertada com um jogador simulado. Falta ajustar com o que as pessoas que testam contarem.
- **Visual:** céu e luz próprios de cada região, heróis com mais quadros de animação, câmera que participa da luta e ícones no menu de batalha.
- **Mecânica:** apertar o botão na hora do golpe, luta em 2x e desafios para quem já zerou.

São propostas, ainda sem data. Os detalhes estão em [O que pode melhorar](docs/MELHORIAS.md), e o que já foi feito, no [roadmap](docs/ROADMAP.md).

## Como rodar
Você precisa do [Godot 4.8](https://godotengine.org/download) (versão padrão, sem .NET) e de uma placa de vídeo com suporte a Vulkan ou Direct3D 12.

1. Clone o repositório:
   ```
   git clone https://github.com/mauricioandrade/respawn-rpg.git
   ```
2. No Godot, clique em **Importar** e escolha o `project.godot`.
3. Aperte **F5**, escolha **Novo jogo**, o herói e a dificuldade com as setas e Enter, e ande com as setas ou WASD. A tecla **E** examina o que estiver por perto. Na batalha, setas escolhem, Enter confirma e Esc volta. Também dá para jogar com controle: analógico ou direcional anda, o botão de baixo confirma, o da direita volta e Start abre as opções.

## Como exportar
Instale os modelos de exportação no Godot (**Editor > Gerenciar modelos de exportação**) e rode:
```
tools/exportar.sh
```
Os pacotes de Windows e Linux saem em `build/`, com instruções para quem vai testar e as licenças. A versão vem de `config/version`, no `project.godot`.

## Testes
No editor, abra o painel **GUT** e clique em **Run All**. Pelo terminal, com o executável do Godot disponível como `godot`:
```
godot --headless --import
godot --headless -s addons/gut/gut_cmdln.gd
```

## Estrutura
```
core/       regras puras do jogo, sem depender de cena
data/       números de balanceamento e conteúdo
scenes/     mundo, batalha, interface e prólogos
autoload/   serviços globais
assets/     arte, fontes e som
tests/      testes das regras, das cenas e do balanceamento
tools/      geradores de arte e som em Python
docs/       documentação, capturas e protótipo
```

## Documentação
- [Documento do jogo](docs/GDD.md)
- [Roadmap](docs/ROADMAP.md) e [o que pode melhorar](docs/MELHORIAS.md)
- [Level design](docs/LEVEL_DESIGN.md)
- [Dificuldade e balanceamento](docs/DIFICULDADE.md)
- [Árvore de habilidades](docs/ARVORE.md), [forja](docs/FORJA.md) e [loja](docs/LOJA.md)
- [Guia de arte](docs/ARTE.md) e [sons](docs/SONS.md)
- [História](docs/HISTORIA.md) (contém spoilers, inclusive dos finais)

## Créditos
- Fonte [Press Start 2P](assets/fonts/OFL.txt), licença OFL
- Testes com [GUT](https://github.com/bitwes/Gut), licença MIT
