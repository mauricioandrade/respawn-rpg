"""Gera o ícone do jogo a partir do R do logo: python tools/icone.py (na raiz do projeto)."""
from PIL import Image, ImageDraw

SIDE = 80
SCALE = 4
LETTER = (6, 5, 60, 75)
NIGHT = (38, 24, 66, 255)
GLOW = (74, 38, 92, 255)
EDGE = (20, 12, 36, 255)
GOLD = (222, 160, 50, 255)

icon = Image.new("RGBA", (SIDE, SIDE), (0, 0, 0, 0))
draw = ImageDraw.Draw(icon)
draw.rounded_rectangle((0, 0, SIDE - 1, SIDE - 1), 9, fill=EDGE)
draw.rounded_rectangle((2, 2, SIDE - 3, SIDE - 3), 7, fill=GOLD)
draw.rounded_rectangle((4, 4, SIDE - 5, SIDE - 5), 6, fill=NIGHT)
draw.ellipse((14, 14, SIDE - 15, SIDE - 15), fill=GLOW)
letter = Image.open("assets/titulo/respawn.png").convert("RGBA").crop(LETTER)
icon.alpha_composite(letter, ((SIDE - letter.width) // 2 + 1, (SIDE - letter.height) // 2 + 1))
big = icon.resize((SIDE * SCALE, SIDE * SCALE), Image.NEAREST)
big.save("assets/titulo/icone.png")
big.save("assets/titulo/icone.ico", sizes=[(n, n) for n in (16, 32, 48, 64, 128, 256)])
