# Respawn

JRPG solo em HD-2D: personagens em pixel art dentro de um cenário 3D, com luz, sombra e desfoque reais.

Um frentista, um professor e um gamer morrem no mesmo dia. Você escolhe um deles, recebe a classe que um Deus sem paciência decidiu e zera o jogo sozinho até o Rei Demônio.

![Exploração em HD-2D](docs/mockups/hd2d.png)
*Captura do protótipo em JavaScript, a referência visual do jogo.*

## Os heróis

| | Classe | Na Terra | Estilo | Para quem |
|---|---|---|---|---|
| **Dodo** | Guerreiro | Professor | Aguenta e devolve | Primeira vez |
| **Binga** | Mago | Frentista | Prepara e explode | Quem gosta de planejar |
| **Daniel** | Invocador | Gamer que não sai de casa | Controla o caos | Quem quer desafio |

![Seleção de personagem](docs/mockups/selecao.png)
*Mockup da tela de seleção.*

## Como vai ser
- **Um herói, uma campanha:** sem grupo e sem troca.
- **Combate por turnos com 2 ações:** cada inimigo mostra o que vai fazer no próximo turno.
- **Feito para zerar três vezes:** as mesmas regiões, com rotas e história próprias de cada herói.

## Estado atual
Em desenvolvimento. As fases 0 a 4 estão prontas: você escolhe o herói e o modo de dificuldade, anda por duas salas da primeira região, examina o cenário e continua de onde parou, com um save por herói. Os inimigos aparecem no mapa e encostar neles abre a batalha por turnos, que dá para vencer, perder ou fugir. Cada habilidade tem animação própria. A próxima fase é a primeira região completa. Veja o [roadmap](docs/ROADMAP.md).

## Como rodar
Você precisa do [Godot 4.8](https://godotengine.org/download) (versão padrão, sem .NET) e de uma placa de vídeo com suporte a Vulkan ou Direct3D 12.

1. Clone o repositório:
   ```
   git clone https://github.com/mauricioandrade/respawn-rpg.git
   ```
2. No Godot, clique em **Importar** e escolha o `project.godot`.
3. Aperte **F5**, escolha o herói com as setas e Enter e ande com as setas ou WASD. A tecla **E** examina o que estiver por perto. Na batalha, setas escolhem, Enter confirma e Esc volta.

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
assets/     arte e fontes
tests/      testes das regras de core/
tools/      gerador de pixel art e simulador de combate (Python)
docs/       documentação e protótipo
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
