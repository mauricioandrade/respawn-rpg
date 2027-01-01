"""Gera os sons de batalha e de menu: python tools/sons_batalha.py (na raiz do projeto).

Cada som junta camadas: o estalo, o corpo e o resto. Os golpes comuns têm três versões
(golpe, golpe_2, golpe_3); o jogo toca o .tres de mesmo nome, que sorteia uma delas.

A diferença de peso entre eles fica em SOFTER, em decibéis.
"""
import numpy as np
from scipy import signal

import sintese

# Os da batalha têm o dobro da nitidez dos do mapa. Vem antes de importar o resto.
sintese.RATE = 44100

from sintese import RATE, Bank, band, bell, fall, mix, moving_band, noise, square, sweep, swell, time, tune

SOFTER = {
    "cursor": 9, "confirma": 6, "volta": 7, "negado": 6, "papel": 4, "baque": 5,
    "vento": 4, "tonto": 6, "estado": 4, "aura": 4, "gotas": 3, "golpe_forte": -3, "explosao": -2,
    "balao": 9, "no_ponto": 7, "conjura_fogo": 7, "conjura_agua": 7, "conjura_sombra": 7, "conjura_luz": 9, "conjura_papel": 7, "conjura_metal": 8,
    "conjura_raio": 8, "conjura_natureza": 7,
}
# As versões de um golpe pesam o mesmo.
SOFTER.update({f"{name}_{i}": SOFTER[name] for name in ("golpe_forte", "baque") for i in (2, 3)})
DRY = (0.1, 0)
ROOMS = {
    "padrao": (0.6, 0.3), "golpe_forte": (0.9, 0.4), "golpe_forte_2": (0.9, 0.4), "golpe_forte_3": (0.9, 0.4), "explosao": (1.4, 0.55),
    "explosao_magica": (1.2, 0.5), "casco": (0.9, 0.4), "porta": (1.1, 0.5), "mergulho": (1.1, 0.4), "ameaca": (1.5, 0.5),
    "invoca": (1.4, 0.5), "brilho": (1.2, 0.45), "silencio": (1.4, 0.5), "cura": (1.1, 0.4), "queda": (1.0, 0.4),
    "conjura_sombra": (1.4, 0.55), "conjura_luz": (1.3, 0.5), "conjura_agua": (1.0, 0.4), "conjura_metal": (1.0, 0.4),
    "vitoria": (0.9, 0.25), "nivel": (0.9, 0.25), "derrota_batalha": (1.2, 0.35),
    "balao": DRY, "cursor": DRY, "confirma": DRY, "volta": DRY, "negado": DRY,
}
bank = Bank("assets/sons/batalha", SOFTER, ROOMS)
sound = bank.sound


def versions(function):
    """Três versões do mesmo golpe: a função recebe o quanto o tom muda e um número para o ruído."""
    for i, tone in enumerate((1.0, 0.92, 1.09), 1):
        name = function.__name__ if i == 1 else f"{function.__name__}_{i}"
        bank.sounds[name] = lambda tone=tone, i=i: function(tone, i * 100)
    return function


def snap(seed, seconds=0.05):
    """O estalo agudo do primeiro instante."""
    return fall(band(noise(seconds, seed), 2500, 14000), 90)


def steps(seed, count, seconds):
    """Sorteio que muda a cada centésimo, para chiado que falha."""
    size = int(RATE * seconds)
    return np.repeat(np.random.default_rng(seed).random(count), RATE // 100)[:size]


def crackle(seed, seconds, density, low, high):
    """Estalinhos soltos, como brasa e entulho."""
    hits = np.random.default_rng(seed).random(int(RATE * seconds)) > 1 - density
    return band(signal.lfilter([1], [1, -0.96], noise(seconds, seed + 1) * hits), low, high)


# ---- pancadas ----
@versions
def golpe(tone, seed):
    return mix(
        (0, np.tanh(1.8 * fall(sweep(230 * tone, 62 * tone, 0.2, 0.5), 19))), (0, snap(1 + seed) * 0.9),
        (0.004, fall(band(noise(0.14, 2 + seed), 350, 4500), 34) * 0.8),
    )


@versions
def golpe_forte(tone, seed):
    return mix(
        (0, np.tanh(2.6 * fall(sweep(190 * tone, 40 * tone, 0.5, 0.45), 8))), (0, snap(2 + seed) * 1.3),
        (0.005, np.tanh(2 * fall(band(noise(0.3, 3 + seed), 180, 1600), 17)) * 0.8),
        (0.04, fall(band(noise(0.4, 4 + seed), 90, 420), 10) * 0.9),
    )


@versions
def golpe_no_heroi(tone, seed):
    return mix(
        (0, np.tanh(2.2 * fall(sweep(330 * tone, 95 * tone, 0.24, 0.6), 15))), (0, snap(4 + seed) * 0.7),
        (0.004, fall(band(noise(0.16, 5 + seed), 260, 2600), 28) * 0.9),
    )


@versions
def baque(tone, seed):
    return mix(
        (0, fall(sweep(125 * tone, 42 * tone, 0.3, 0.5), 13)), (0, fall(band(noise(0.25, 5 + seed), 100, 1400), 16) * 0.6),
        (0.03, crackle(6 + seed, 0.25, 0.004, 400, 5000) * 0.25),
    )


@sound
def escudo():
    return mix(
        (0, bell(620, 0.7, 7)), (0, bell(933, 0.5, 9) * 0.4), (0, snap(6) * 1.1), (0, fall(sweep(180, 80, 0.2), 18) * 0.8),
    )


@sound
def casco():
    parts = [(0, golpe_forte(1.0, 0) * 0.7), (0.06, crackle(15, 0.6, 0.004, 700, 9000) * 0.5)]
    for i in range(6):
        parts.append((0.05 + i * 0.045, fall(band(noise(0.07, 10 + i), 900 + i * 250, 9000), 50) * (0.9 - i * 0.1)))
    return mix(*parts)


@sound
def caixas():
    return mix(*[(at, baque(1.0, 0) * v) for at, v in ((0, 0.8), (0.13, 1), (0.24, 0.7))], (0.02, fall(band(noise(0.35, 7), 300, 1800), 9) * 0.3))


@sound
def lata():
    return mix((0, bell(1150, 0.25, 22, ((1, 1), (1.53, 0.8), (2.4, 0.5)))), (0, fall(band(noise(0.05, 8), 2000, 7000), 60) * 0.5))


@sound
def porta():
    return mix(
        (0, np.tanh(2.4 * fall(sweep(150, 44, 0.45, 0.5), 9))), (0, snap(9) * 0.8), (0, fall(band(noise(0.3, 9), 150, 2800), 18)),
        (0.05, bell(210, 0.5, 9) * 0.3), (0.12, fall(band(noise(0.06, 12), 900, 6000), 50) * 0.35),
    )


# ---- lâminas e projéteis ----
@versions
def corte(tone, seed):
    return mix(
        (0, swell(moving_band(noise(0.2, 20 + seed), 1700 * tone, 8500 * tone, 0.6), 0.35)), (0.06, bell(3100 * tone, 0.3, 18) * 0.08),
        (0.07, fall(band(noise(0.09, 21 + seed), 500, 5000), 45) * 0.45),
    )


@sound
def serra():
    t = time(0.36)
    motor = signal.sawtooth(2 * np.pi * np.cumsum(170 + 120 * np.minimum(1, t / 0.12)) / RATE)
    return swell(band(motor, 300, 4500) * (0.75 + 0.25 * np.sin(2 * np.pi * 46 * t)) + band(noise(0.36, 21), 2500, 12000) * 0.35, 0.3)


@versions
def garras(tone, seed):
    return mix(*[(i * 0.055, swell(moving_band(noise(0.13, 22 + i + seed), 4200 * tone, 1000 * tone, 0.55), 0.3)) for i in range(3)],
        (0.12, fall(band(noise(0.12, 25 + seed), 300, 2200), 30) * 0.4))


@versions
def mordida(tone, seed):
    return mix(
        (0, swell(moving_band(noise(0.1, 26 + seed), 500, 1700, 0.6), 0.7) * 0.5), (0.08, np.tanh(2 * fall(sweep(270 * tone, 80 * tone, 0.13), 26))),
        (0.08, snap(27 + seed) * 0.9), (0.1, crackle(28 + seed, 0.16, 0.012, 500, 6000) * 0.5),
    )


@sound
def flecha():
    return mix((0, fall(sweep(420, 180, 0.12), 26) * 0.6), (0.02, swell(moving_band(noise(0.22, 28), 4800, 1900, 0.4), 0.25)))


@sound
def arremesso():
    return swell(moving_band(noise(0.26, 29), 600, 1900, 0.5), 0.55)


@sound
def vento():
    return swell(moving_band(noise(0.55, 30), 500, 1500, 0.6), 0.5)


# ---- elementos ----
@sound
def fogo():
    t = time(0.75)
    flutter = 0.65 + 0.35 * np.sin(2 * np.pi * (13 * t + 0.6 * np.sin(2 * np.pi * 5 * t)))
    return mix(
        (0, swell(moving_band(noise(0.75, 33), 260, 1100, 1.1) * flutter, 0.25)), (0, swell(sweep(60, 120, 0.6), 0.3) * 0.12),
        (0.05, crackle(31, 0.7, 0.003, 900, 11000) * 0.45),
    )


@sound
def explosao():
    return mix(
        (0, np.tanh(3 * fall(sweep(125, 27, 1.2, 0.4), 4))), (0, np.tanh(2.4 * fall(band(noise(1.3, 34), 60, 1200), 4))),
        (0, fall(band(noise(0.12, 35), 1500, 15000), 40) * 1.3), (0.02, fall(band(noise(0.9, 36), 900, 6500), 7) * 0.45),
        (0.2, fall(crackle(37, 0.9, 0.0015, 300, 5000), 2) * 0.7),
    )


@sound
def explosao_magica():
    return mix(
        (0, fall(moving_band(noise(0.6, 36), 5200, 350, 0.9), 6) * 1.3), (0, np.tanh(2 * fall(sweep(900, 90, 0.5, 0.45), 7)) * 0.7), (0, snap(38) * 0.6),
        (0.04, bell(1320, 0.6, 8) * 0.2), (0.1, bell(1980, 0.5, 9) * 0.12),
    )


@sound
def choque():
    t = time(0.42)
    buzz = signal.sawtooth(2 * np.pi * 110 * t) + 0.6 * signal.sawtooth(2 * np.pi * 167 * t)
    arcs = np.tanh(3 * band((buzz + noise(0.42, 38) * 0.7) * (steps(37, 43, 0.42) > 0.35), 900, 12000))
    return mix((0, fall(arcs, 7)), (0, snap(39) * 1.2), (0, fall(sweep(160, 60, 0.15), 24) * 0.7))


@sound
def agua():
    rng = np.random.default_rng(39)
    drops = [(0.05 + i * 0.03, fall(sweep(450 + rng.random() * 900, 1000 + rng.random() * 1600, 0.07), 38, 0.004) * 0.3) for i in range(12)]
    return mix((0, fall(moving_band(noise(0.5, 39), 4200, 600, 1.0), 7)), (0, fall(sweep(210, 80, 0.15), 22) * 0.6), *drops)


@sound
def lama():
    bubbles = [(0.03 + i * 0.07, fall(sweep(150 + i * 40, 330 + i * 40, 0.07), 26) * 0.7) for i in range(3)]
    return mix((0, fall(moving_band(noise(0.35, 40), 900, 260, 0.8), 9)), *bubbles)


@sound
def mergulho():
    return mix((0, fall(moving_band(noise(0.8, 41), 1500, 220, 1.0), 4.5)), (0, fall(sweep(150, 45, 0.5), 7)), (0.25, lama() * 0.6))


@sound
def bolhas():
    return mix(*[(i * 0.075, fall(sweep(f, f * 1.7, 0.07), 24)) for i, f in enumerate((320, 420, 360, 520, 460, 640))])


@sound
def abastece():
    t = time(0.55)
    return mix((0, swell(band(noise(0.55, 42), 500, 2600) * (0.7 + 0.3 * np.sin(2 * np.pi * 14 * t)), 0.4)), (0.05, sweep(260, 620, 0.45) * 0.25), (0.5, bell(1760, 0.18, 18) * 0.4))


@sound
def vapor():
    return fall(band(noise(0.55, 43), 1900, 13000), 6, 0.03)


@sound
def veneno():
    return mix((0, swell(band(noise(0.45, 44), 700, 2400), 0.3) * 0.5), (0.02, fall(sweep(300, 170, 0.4) * np.sin(2 * np.pi * 11 * time(0.4)), 5)))


@sound
def gotas():
    return mix(*[(i * 0.08, fall(sweep(f, f * 0.55, 0.07), 30)) for i, f in enumerate((640, 520, 700))])


# ---- objetos ----
@sound
def papel():
    x = noise(0.28, 45) * (0.3 + 0.7 * steps(46, 29, 0.28))
    return mix((0, swell(band(x, 1800, 12000), 0.3)), (0.03, crackle(47, 0.22, 0.008, 1500, 11000) * 0.35))


@sound
def carta():
    return mix((0, swell(moving_band(noise(0.12, 47), 2500, 6000, 0.6), 0.5)), (0.1, fall(band(noise(0.05, 48), 1200, 6000), 70)))


@sound
def carimbo():
    return mix((0, fall(sweep(190, 75, 0.16, 0.5), 24)), (0, fall(band(noise(0.05, 49), 800, 4000), 70)), (0.12, fall(band(noise(0.05, 50), 1800, 5000), 60) * 0.25))


@sound
def moeda():
    return mix((0, bell(1976, 0.12, 22) * 0.7), (0.07, bell(2637, 0.4, 11)))


@sound
def corrente():
    return mix(*[(i * 0.05, bell(f, 0.12, 34, ((1, 1), (1.47, 0.7), (2.09, 0.5)))) for i, f in enumerate((900, 1240, 1010, 1380, 960))])


@sound
def mira():
    return mix((0, fall(square(1175, 0.06, 0.25), 26)), (0.1, fall(square(1568, 0.1, 0.25), 20)))


# ---- magia ----
@sound
def conjura_fogo():
    t = time(0.85)
    roar = moving_band(noise(0.85, 111), 180, 1300, 1.1) * (0.7 + 0.3 * np.sin(2 * np.pi * 15 * t))
    return mix((0, swell(roar, 0.75)), (0, swell(sweep(70, 190, 0.85), 0.75) * 0.12), (0.2, crackle(112, 0.6, 0.002, 1000, 11000) * 0.3))


@sound
def conjura_agua():
    rng = np.random.default_rng(121)
    drops = [(i * 0.033, fall(sweep(500 + rng.random() * 900, 1100 + rng.random() * 1500, 0.09, 1.6), 32, 0.004) * 0.6) for i in range(22)]
    return mix(*drops, (0, swell(band(noise(0.85, 122), 500, 4200), 0.6) * 0.45))


@sound
def conjura_sombra():
    t = time(0.95)
    choir = sum(signal.sawtooth(2 * np.pi * f * t * (1 - 0.1 * t)) for f in (73.4, 74.3, 110, 155.6))
    breath = moving_band(noise(0.95, 131), 300, 1500, 0.7) * np.sin(2 * np.pi * 5.5 * t) ** 2
    return mix((0, swell(band(choir, 60, 1000), 0.6) * 0.4), (0, swell(breath, 0.7)))


@sound
def conjura_luz():
    notes = [(i * 0.075, bell(f, 0.6, 6, ((1, 1), (2, 0.3), (3, 0.12)))) for i, f in enumerate((523, 659, 784, 1047, 1319))]
    return mix(*notes, (0, swell(band(noise(0.8, 141), 5000, 13000), 0.7) * 0.12))


@sound
def conjura_papel():
    pages = [(i * 0.085, swell(band(noise(0.13, 151 + i), 1500 + i * 350, 11000), 0.35) * (0.5 + i * 0.07)) for i in range(7)]
    return mix(*pages, (0, swell(moving_band(noise(0.75, 158), 350, 1300, 0.7), 0.7) * 0.5))


@sound
def conjura_metal():
    t = time(0.8)
    hum = sum(np.sin(2 * np.pi * f * t) * v for f, v in ((196, 1), (293, 0.6), (541, 0.35), (883, 0.2)))
    links = [(0.05 + i * 0.09, bell(f, 0.2, 24, ((1, 1), (1.47, 0.7), (2.09, 0.5))) * 0.35) for i, f in enumerate((820, 1130, 940, 1290, 1050, 1480))]
    return mix((0, swell(hum * (0.8 + 0.2 * np.sin(2 * np.pi * 7 * t)), 0.7) * 0.5), *links)


@sound
def conjura_raio():
    t = time(0.75)
    buzz = signal.sawtooth(2 * np.pi * np.cumsum(90 + 150 * t / 0.75) / RATE) + noise(0.75, 161) * 0.6
    arcs = band(buzz * (steps(162, 76, 0.75) > 0.75 - 0.5 * t / 0.75), 700, 11000)
    return mix((0, swell(arcs, 0.85)), (0, swell(sweep(120, 420, 0.75), 0.85) * 0.35))


@sound
def conjura_natureza():
    leaves = band(noise(0.85, 171) * (0.35 + 0.65 * steps(172, 86, 0.85)), 1200, 9000)
    wood = [(0.06 + i * 0.13, fall(sweep(f, f * 0.8, 0.12), 34) * 0.7) for i, f in enumerate((330, 440, 370, 523, 415))]
    return mix((0, swell(leaves, 0.6) * 0.5), *wood, (0, swell(sweep(110, 175, 0.85), 0.6) * 0.4))


@sound
def invoca():
    t = time(0.75)
    voice = np.sin(2 * np.pi * np.cumsum(330 + 330 * t / 0.75 + 9 * np.sin(2 * np.pi * 7 * t)) / RATE)
    return mix((0, swell(voice, 0.6)), (0, swell(moving_band(noise(0.75, 51), 700, 4200, 0.5), 0.7) * 0.6), (0.6, bell(1319, 0.35, 10) * 0.35))


@sound
def aura():
    t = time(0.7)
    return swell(sum(signal.sawtooth(2 * np.pi * f * t) for f in (147, 148.5, 220)) * 0.3 * (0.7 + 0.3 * np.sin(2 * np.pi * 9 * t)) + sweep(200, 480, 0.7) * 0.5, 0.6)


@sound
def brilho():
    return mix(*[(i * 0.055, bell(f, 0.4, 10, ((1, 1), (2, 0.25)))) for i, f in enumerate((1047, 1319, 1568, 2093))])


@sound
def onda():
    return mix((0, fall(sweep(520, 130, 0.45, 0.6), 7)), (0, swell(moving_band(noise(0.45, 52), 2000, 500, 0.6), 0.2) * 0.6))


@sound
def silencio():
    return mix((0, swell(sweep(700, 90, 0.4, 0.5), 0.15)), (0.36, fall(sweep(110, 50, 0.2), 18)))


@sound
def coracao():
    return mix(*[(at, np.tanh(4 * fall(sweep(150, 62, 0.16, 0.5), 18)) * v) for at, v in ((0, 1), (0.17, 0.75))], (0.05, bell(880, 0.4, 9) * 0.12))


@sound
def falha():
    levels = np.random.default_rng(53).choice((110, 220, 330, 880, 1320, 0), 14)
    return np.concatenate([square(f, 0.026) if f else np.zeros(int(RATE * 0.026)) for f in levels]) * 0.8


@sound
def quebra():
    glass = [(i * 0.03, bell(f, 0.22, 20, ((1, 1), (1.7, 0.6))) * 0.6) for i, f in enumerate((2350, 3100, 2700, 3700, 2100))]
    return mix((0, fall(band(noise(0.18, 54), 2500, 14000), 24)), *glass)


@sound
def tonto():
    t = time(0.7)
    return swell(np.sin(2 * np.pi * np.cumsum(480 - 200 * t + 70 * np.sin(2 * np.pi * 6 * t)) / RATE), 0.25)


# ---- avisos da luta ----
@sound
def cura():
    return mix(*[(i * 0.08, fall(np.sin(2 * np.pi * f * time(0.4)) + 0.3 * np.sin(4 * np.pi * f * time(0.4)), 8, 0.01)) for i, f in enumerate((523, 659, 784, 1047))])


@sound
def estado():
    return mix((0, fall(square(311, 0.12, 0.25), 14)), (0.09, fall(square(233, 0.2, 0.25), 12)))


@sound
def reforco():
    return mix(*[(i * 0.06, band(fall(square(f, 0.22, 0.25), 11), None, 4500)) for i, f in enumerate((330, 440, 660))])


@sound
def ameaca():
    t = time(1.2)
    pitch = np.cumsum(66 - 16 * t + 4 * np.sin(2 * np.pi * 23 * t)) / RATE
    growl = np.tanh(3 * (signal.sawtooth(2 * np.pi * pitch) + 0.6 * signal.sawtooth(np.pi * pitch)))
    return swell(band(growl, 50, 1100) + band(noise(1.2, 55), 80, 700) * 0.7 + band(growl, 2000, 3400) * 0.25, 0.2)


@sound
def queda():
    return mix((0, fall(np.sign(sweep(420, 60, 0.42, 0.7)), 5) * 0.5), (0.12, fall(moving_band(noise(0.5, 56), 1500, 300, 0.8), 6)))


@sound
def fuga():
    return mix(*[(i * 0.07, fall(band(noise(0.05, 60 + i), 400, 2200), 50) * (1 - i * 0.12)) for i in range(6)])


@sound
def vitoria():
    lead = [(0, 523, 0.14, 1), (0.13, 523, 0.14, 1), (0.26, 523, 0.14, 1), (0.39, 698, 0.4, 1), (0.72, 622, 0.2, 1), (0.9, 698, 0.2, 1), (1.08, 880, 1.0, 1)]
    low = [(0, 175, 0.35, 0.7), (0.39, 233, 0.35, 0.7), (0.72, 156, 0.35, 0.7), (1.08, 175, 1.0, 0.8), (1.08, 523, 1.0, 0.5), (1.08, 698, 1.0, 0.5)]
    return mix((0, tune(lead, 0.25, 3.0)), (0, tune(low, 0.5, 3.0)))


@sound
def nivel():
    return tune([(i * 0.075, f, 0.3 if i < 7 else 0.8, 1) for i, f in enumerate((392, 494, 587, 784, 988, 1175, 1568, 1976))], 0.25, 5.0)


@sound
def derrota_batalha():
    return tune([(0, 330, 0.5, 1), (0.32, 311, 0.5, 1), (0.64, 294, 0.5, 1), (0.96, 220, 1.3, 1), (0.96, 110, 1.3, 0.9), (0.96, 262, 1.3, 0.6)], 0.5, 2.6)


@sound
def balao():
    return mix((0, fall(sweep(380, 900, 0.07, 0.7), 26, 0.004)), (0, fall(band(noise(0.02, 58), 1500, 8000), 160) * 0.3))


@sound
def no_ponto():
    return mix((0, bell(1319, 0.3, 11) * 0.7), (0.05, bell(1976, 0.4, 9)))


# ---- menus ----
@sound
def cursor():
    return fall(square(880, 0.045, 0.25), 45)


@sound
def confirma():
    return mix((0, fall(square(784, 0.06, 0.25), 25)), (0.05, fall(square(1175, 0.12, 0.25), 24)))


@sound
def volta():
    return mix((0, fall(square(784, 0.06, 0.25), 25)), (0.05, fall(square(523, 0.12, 0.25), 24)))


@sound
def negado():
    return mix((0, fall(square(165, 0.09), 14)), (0.1, fall(square(165, 0.13), 14)))


if __name__ == "__main__":
    bank.save()
