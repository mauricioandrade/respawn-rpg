"""Gera os sons do mapa: python tools/sons_mundo.py (na raiz do projeto).

A diferença de peso entre eles fica em SOFTER, em decibéis.
"""
import numpy as np

from sintese import RATE, Bank, band, bell, fall, mix, moving_band, noise, square, sweep, swell, time, tune

SOFTER = {
    "passo_grama": 14, "passo_madeira": 13, "passo_ladrilho": 14, "passo_areia": 14, "passo_metal": 15,
    "letra": 14, "passagem": 9, "fogueira": 12, "arrasta": 4, "bau": 3, "descanso": 3, "aprende": 2, "fusao": 1,
    "letra_suave": 12, "letra_grossa": 12, "letra_eco": 12, "letra_metal": 14, "letra_papel": 13,
    "compra": 2, "marmita": 3, "costura": 3, "conquista": 1, "martelo": 9,
}
bank = Bank("assets/sons/mundo", SOFTER)
sound = bank.sound


# ---- passos ----
@sound
def passo_grama():
    return mix((0, swell(band(noise(0.11, 70), 900, 4500), 0.25)), (0, fall(sweep(120, 70, 0.07), 40) * 0.5))


@sound
def passo_madeira():
    return mix((0, fall(sweep(210, 120, 0.1), 36)), (0, fall(band(noise(0.04, 71), 500, 2500), 80) * 0.5))


@sound
def passo_ladrilho():
    return mix((0, fall(band(noise(0.05, 72), 1200, 5000), 75)), (0, fall(sweep(260, 160, 0.06), 50) * 0.6))


@sound
def passo_areia():
    return swell(moving_band(noise(0.15, 73), 3600, 1500, 0.7), 0.35)


@sound
def passo_metal():
    return mix((0, bell(330, 0.18, 24, ((1, 1), (2.32, 0.6), (4.1, 0.3)))), (0, fall(band(noise(0.04, 74), 1000, 5000), 80) * 0.6))


# ---- lugares ----
@sound
def passagem():
    return swell(moving_band(noise(0.4, 75), 400, 1200, 0.6), 0.5)


@sound
def bau():
    creak = np.sign(sweep(95, 190, 0.3)) * (0.5 + 0.5 * np.sin(2 * np.pi * 31 * time(0.3)))
    return mix((0, swell(band(creak, 300, 2400), 0.5) * 0.5), (0.3, fall(sweep(180, 90, 0.12), 26)), (0.36, bell(1976, 0.12, 22) * 0.5), (0.43, bell(2637, 0.4, 11) * 0.7))


@sound
def arrasta():
    rub = band(noise(0.42, 76), 90, 900) * (0.65 + 0.35 * np.sin(2 * np.pi * 27 * time(0.42)))
    return mix((0, swell(rub, 0.3)), (0.34, fall(sweep(110, 50, 0.14), 20) * 0.7))


@sound
def encontro():
    return mix(
        *[(i * 0.055, band(fall(square(f, 0.3, 0.25), 9), None, 4800)) for i, f in enumerate((294, 415, 587, 831))],
        (0.2, fall(band(noise(0.35, 77), 300, 5000), 10) * 0.7), (0.2, fall(sweep(160, 50, 0.3), 9)),
    )


@sound
def fogueira():
    """Dois segundos e meio de fogo baixo. O fim se mistura com o começo, para repetir sem emenda."""
    seconds, seam = 2.5, 0.4
    x = noise(seconds + seam, 78)
    snaps = np.random.default_rng(79).random(x.size) > 0.9995
    fire = band(x, 120, 700) * (0.7 + 0.3 * np.sin(2 * np.pi * 1.6 * time(seconds + seam))) + band(np.convolve(snaps * 3.0, np.exp(-np.arange(200) / 30))[:x.size] * x, 900, 5500)
    size, edge = int(RATE * seconds), int(RATE * seam)
    ramp = np.linspace(0, 1, edge)
    loop = fire[:size].copy()
    loop[:edge] = loop[:edge] * np.sqrt(ramp) + fire[size:size + edge] * np.sqrt(1 - ramp)
    return loop


# ---- avisos ----
@sound
def letra():
    return fall(square(620, 0.025, 0.5), 60)


# Um jeito de falar para cada tipo de personagem. O tom de cada um fica na ficha dele.
@sound
def letra_suave():
    return fall(np.sin(2 * np.pi * 560 * time(0.04)) + 0.3 * np.sin(2 * np.pi * 1120 * time(0.04)), 55)


@sound
def letra_grossa():
    t = time(0.055)
    return fall(band(np.sign(np.sin(2 * np.pi * 230 * t)) + 0.5 * np.sin(2 * np.pi * 115 * t), 150, 1500), 45)


@sound
def letra_eco():
    note = fall(np.sin(2 * np.pi * 500 * time(0.05)) + 0.5 * np.sin(2 * np.pi * 512 * time(0.05)), 45)
    return mix((0, note), (0.045, note * 0.45), (0.09, note * 0.2))


@sound
def letra_metal():
    return mix((0, bell(700, 0.05, 50, ((1, 1), (2.32, 0.6), (4.1, 0.3)))), (0, fall(square(350, 0.03, 0.2), 70) * 0.4))


@sound
def letra_papel():
    return fall(band(noise(0.045, 81), 1400, 7000), 60, 0.004)


# ---- loja ----
@sound
def compra():
    """A gaveta abre e as moedas caem no balcão."""
    coins = [(0.12 + at, bell(f, 0.3, 14) * v) for at, f, v in ((0, 1976, 0.8), (0.07, 2349, 0.7), (0.13, 1760, 0.6), (0.24, 2637, 0.9))]
    return mix((0, fall(sweep(170, 90, 0.1), 28)), (0.02, fall(band(noise(0.08, 82), 700, 4000), 45) * 0.5), *coins)


@sound
def marmita():
    """Tampa de alumínio, três garfadas e um suspiro."""
    bites = [(0.22 + i * 0.17, mix((0, fall(sweep(240, 120, 0.09), 34)), (0, fall(band(noise(0.09, 84 + i), 500, 3200), 38) * 0.8))) for i in range(3)]
    return mix((0, bell(900, 0.18, 22, ((1, 1), (1.53, 0.8), (2.4, 0.5))) * 0.6), *bites, (0.78, swell(moving_band(noise(0.4, 88), 1300, 500, 0.6), 0.3) * 0.5))


@sound
def costura():
    """A linha passa três vezes e a tesoura corta."""
    pulls = [(i * 0.2, swell(moving_band(noise(0.16, 90 + i), 1500, 4200, 0.4), 0.7) * 0.8) for i in range(3)]
    return mix(*pulls, (0.64, fall(band(noise(0.05, 94), 2500, 9000), 70)), (0.7, bell(2400, 0.2, 26) * 0.6), (0.74, tune([(0, 784, 0.15, 1), (0.09, 1175, 0.4, 1)], 0.25, 7.0) * 0.6))


@sound
def martelo():
    """O martelo do ferreiro na bigorna: a pancada seca e o metal que fica cantando."""
    ring = bell(1240, 0.7, 9, ((1, 1), (1.51, 0.7), (2.67, 0.45), (4.2, 0.2)))
    return mix((0, fall(sweep(260, 110, 0.08), 38)), (0, fall(band(noise(0.04, 95), 1800, 8000), 90) * 0.7), (0.004, ring * 0.6))


@sound
def conquista():
    notes = [(0, 659, 0.15, 1), (0.09, 784, 0.15, 1), (0.18, 1047, 0.15, 1), (0.3, 1319, 0.9, 1), (0.3, 1047, 0.9, 0.6), (0.3, 523, 0.9, 0.7)]
    return mix((0, tune(notes, 0.25, 4.0)), (0.32, bell(2637, 0.8, 5) * 0.25), (0.42, bell(3136, 0.7, 6) * 0.2))


@sound
def descanso():
    notes = [(0, 392, 0.7, 1), (0.22, 494, 0.7, 1), (0.44, 587, 0.7, 1), (0.66, 784, 1.3, 1), (0.66, 196, 1.3, 0.8)]
    return mix(*[(at, fall(np.sin(2 * np.pi * f * time(d)) + 0.25 * np.sin(4 * np.pi * f * time(d)), 3.2, 0.02) * v) for at, f, d, v in notes])


@sound
def aprende():
    return tune([(0, 587, 0.2, 1), (0.1, 740, 0.2, 1), (0.2, 880, 0.2, 1), (0.3, 1175, 0.9, 1), (0.3, 294, 0.9, 0.7), (0.3, 880, 0.9, 0.5)], 0.25, 4.0)


@sound
def fusao():
    rise = swell(sweep(200, 900, 0.6, 1.6) + 0.6 * sweep(300, 902, 0.6, 1.6), 0.9) * 0.7
    return mix((0, rise), (0.58, fall(band(noise(0.4, 80), 800, 7000), 9) * 0.6), (0.58, tune([(0, f, 1.0, v) for f, v in ((392, 1), (587, 0.8), (784, 1), (1175, 0.7), (196, 0.8))], 0.25, 3.5)))


if __name__ == "__main__":
    bank.save(loops=("fogueira",))
