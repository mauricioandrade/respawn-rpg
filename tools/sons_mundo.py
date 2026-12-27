"""Gera os sons do mapa: python tools/sons_mundo.py (na raiz do projeto).

A diferença de peso entre eles fica em SOFTER, em decibéis.
"""
import numpy as np

from sintese import RATE, Bank, band, bell, fall, mix, moving_band, noise, square, sweep, swell, time, tune

SOFTER = {
    "passo_grama": 14, "passo_madeira": 13, "passo_ladrilho": 14, "passo_areia": 14, "passo_metal": 15,
    "letra": 14, "passagem": 9, "fogueira": 12, "arrasta": 4, "bau": 3, "descanso": 3, "aprende": 2, "fusao": 1,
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
