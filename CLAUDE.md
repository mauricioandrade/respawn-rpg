# CLAUDE.md

JRPG solo em HD-2D: personagens em pixel art dentro de um cenário 3D com luz, sombra e desfoque reais. Clima inspirado no Tibia, combate por turnos.
História de isekai cômico: Binga, Dodo, Daniel, Gustavo, Serginho, Rael, Mauricio Joker, Anderson Cagnin e Pedro Polises (os seis últimos entram na fase 6) morrem na Terra. O jogador escolhe **um** deles e zera o jogo sozinho com ele até o Rei Demônio. Não existe grupo.

Leia antes de codar: `docs/GDD.md`, `docs/LEVEL_DESIGN.md`, `docs/DIFICULDADE.md`, `docs/HISTORIA.md`, `docs/ARTE.md`, `docs/ROADMAP.md`.

## Stack
- Godot 4 (última versão estável), GDScript com tipagem estática
- Sem backend, sem banco, sem multiplayer. Save local em JSON versionado (`user://`)
- Testes com GUT para as regras de combate
- Python em `tools/` só para gerar arte e simular combate

## Estrutura
```
core/       regras puras (combate, status, inventário, save). Não conhece Node nem cena
data/       Resources .tres: heróis, habilidades, inimigos, itens, diálogos
scenes/     world/, battle/, ui/, prologue/. Só apresentação e entrada do jogador
autoload/   GameState, SceneRouter, AudioBus
assets/     arte, fontes, som
tests/      espelha core/
tools/      gerador de pixel art e simulador de combate
```

## Regras
1. `core/` usa `RefCounted`/`Resource`, nunca `Node`. Dependências entram por `_init`.
2. Números de balanceamento ficam em `data/`, nunca no código.
3. Herói, inimigo ou habilidade novos = um `.tres` novo, sem `if` por nome de personagem.
4. O combate emite eventos (dano, status, morte); a cena de batalha só anima esses eventos.
5. Aleatoriedade passa por um RNG injetado com seed, para os testes serem determinísticos.
6. Comentários e textos do jogo em português; código e commits em inglês.
7. Commits convencionais, um assunto por commit (`feat:`, `fix:`, `art:`, `docs:`, `test:`).
8. Uma fase do roadmap por vez. Não adiante sistemas de fases futuras.
9. Nada de sprites, mapas, nomes ou músicas do Tibia. A inspiração é só de clima.

## HD-2D no Godot
- Escala: personagens a 24 px por unidade do mundo, texturas do cenário a 16 px por unidade
- Personagens: `Sprite3D`, `pixel_size = 1.0 / 24.0`, billboard só no eixo Y, filtro `Nearest`, `alpha_cut = discard`, `shaded = true`, projetando sombra
- Cenário: malhas simples (caixas, cilindros, `GridMap`) com texturas pequenas em `Nearest`
- Câmera fixa: FOV 26, inclinação de uns 7 graus, segue o herói só na horizontal, com leve atraso
- Luz: `DirectionalLight3D` baixa vinda do fundo, com sombra, e `OmniLight3D` nas lanternas
- `WorldEnvironment` com glow e tonemap ACES; desfoque de perto e longe em `CameraAttributesPractical`
- Interface em `CanvasLayer`, desenhada em 480x270 com escala inteira
- Referência de comportamento e aparência: `docs/prototipo-hd2d/`. É JavaScript, serve para consulta, não para portar linha a linha

## Pronto quando
- Testes de `core/` passam
- A cena abre sem erro nem warning
- O critério da fase em `docs/ROADMAP.md` foi conferido rodando o jogo
