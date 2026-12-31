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
- **Um herói, uma campanha:** sem grupo e sem troca. Cada um tem prólogo, começo, passagem secreta e falas próprias, e um save separado.
- **Combate por turnos com 2 ações:** cada inimigo mostra o que vai fazer no próximo turno.
- **Build e fusão:** você leva até quatro habilidades e, na fogueira, junta duas para criar uma nova.
- **Três modos de dificuldade**, da história tranquila à Provação.

![Batalha](docs/capturas/batalha.png)
![Exploração](docs/capturas/mapa.png)

## Estado atual
Em desenvolvimento. A primeira região está completa e jogável do prólogo ao chefe com os nove heróis. Na segunda, a Vila do Recreio, também dá para ir do portão à Diretora Espectral, com três rotas divididas entre os heróis e uma habilidade nova para cada um. A terceira, o Deserto de Óleo Negro, está completa até o Verme da Refinaria, também com três rotas divididas e uma habilidade nova para cada herói. A quarta, a Torre dos Espíritos, está completa até o Rival, com mais três rotas e outra habilidade nova para cada herói. A quinta, o Castelo do Rei Demônio, está completa: três entradas, a última habilidade e o general de cada herói, o Rei Demônio em três etapas e a escolha do final. São dois finais por herói e um verdadeiro, para quem zerar com os nove. Falta o acabamento: ajustar a dificuldade com o que os testadores contarem. Veja o [roadmap](docs/ROADMAP.md).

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
- [Level design](docs/LEVEL_DESIGN.md)
- [Dificuldade e balanceamento](docs/DIFICULDADE.md)
- [Guia de arte](docs/ARTE.md)
- [História](docs/HISTORIA.md) (contém spoilers, inclusive dos finais)

## Créditos
- Fonte [Press Start 2P](assets/fonts/OFL.txt), licença OFL
- Testes com [GUT](https://github.com/bitwes/Gut), licença MIT
