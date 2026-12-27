"""Gera os sons de batalha e de menu: python tools/sons_batalha.py (na raiz do projeto).

Todos saem com o mesmo volume percebido, medido no trecho mais forte de 60 ms.
A diferença de peso entre eles fica em SOFTER, em decibéis.
"""
import os
import sys
import wave

import numpy as np
from scipy import signal

RATE = 22050
LOUDNESS = 0.2
PEAK = 0.92
SOFTER = {
    "cursor": 9, "confirma": 6, "volta": 7, "negado": 6, "conjura": 9, "papel": 4, "baque": 5,
    "vento": 4, "tonto": 6, "estado": 4, "aura": 4, "gotas": 3, "golpe_forte": -3, "explosao": -2,
}
SOUNDS = {}


def sound(function):
    SOUNDS[function.__name__] = function
    return function


def time(seconds):
    return np.arange(int(RATE * seconds)) / RATE


def noise(seconds, seed):
    return np.random.default_rng(seed).normal(size=int(RATE * seconds))


def band(x, low, high):
    """Deixa passar só entre low e high Hz. Com None, aquele lado fica aberto."""
    if low is None:
        return signal.sosfilt(signal.butter(2, high, "low", fs=RATE, output="sos"), x)
    if high is None:
        return signal.sosfilt(signal.butter(2, low, "high", fs=RATE, output="sos"), x)
    return signal.sosfilt(signal.butter(2, (low, high), "band", fs=RATE, output="sos"), x)


def moving_band(x, start, end, width=0.5):
    """Chiado cujo tom anda de start até end Hz."""
    out = np.zeros(x.size)
    size = 512
    window = np.hanning(size)
    freqs = np.fft.rfftfreq(size, 1 / RATE)
    for i in range(0, x.size - size, size // 2):
        center = start * (end / start) ** (i / x.size)
        shape = np.exp(-(np.log2(np.maximum(freqs, 20) / center) / width) ** 2)
        out[i:i + size] += np.fft.irfft(np.fft.rfft(x[i:i + size] * window) * shape, size)
    return out


def sweep(start, end, seconds, curve=1.0):
    t = time(seconds)
    freq = start + (end - start) * (t / seconds) ** curve
    return np.sin(2 * np.pi * np.cumsum(freq) / RATE)


def fall(x, speed, attack=0.002):
    t = np.arange(x.size) / RATE
    return x * np.minimum(1, t / attack) * np.exp(-t * speed)


def swell(x, peak=0.4):
    t = np.linspace(0, 1, x.size)
    return x * np.where(t < peak, t / peak, (1 - t) / (1 - peak)) ** 1.5


def square(freq, seconds, duty=0.5):
    return np.where((time(seconds) * freq) % 1 < duty, 1.0, -1.0)


def bell(freq, seconds, speed, parts=((1, 1), (2.76, 0.5), (5.4, 0.25))):
    return sum(fall(np.sin(2 * np.pi * freq * k * time(seconds)) * v, speed * (1 + k * 0.25)) for k, v in parts)


def mix(*parts):
    """Cada parte é (segundo em que entra, som)."""
    out = np.zeros(max(int(at * RATE) + x.size for at, x in parts))
    for at, x in parts:
        begin = int(at * RATE)
        out[begin:begin + x.size] += x
    return out


def tune(notes, duty=0.5, speed=7.0):
    """Notas de (começo, frequência, duração, volume), com um baixo leve por trás."""
    return mix(*[
        (at, band(fall(square(freq, length, duty), speed, 0.004), None, 5200) * volume) for at, freq, length, volume in notes
    ])


# ---- pancadas ----
@sound
def golpe():
    return mix((0, fall(sweep(210, 70, 0.16, 0.5), 22)), (0, fall(band(noise(0.1, 1), 500, 3800), 45) * 0.7))


@sound
def golpe_forte():
    return mix(
        (0, np.tanh(2.2 * fall(sweep(170, 38, 0.42, 0.45), 9))), (0, fall(band(noise(0.25, 2), 200, 3000), 18) * 0.9),
        (0.03, fall(band(noise(0.3, 3), None, 500), 12)),
    )


@sound
def golpe_no_heroi():
    return mix((0, np.tanh(2 * fall(sweep(330, 110, 0.2, 0.6), 16))), (0, fall(band(noise(0.12, 4), 300, 2200), 32) * 0.8))


@sound
def baque():
    return mix((0, fall(sweep(120, 45, 0.25, 0.5), 15)), (0, fall(band(noise(0.25, 5), 100, 1200), 16) * 0.6))


@sound
def escudo():
    return mix((0, bell(620, 0.5, 9)), (0, fall(band(noise(0.08, 6), 1500, 6000), 50) * 0.6), (0, fall(sweep(180, 90, 0.15), 22) * 0.6))


@sound
def casco():
    parts = [(0, golpe_forte() * 0.7)]
    for i in range(6):
        parts.append((0.05 + i * 0.045, fall(band(noise(0.07, 10 + i), 900 + i * 250, 4500), 50) * (0.9 - i * 0.1)))
    return mix(*parts)


@sound
def caixas():
    return mix(*[(at, baque() * v) for at, v in ((0, 0.8), (0.13, 1), (0.24, 0.7))], (0.02, fall(band(noise(0.35, 7), 300, 1800), 9) * 0.3))


@sound
def lata():
    return mix((0, bell(1150, 0.25, 22, ((1, 1), (1.53, 0.8), (2.4, 0.5)))), (0, fall(band(noise(0.05, 8), 2000, 7000), 60) * 0.5))


@sound
def porta():
    return mix((0, np.tanh(2 * fall(sweep(140, 50, 0.3, 0.5), 12))), (0.0, fall(band(noise(0.3, 9), 150, 2500), 20)), (0.07, bell(420, 0.2, 25) * 0.25))


# ---- lâminas e projéteis ----
@sound
def corte():
    return mix((0, swell(moving_band(noise(0.18, 20), 1800, 6500, 0.6), 0.35)), (0.05, bell(3100, 0.14, 34) * 0.05))


@sound
def serra():
    t = time(0.36)
    motor = signal.sawtooth(2 * np.pi * np.cumsum(170 + 120 * np.minimum(1, t / 0.12)) / RATE)
    return swell(band(motor, 300, 4500) * (0.75 + 0.25 * np.sin(2 * np.pi * 46 * t)) + band(noise(0.36, 21), 2500, 7500) * 0.35, 0.3)


@sound
def garras():
    return mix(*[(i * 0.055, swell(moving_band(noise(0.13, 22 + i), 3200, 1100, 0.5), 0.3)) for i in range(3)])


@sound
def mordida():
    return mix((0, swell(moving_band(noise(0.1, 26), 500, 1500, 0.6), 0.7) * 0.6), (0.09, fall(sweep(260, 90, 0.09), 34)), (0.09, fall(band(noise(0.08, 27), 700, 4200), 48)))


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
    crackle = band(noise(0.6, 31), 1200, 6000) * (np.random.default_rng(32).random(int(RATE * 0.6)) > 0.985)
    return mix((0, swell(moving_band(noise(0.6, 33), 380, 900, 0.9), 0.25)), (0, band(crackle, 900, None) * 0.7))


@sound
def explosao():
    return mix(
        (0, np.tanh(3 * fall(sweep(130, 30, 0.7, 0.4), 6))), (0, np.tanh(2 * fall(band(noise(0.8, 34), None, 1800), 6))),
        (0, fall(band(noise(0.12, 35), 1500, 7000), 30) * 0.6),
    )


@sound
def explosao_magica():
    return mix((0, fall(moving_band(noise(0.5, 36), 3200, 400, 0.8), 7) * 1.3), (0, fall(sweep(900, 140, 0.45, 0.5), 8) * 0.6), (0.04, bell(1320, 0.4, 11) * 0.2))


@sound
def choque():
    t = time(0.34)
    buzz = signal.sawtooth(2 * np.pi * 110 * t) * (np.repeat(np.random.default_rng(37).random(int(t.size / 220) + 1), 220)[:t.size] > 0.35)
    return fall(np.tanh(3 * band(buzz + noise(0.34, 38) * 0.5, 900, 6500)), 8)


@sound
def agua():
    drops = [(0.04 + i * 0.05, fall(sweep(500 + i * 160, 1100 + i * 190, 0.06), 40) * 0.3) for i in range(5)]
    return mix((0, fall(moving_band(noise(0.45, 39), 2600, 700, 0.9), 8)), *drops)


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
    return fall(band(noise(0.55, 43), 2200, 8000), 6, 0.03)


@sound
def veneno():
    return mix((0, swell(band(noise(0.45, 44), 700, 2400), 0.3) * 0.5), (0.02, fall(sweep(300, 170, 0.4) * np.sin(2 * np.pi * 11 * time(0.4)), 5)))


@sound
def gotas():
    return mix(*[(i * 0.08, fall(sweep(f, f * 0.55, 0.07), 30)) for i, f in enumerate((640, 520, 700))])


# ---- objetos ----
@sound
def papel():
    x = noise(0.26, 45) * (0.4 + 0.6 * np.repeat(np.random.default_rng(46).random(27), 220)[:int(RATE * 0.26)])
    return swell(band(x, 2200, 8000), 0.3)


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
def conjura():
    return mix(*[(i * 0.07, fall(np.sin(2 * np.pi * f * time(0.4)), 6, 0.05)) for i, f in enumerate((392, 494, 587, 784))])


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
    return mix((0, fall(band(noise(0.18, 54), 2500, 9000), 24)), *glass)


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
    t = time(1.1)
    growl = np.tanh(3 * signal.sawtooth(2 * np.pi * np.cumsum(70 - 18 * t + 4 * np.sin(2 * np.pi * 23 * t)) / RATE))
    return swell(band(growl, 50, 900) + band(noise(1.1, 55), 80, 500) * 0.6, 0.2)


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


def loudest(x):
    size = int(RATE * 0.06)
    power = np.convolve(x ** 2, np.ones(size) / size, "same") if x.size > size else np.array([np.mean(x ** 2)])
    return np.sqrt(power.max())


def finish(name, x):
    x = band(x, 40, None)
    edge = min(x.size // 4, int(RATE * 0.012))
    x[-edge:] *= np.linspace(1, 0, edge)
    x *= LOUDNESS * 10 ** (-SOFTER.get(name, 0) / 20) / loudest(x)
    # Só arredonda os picos que passariam do limite.
    over = np.abs(x) > 0.6
    x[over] = np.sign(x[over]) * (0.6 + (PEAK - 0.6) * np.tanh((np.abs(x[over]) - 0.6) / (PEAK - 0.6)))
    return x


if __name__ == "__main__":
    folder = sys.argv[1] if len(sys.argv) > 1 else "assets/sons/batalha"
    os.makedirs(folder, exist_ok=True)
    for name, make in SOUNDS.items():
        data = finish(name, make())
        with wave.open(f"{folder}/{name}.wav", "wb") as out:
            out.setnchannels(1)
            out.setsampwidth(2)
            out.setframerate(RATE)
            out.writeframes((data * 32767).astype("<i2").tobytes())
