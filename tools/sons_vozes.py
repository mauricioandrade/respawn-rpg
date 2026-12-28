"""Gera as vozes dos inimigos: python tools/sons_vozes.py (na raiz do projeto).

Nome do arquivo: voz e momento (entra, furia ou cai). Nenhuma imita pessoa nem usa gravação.
"""
import numpy as np
from scipy import signal

import sons_batalha as battle
from sintese import RATE, Bank, band, bell, fall, mix, moving_band, noise, sweep, swell, time

COMMON = "lobo ave gigante reptil oleo inseto osso alma papelada pedra maquina demonio diabrete".split()
BIG = (1.8, 0.5)
SOFTER = {f"{name}_{moment}": 4 for name in COMMON for moment in ("entra", "furia", "cai")}
ROOMS = {"padrao": (1.0, 0.4)}
for _boss in ("javali", "diretora", "verme", "rei", "general", "reptil", "gigante"):
    for _moment in ("entra", "furia", "cai"):
        ROOMS[f"{_boss}_{_moment}"] = BIG
bank = Bank("assets/sons/vozes", SOFTER, ROOMS)
sound = bank.sound

# Bocas: faixas que deixam passar o som da garganta, em (de, até, volume).
WIDE = ((90, 300, 1), (450, 850, 1.1), (1000, 1600, 0.7), (2300, 3400, 0.35))
CLOSED = ((90, 260, 1), (260, 480, 0.9), (800, 1200, 0.25))
NASAL = ((500, 800, 0.5), (1100, 1700, 1.2), (2500, 3800, 0.8))
SMALL = ((300, 700, 0.6), (900, 1500, 1), (2600, 4200, 0.7))


def throat(seconds, pitch, mouth=WIDE, rough=26, depth=0.35, breath=0.45, seed=1, shape=((0, 0), (0.07, 0.8), (0.3, 1), (0.7, 0.7), (1, 0))):
    """Garganta: dentes de serra que falham, passando por uma boca. pitch e shape são (momento de 0 a 1, valor)."""
    t = time(seconds)
    at = t / seconds
    wobble = band(noise(seconds, seed), None, 18)
    freq = np.interp(at, *zip(*pitch)) * (1 + 0.03 * wobble / np.std(wobble))
    turns = np.cumsum(freq) / RATE
    cords = signal.sawtooth(2 * np.pi * turns) + 0.6 * signal.sawtooth(np.pi * turns) + noise(seconds, seed + 1) * breath
    cords *= 1 - depth + depth * signal.square(2 * np.pi * np.cumsum(rough + 7 * np.sin(2 * np.pi * 2.3 * t)) / RATE, 0.6)
    out = sum(band(cords, low, high) * volume for low, high, volume in mouth)
    return np.tanh(0.8 * out / np.std(out)) * np.interp(at, *zip(*shape))


def laugh(freq, count, gap, mouth, seed, drop=0.93, length=0.16):
    return mix(*[
        (i * gap, throat(length, ((0, freq * 1.25 * drop ** i), (1, freq * 0.85 * drop ** i)), mouth, 40, 0.2, 0.6, seed + i,
            ((0, 0), (0.12, 1), (0.5, 0.7), (1, 0)))) for i in range(count)
    ])


def wail(seconds, pitch, seed):
    t = time(seconds)
    freq = np.interp(t / seconds, *zip(*pitch)) * (1 + 0.025 * np.sin(2 * np.pi * 5.5 * t))
    turns = 2 * np.pi * np.cumsum(freq) / RATE
    voice = np.sin(turns) + 0.7 * np.sin(turns * 1.012 + 1) + 0.3 * np.sin(turns * 2)
    return mix((0, swell(voice, 0.45)), (0, swell(moving_band(noise(seconds, seed), 700, 1800, 0.6), 0.5) * 0.7))


def thud(at=0.0):
    return (at, np.tanh(2 * fall(sweep(110, 32, 0.6, 0.45), 7)) * 0.45)


def rattle(seed, count, low, high, seconds):
    rng = np.random.default_rng(seed)
    return mix(*[(rng.random() * seconds, bell(low + rng.random() * (high - low), 0.08, 55, ((1, 1), (1.6, 0.6))) * (0.4 + 0.6 * rng.random())) for _ in range(count)])


def gurgle(seed, count, low, seconds):
    rng = np.random.default_rng(seed)
    parts = []
    for _ in range(count):
        freq = low * (1 + rng.random())
        parts.append((rng.random() * seconds, fall(sweep(freq, freq * 2, 0.12), 20, 0.006) * (0.5 + 0.5 * rng.random())))
    return mix(*parts)


# ---- famílias ----
@sound
def lobo_entra():
    return mix((0, throat(0.75, ((0, 95), (0.7, 125), (1, 150)), CLOSED, 31, 0.6, 0.5, 11)),
        (0.68, throat(0.24, ((0, 330), (0.3, 420), (1, 190)), WIDE, 50, 0.3, 0.6, 13, ((0, 0), (0.08, 1), (0.5, 0.7), (1, 0))) * 1.3))


@sound
def lobo_cai():
    yelp = ((0, 520), (0.25, 820), (1, 390))
    return mix((0, throat(0.2, yelp, SMALL, 20, 0.1, 0.25, 15)), (0.25, throat(0.4, ((0, 560), (0.2, 640), (1, 260)), SMALL, 20, 0.1, 0.3, 17) * 0.7))


@sound
def ave_entra():
    caw = ((0, 520), (0.2, 640), (1, 430))
    return mix((0, throat(0.26, caw, NASAL, 75, 0.6, 0.6, 21)), (0.34, throat(0.36, caw, NASAL, 75, 0.6, 0.6, 23)))


@sound
def ave_cai():
    return throat(0.6, ((0, 700), (0.2, 620), (1, 240)), NASAL, 70, 0.6, 0.7, 25)


@sound
def gigante_entra():
    snort = swell(band(noise(0.3, 31), 200, 2600), 0.25) * 0.6
    return mix((0, snort), (0.3, throat(1.3, ((0, 68), (0.25, 112), (0.6, 96), (1, 58)), WIDE, 27, 0.35, 0.45, 32)))


@sound
def gigante_cai():
    return mix((0, throat(1.0, ((0, 118), (0.2, 100), (1, 42)), WIDE, 22, 0.4, 0.5, 35)), thud(0.75))


@sound
def reptil_entra():
    hiss = swell(band(noise(1.7, 41), 2800, 9000), 0.4) * 0.25
    return mix((0, throat(1.7, ((0, 50), (0.18, 94), (0.6, 74), (1, 38)), WIDE, 30, 0.4, 0.45, 42)), (0, hiss))


@sound
def reptil_cai():
    return mix((0, throat(1.3, ((0, 120), (0.15, 90), (1, 34)), WIDE, 20, 0.5, 0.5, 45)), (0.5, swell(band(noise(0.8, 46), 1800, 7000), 0.2) * 0.3), thud(1.0))


@sound
def oleo_entra():
    return mix((0, gurgle(51, 14, 130, 0.8)), (0.1, throat(0.8, ((0, 60), (0.6, 82), (1, 50)), CLOSED, 12, 0.7, 0.3, 52) * 0.7))


@sound
def oleo_cai():
    return mix((0, gurgle(55, 18, 90, 0.7)), (0, fall(moving_band(noise(0.8, 56), 1500, 200, 0.9), 5)), (0.75, fall(sweep(240, 480, 0.12), 20) * 0.7))


@sound
def inseto_entra():
    t = time(0.8)
    clicks = band(noise(0.8, 61) * (signal.sawtooth(2 * np.pi * 24 * t) < -0.55), 2200, 9000)
    wings = band(signal.sawtooth(2 * np.pi * np.cumsum(150 + 40 * np.sin(2 * np.pi * 3 * t)) / RATE), 250, 3000)
    return mix((0, swell(clicks, 0.4)), (0.1, swell(wings, 0.6) * 0.5))


@sound
def inseto_cai():
    return mix((0, fall(sweep(1500, 300, 0.35), 7) * 0.4), (0, fall(band(noise(0.35, 65), 2500, 10000), 10)), (0.3, rattle(66, 5, 700, 1500, 0.25)))


@sound
def osso_entra():
    return mix((0, rattle(71, 16, 600, 1700, 0.6) * 0.8), (0.2, throat(1.0, ((0, 78), (0.4, 105), (1, 70)), CLOSED, 14, 0.5, 0.9, 72)))


@sound
def osso_cai():
    drops = [(0.08 * i + 0.02 * i * i, rattle(75 + i, 4, 450, 1500, 0.05) * (1 - i * 0.12)) for i in range(6)]
    return mix((0, throat(0.6, ((0, 115), (1, 55)), CLOSED, 14, 0.5, 0.9, 74) * 0.7), *drops)


@sound
def alma_entra():
    return wail(1.3, ((0, 330), (0.45, 590), (1, 370)), 81)


@sound
def alma_cai():
    return wail(1.2, ((0, 620), (0.3, 520), (1, 150)), 85)


@sound
def papelada_entra():
    pages = [(i * 0.06, swell(band(noise(0.1, 91 + i), 1600 + i * 200, 11000), 0.35) * 0.7) for i in range(9)]
    return mix(*pages, (0.25, throat(0.7, ((0, 130), (0.4, 165), (1, 105)), NASAL, 45, 0.6, 1.4, 102) * 0.9))


@sound
def papelada_cai():
    tears = [(i * 0.11, fall(band(noise(0.2, 105 + i), 1500, 9000), 14)) for i in range(4)]
    return mix(*tears, (0, throat(0.6, ((0, 190), (1, 80)), NASAL, 45, 0.6, 1.4, 109) * 0.6))


@sound
def pedra_entra():
    grind = band(noise(1.1, 111) * (0.4 + 0.6 * np.abs(np.sin(2 * np.pi * 9 * time(1.1)))), 90, 900)
    return mix((0, swell(grind, 0.4)), (0.2, throat(0.9, ((0, 52), (0.5, 66), (1, 46)), CLOSED, 16, 0.5, 0.4, 112) * 0.8), (0.9, battle.baque(0.9, 0)))


@sound
def pedra_cai():
    return mix(thud(), (0.02, battle.casco() * 0.8), (0.35, battle.caixas() * 0.7))


@sound
def maquina_entra():
    t = time(1.1)
    motor = signal.sawtooth(2 * np.pi * np.cumsum(38 + 62 * (t / 1.1) ** 2) / RATE)
    return mix((0, swell(band(motor, 60, 2200), 0.75)), (0.7, swell(band(noise(0.5, 121), 1900, 9000), 0.2) * 0.5), (0, bell(240, 0.6, 7) * 0.5))


@sound
def maquina_cai():
    t = time(1.0)
    motor = signal.sawtooth(2 * np.pi * np.cumsum(105 - 85 * t) / RATE)
    return mix((0, fall(band(motor, 50, 1800), 2)), (0.1, fall(band(noise(0.9, 125), 1800, 9000), 4) * 0.5), (0.8, bell(170, 0.6, 7) * 0.7))


@sound
def demonio_entra():
    return laugh(118, 5, 0.19, WIDE, 131)


@sound
def demonio_cai():
    return throat(0.9, ((0, 190), (0.15, 230), (1, 60)), WIDE, 33, 0.4, 0.6, 137)


@sound
def diabrete_entra():
    return laugh(390, 6, 0.1, SMALL, 141, 1.03, 0.09)


@sound
def diabrete_cai():
    return throat(0.5, ((0, 620), (0.2, 760), (1, 210)), SMALL, 45, 0.3, 0.4, 148)


# ---- chefes ----
def stab(notes, seconds=0.9):
    """Metais em bloco, para quem gosta de chegar anunciado."""
    t = time(seconds)
    return fall(band(sum(signal.sawtooth(2 * np.pi * f * t * k) for f in notes for k in (1, 1.004)), 80, 3800), 3.5, 0.02) / len(notes) * 0.6


@sound
def general_entra():
    return mix((0, stab((98, 147, 196, 233))), thud(), (0.3, laugh(135, 4, 0.18, WIDE, 151) * 0.7))


@sound
def general_furia():
    return mix((0, throat(1.0, ((0, 120), (0.25, 210), (1, 130)), WIDE, 34, 0.3, 0.5, 156)), (0.1, stab((110, 165, 220, 262)) * 0.8), thud(0.1))


@sound
def general_cai():
    return mix((0, throat(1.0, ((0, 210), (0.2, 180), (1, 70)), WIDE, 30, 0.3, 0.6, 158)), (0.2, stab((98, 117, 147), 1.2) * 0.6), thud(0.85))


@sound
def javali_entra():
    grunts = [(i * 0.2, throat(0.17, ((0, 90), (0.5, 120), (1, 75)), CLOSED, 38, 0.6, 0.9, 161 + i)) for i in range(3)]
    return mix(*grunts, (0.62, throat(1.1, ((0, 110), (0.2, 260), (0.6, 210), (1, 90)), WIDE, 36, 0.45, 0.5, 166)))


@sound
def javali_furia():
    return mix((0, throat(1.3, ((0, 140), (0.2, 330), (0.6, 250), (1, 100)), WIDE, 40, 0.5, 0.5, 168)), thud(0.05))


@sound
def javali_cai():
    return mix((0, throat(1.1, ((0, 360), (0.2, 300), (1, 60)), WIDE, 34, 0.4, 0.5, 170)), thud(0.9))


@sound
def diretora_entra():
    ruler = [(at, mix((0, battle.snap(181)), (0, bell(900, 0.12, 40) * 0.5))) for at in (0, 0.22)]
    return mix(*ruler, (0.4, wail(1.4, ((0, 420), (0.5, 780), (1, 500)), 182)), (0.4, throat(1.3, ((0, 210), (0.5, 390), (1, 250)), NASAL, 45, 0.3, 0.8, 183) * 0.5))


@sound
def diretora_furia():
    return mix((0, wail(1.2, ((0, 600), (0.3, 1150), (1, 800)), 185)), (0, throat(1.2, ((0, 300), (0.3, 575), (1, 400)), NASAL, 55, 0.4, 0.8, 186) * 0.8), (0, bell(740, 1.0, 4) * 0.4))


@sound
def diretora_cai():
    return mix((0, wail(1.9, ((0, 1000), (0.2, 850), (1, 140)), 188)), (0.9, battle.papel() * 0.6), (1.2, battle.papel() * 0.4))


@sound
def verme_entra():
    return mix((0, throat(1.9, ((0, 34), (0.3, 62), (0.7, 50), (1, 30)), WIDE, 13, 0.6, 0.6, 191)), (0.1, gurgle(192, 22, 80, 1.4) * 0.6),
        (0.3, swell(moving_band(noise(1.5, 193), 300, 2400, 0.8), 0.5) * 0.5))


@sound
def verme_furia():
    return mix((0, throat(1.5, ((0, 60), (0.2, 125), (0.7, 85), (1, 40)), WIDE, 17, 0.6, 0.6, 195)), (0, battle.explosao() * 0.6))


@sound
def verme_cai():
    return mix((0, throat(1.7, ((0, 110), (0.2, 80), (1, 26)), WIDE, 11, 0.7, 0.6, 197)), (0.6, gurgle(198, 24, 70, 1.0) * 0.7), thud(1.5))


@sound
def rei_entra():
    low = throat(2.2, ((0, 40), (0.2, 74), (0.65, 60), (1, 32)), WIDE, 17, 0.35, 0.4, 201)
    high = throat(2.2, ((0, 80), (0.2, 149), (0.65, 121), (1, 64)), WIDE, 23, 0.3, 0.5, 202)
    return mix((0, low), (0.02, high * 0.5), (0, stab((55, 82, 110, 131), 2.0) * 0.7), thud())


@sound
def rei_furia():
    return mix((0, throat(1.7, ((0, 60), (0.15, 128), (0.6, 100), (1, 45)), WIDE, 25, 0.45, 0.5, 205)), (0, stab((58, 87, 117, 139), 1.6) * 0.7), (0, battle.explosao() * 0.5))


@sound
def rei_cai():
    return mix((0, throat(2.6, ((0, 120), (0.15, 105), (0.6, 60), (1, 24)), WIDE, 15, 0.5, 0.5, 208)), (0.4, stab((55, 65, 82), 2.2) * 0.6), thud(1.2), thud(2.1))


# ---- o Rival: o som do herói ao contrário ----
def mirrored(x, rate=0.82):
    x = signal.resample(x, int(x.size / rate))[::-1]
    t = np.arange(x.size) / RATE
    echo = x * np.sin(2 * np.pi * 61 * t)
    return mix((0, x * 0.7), (0.03, echo), (0, swell(sweep(180, 70, x.size / RATE)[:x.size], 0.8) * 0.35 * np.abs(x).max()))


HERO_SOUNDS = {
    "binga": battle.fogo, "dodo": lambda: battle.corte(1.0, 0), "daniel": battle.invoca, "gustavo": battle.flecha, "serginho": battle.lata,
    "rael": battle.serra, "mauricio": battle.corrente, "anderson": battle.bolhas, "pedro": battle.carta,
}
for _hero, _own in HERO_SOUNDS.items():
    bank.sounds[f"rival_{_hero}_entra"] = lambda own=_own: mix(
        (0, mirrored(own())), (0.35, mirrored(own(), 0.6) * 0.8), (0.2, wail(1.0, ((0, 160), (0.5, 240), (1, 130)), 211) * 0.45))


@sound
def rival_furia():
    return mix((0, battle.quebra() * 0.8), (0.05, wail(1.1, ((0, 240), (0.3, 470), (1, 180)), 215)), (0, mirrored(battle.explosao_magica()) * 0.7))


@sound
def rival_cai():
    return mix((0, wail(1.4, ((0, 420), (0.3, 300), (1, 90)), 218)), (0.5, battle.quebra() * 0.8), (0.75, battle.quebra() * 0.4))


if __name__ == "__main__":
    bank.save()
