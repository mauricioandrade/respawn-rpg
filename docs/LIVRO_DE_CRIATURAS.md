# Livro de Criaturas

**Aprovado em 01/01/2027: um comentário por criatura, e golpes vistos aparecem antes de vencer.** É a M3 do `MELHORIAS.md`.

## Em uma frase
Cada inimigo vencido ganha uma página com desenho, golpes, pontos fracos, material e o comentário de um herói.

## Como funciona
- **Onde abre:** na fogueira, numa linha nova chamada "Criaturas", e no título, ao lado de "Conquistas".
- **É do jogador, e não da campanha.** O que um herói descobre vale para os outros, como nas conquistas.
- **Uma tela de quadradinhos,** como a das conquistas. Escolher um abre a página.

| Situação | O que aparece |
|---|---|
| Nunca enfrentou | Quadradinho escuro com "???" |
| Enfrentou e não venceu | Silhueta, nome e os golpes que já viu |
| Venceu | A página inteira, com todos os golpes |

A linha do meio ajuda quem está preso num chefe: dá para perder, abrir o livro e rever o que ele faz.

## A página
- **Desenho** animado, o mesmo da luta, em pose de guarda.
- **Nome, região e nível.**
- **Texto sério,** de duas linhas, sobre o que a criatura é.
- **Golpes:** nome e aviso de golpe pesado, com o mesmo símbolo da luta.
- **Pontos fracos e cuidados,** tirados da ficha do inimigo.
- **Material** que deixa para a forja.
- **Comentário de um herói,** assinado. É aqui que entra a piada: o mundo é sério, e só os heróis brincam.

### Sobre "fraqueza"
O jogo não tem fraqueza de elemento, como fogo contra gelo, e esta proposta não cria. O livro mostra o que já existe e hoje o jogador descobre sozinho:
- **Couraça que quebra:** o Javali Flagelo quebra encharcado; o Aríete de Betume, o Escaravelho de Guerra e o Capataz de Garras, com fogo.
- **Fogo no chão:** o Grimório Faminto e a Aberração do Tanque sofrem 50% a mais. O Incendiário e o Senhor da Fornalha não sofrem nada, e ainda se curam.
- **Escudo:** com o Guardião da Cripta ou a Muralha de Chifres de pé, os outros recebem só metade do golpe.
- **Rei Demônio:** contra ele, a peça que levanta o herói não funciona.

Quem não tem nada disso fica sem essa linha.

## Três páginas de exemplo

> **Javali Flagelo** · Mata · nível 5
> *A lama secou sobre ele até virar pedra. Nada que ele derrubou voltou a crescer.*
> Couraça: quebra quando ele está encharcado.
> **Binga:** "Já vi caminhonete em estado melhor. E com menos barro."

> **Condenado da Última Fila** · Academia · nível 6
> *Ainda ocupa a mesma carteira. A prova nunca terminou para ele.*
> **Dodo:** "Eu dava meio ponto só pela presença."

> **Muralha de Chifres** · Castelo · nível 17
> *Guarda a porta desde antes de haver porta.*
> Escudo: enquanto está de pé, os outros recebem metade do golpe.
> **Serginho:** "Esse aí eu não empilho."

## Tamanho do livro
- **50 páginas:** 39 criaturas, os 9 generais, o Rival e o Rei Demônio.
- **Uma campanha enche 42.** Cada herói só enfrenta o próprio general, então as outras oito pedem os outros oito heróis.
- O Rival e o Rei têm uma versão por herói, mas ocupam uma página cada. O desenho é o da última versão vencida.

## Quem já tem save
Chefe vencido não volta, então um livro vazio nunca ficaria completo numa campanha antiga. Ao carregar o save, o livro se enche com as lutas que ele já guarda como vencidas.

## O comentário dos heróis
**A. Um comentário por criatura, de um herói fixo (recomendado).** São 50 falas, umas cinco ou seis por herói. O herói é o que combina mais com a criatura, e o general fica com o dono dele.

**B. Um comentário de cada herói para cada criatura.** São perto de 400 falas. Cada campanha teria o próprio livro, mas é muito texto para manter bom, e quase ninguém leria tudo.

O caminho A pode crescer para o B depois, aos poucos.

## O que não muda
Dificuldade, recompensas e lutas ficam iguais. O livro não dá bônus por página.

## O que muda no código
- **`core/`:** um registro com as criaturas vencidas e os golpes vistos, num arquivo próprio e versionado, como o das conquistas.
- **`data/`:** uma página por criatura em `data/bestiary/`, com texto, comentário e as lutas em que ela aparece. Golpes, nível e pontos fracos saem da ficha do inimigo, para o livro nunca ficar diferente do jogo.
- **`scenes/ui/`:** a tela do livro, que reaproveita os quadradinhos das conquistas.
- **Testes:** todo inimigo tem página, toda luta do mapa está na lista certa, os textos cabem na tela e um save antigo enche o livro.

## Em partes
1. **Textos:** as 50 páginas numa lista, em `BESTIARIO.md`, para você ler e mudar o que quiser.
2. **Regras e testes:** registro, golpes vistos e saves antigos.
3. **Tela:** o livro na fogueira e no título, com uma versão para você testar.

## Decidido
1. Comentários: caminho **A**, um por criatura, de um herói fixo.
2. Os golpes vistos aparecem mesmo sem vencer.
