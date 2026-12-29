"""Gera o som de fundo dos lugares: python tools/sons_fundo.py (na raiz do projeto, precisa do pacote soundfile).

Cada fundo é um círculo: o ruído já nasce periódico e o que passa do fim entra no começo. Por isso repete sem emenda.
"""
import os
import sys

import numpy as np
from scipy import signal

import sintese

sintese.RATE = 44100

from sintese import RATE, band, bell, fall, noise, sweep, swell, time

SECONDS = 40
SIZE = RATE * SECONDS
LOUDNESS = 0.045
PEAK = 0.5


class Scene:
    def __init__(self, seed):
        self.rng = np.random.default_rng(seed)
        self.out = np.zeros((SIZE, 2))

    def wave(self, turns, low=0.0, high=1.0):
        """Vai e volta um número inteiro de vezes, para fechar o círculo."""
        phase = self.rng.random() * 2 * np.pi
        return low + (high - low) * (0.5 + 0.5 * np.sin(2 * np.pi * turns * np.arange(SIZE) / SIZE + phase))

    def air(self, low, high, volume, *waves):
        """Chiado contínuo entre low e high Hz, diferente em cada ouvido."""
        freqs = np.fft.rfftfreq(SIZE, 1 / RATE)
        shape = 1 / np.sqrt(1 + (low / np.maximum(freqs, 1)) ** 4) / np.sqrt(1 + (freqs / high) ** 4)
        for side in (0, 1):
            x = np.fft.irfft(np.fft.rfft(self.rng.normal(size=SIZE)) * shape, SIZE)
            x *= volume / np.std(x)
            for wave in waves:
                x = x * wave
            self.out[:, side] += x

    def hum(self, freqs, volume, *waves):
        """Tom contínuo. As frequências são arredondadas para caber certo no círculo."""
        t = np.arange(SIZE) / RATE
        for side in (0, 1):
            x = sum(np.sin(2 * np.pi * round(f * SECONDS) / SECONDS * t + side * i) / (i + 1) for i, f in enumerate(freqs)) * volume
            for wave in waves:
                x = x * wave
            self.out[:, side] += x

    def add(self, at, x, volume=1.0, pan=0.5):
        spots = (int(at * RATE) + np.arange(x.size)) % SIZE
        for side, share in ((0, 1 - pan), (1, pan)):
            np.add.at(self.out[:, side], spots, x * volume * np.sqrt(share))

    def scatter(self, count, make, volume, far=0.6):
        """Espalha sons pelo círculo, sem dois colados. far: quanto o volume varia com a distância."""
        for i in range(count):
            at = (i + self.rng.random() * 0.8) * SECONDS / count
            self.add(at, make(self.rng), volume * (1 - far * self.rng.random()), 0.1 + 0.8 * self.rng.random())

    def echo(self, seconds, wet):
        """Eco do lugar, também em círculo."""
        for side in (0, 1):
            tail = band(noise(seconds, 700 + side), 150, 4000) * np.exp(-time(seconds) * 6 / seconds)
            tail /= np.sqrt(np.sum(tail ** 2))
            spectrum = np.fft.rfft(self.out[:, side]) * np.fft.rfft(tail, SIZE)
            self.out[:, side] += np.fft.irfft(spectrum, SIZE) * wet

    def finish(self, softer=0.0):
        x = self.out - self.out.mean(0)
        x *= LOUDNESS * 10 ** (-softer / 20) / np.sqrt(np.mean(x ** 2))
        return np.tanh(x / PEAK) * PEAK


# ---- peças ----
def bird(rng):
    base = 2200 + rng.random() * 2200
    song = np.zeros(int(RATE * 1.4))
    bend, step = 0.75 + rng.random() * 0.5, 0.09 + rng.random() * 0.08
    for i in range(rng.integers(2, 7)):
        note = sweep(base * (0.92 + rng.random() * 0.16), base * bend, 0.08, 1) * np.sin(np.pi * time(0.08) / 0.08) ** 2
        begin = int(i * step * RATE)
        song[begin:begin + note.size] += note
    return song


def frog(rng):
    pulse = signal.sawtooth(2 * np.pi * (95 + rng.random() * 40) * time(0.35))
    return swell(band(pulse, 350, 1500) * (np.sin(2 * np.pi * 24 * time(0.35)) > 0), 0.4)


def ripple(rng):
    freq = 280 + rng.random() * 500
    return fall(sweep(freq, freq * 1.7, 0.14), 22, 0.01)


def crow(rng):
    t = time(0.35)
    cords = signal.sawtooth(2 * np.pi * np.cumsum(560 - 260 * t) / RATE) * (0.6 + 0.4 * signal.square(2 * np.pi * 70 * t))
    caw = swell(band(cords, 900, 2600), 0.25)
    return np.concatenate((caw, np.zeros(int(RATE * 0.15)), caw * 0.8))


def creak(low, high, seconds):
    def make(rng):
        freq = low + rng.random() * (high - low)
        ticks = signal.sawtooth(2 * np.pi * np.cumsum(np.linspace(freq * 0.5, freq, int(RATE * seconds))) / RATE)
        return swell(band(ticks, 250, 1800), 0.4)
    return make


def drop(rng):
    return fall(sweep(900 + rng.random() * 500, 1900, 0.06), 45, 0.002)


def gust(rng):
    return swell(band(noise(3.5, int(rng.integers(1e6))), 250, 1100), 0.5)


def steam(rng):
    return swell(band(noise(1.6, int(rng.integers(1e6))), 2200, 9000), 0.15)


def bubble(rng):
    freq = 60 + rng.random() * 70
    return fall(sweep(freq, freq * 2.2, 0.25), 11, 0.02)


def crackle(rng):
    return fall(band(noise(0.03, int(rng.integers(1e6))), 900, 9000), 150)


def typing(rng):
    """Uma linha na máquina de escrever, com o sininho no fim de algumas."""
    line = np.zeros(int(RATE * 3.2))
    at = 0.0
    while at < 2.0:
        key = fall(band(noise(0.03, int(rng.integers(1e6))), 900, 5000), 140) + fall(sweep(320, 160, 0.03), 120) * 0.5
        begin = int(at * RATE)
        line[begin:begin + key.size] += key * (0.6 + 0.4 * rng.random())
        at += 0.07 + rng.random() * 0.13
    if rng.random() < 0.5:
        ding = bell(2093, 0.8, 6) * 0.35
        begin = int(2.2 * RATE)
        line[begin:begin + ding.size] += ding
    return line


# ---- lugares ----
def floresta():
    s = Scene(1)
    s.air(150, 900, 1.0, s.wave(4, 0.4), s.wave(7, 0.6))
    s.air(2500, 6500, 0.28, s.wave(6, 0.2), s.wave(9, 0.5))
    s.scatter(20, bird, 0.95, 0.8)
    s.echo(1.0, 0.25)
    return s.finish()


def lago():
    s = Scene(2)
    s.air(120, 700, 0.9, s.wave(4, 0.4))
    s.air(400, 2200, 0.5, s.wave(13, 0.1) ** 2)
    s.scatter(60, ripple, 0.7)
    s.scatter(9, bird, 0.7, 0.8)
    s.scatter(10, frog, 1.3)
    s.echo(0.8, 0.2)
    return s.finish()


def patio():
    s = Scene(3)
    s.air(130, 750, 1.0, s.wave(3, 0.3), s.wave(8, 0.6))
    s.scatter(4, gust, 1.6)
    s.scatter(6, crow, 0.8, 0.7)
    s.scatter(8, creak(24, 40, 0.9), 0.8, 0.5)
    s.echo(1.6, 0.3)
    return s.finish()


def escola():
    s = Scene(4)
    s.air(90, 420, 0.8, s.wave(3, 0.5))
    # Lâmpada fria e o relógio de parede.
    s.hum((120, 240, 360), 0.16, s.wave(2, 0.6))
    for second in range(SECONDS):
        tick = fall(band(noise(0.03, 40 + second % 2), 1400 if second % 2 else 1000, 5000), 160)
        s.add(second, tick, 2.4, 0.35)
    s.scatter(5, creak(30, 55, 0.8), 1.0, 0.5)
    s.scatter(6, drop, 1.2)
    s.echo(1.8, 0.45)
    return s.finish(2)


def deserto():
    s = Scene(5)
    s.air(180, 800, 1.0, s.wave(3, 0.3), s.wave(5, 0.5))
    s.air(3000, 8000, 0.25, s.wave(5, 0.1) ** 2)
    s.scatter(6, gust, 1.5)
    # O cavalo de pau das bombas de óleo: sobe, range, desce e bate.
    for i in range(10):
        s.add(i * 4.0, creak(18, 26, 1.4)(s.rng), 0.9, 0.75)
        s.add(i * 4.0 + 2.0, fall(sweep(120, 55, 0.35), 9), 1.6, 0.75)
    s.echo(1.2, 0.2)
    return s.finish()


def tempestade():
    s = Scene(6)
    s.air(200, 1300, 1.2, s.wave(5, 0.4), s.wave(11, 0.6))
    s.air(2500, 9000, 0.5, s.wave(7, 0.3))
    s.scatter(9, gust, 2.6)
    s.scatter(6, creak(20, 34, 1.0), 1.0)
    return s.finish(-2)


def refinaria():
    s = Scene(7)
    s.air(60, 300, 1.0, s.wave(40, 0.6))
    s.hum((55, 110, 165), 0.45, s.wave(20, 0.6))
    s.scatter(9, steam, 0.8)
    for i in range(20):
        s.add(i * 2.0, fall(sweep(150, 70, 0.2), 16) + bell(410, 0.2, 25)[:int(RATE * 0.2)] * 0.25, 1.1, 0.3)
    s.scatter(12, drop, 0.9)
    s.echo(1.6, 0.35)
    return s.finish()


def torre():
    s = Scene(8)
    s.air(160, 620, 1.0, s.wave(3, 0.2), s.wave(5, 0.5))
    # Vento assobiando na fresta, em duas alturas.
    s.air(520, 560, 0.35, s.wave(2, 0.0) ** 2)
    s.air(690, 740, 0.22, s.wave(3, 0.0) ** 2)
    s.scatter(4, lambda rng: bell((1319, 1568, 1760)[rng.integers(3)], 2.2, 2.2, ((1, 1), (2.76, 0.2))), 0.5, 0.5)
    s.scatter(5, drop, 0.9)
    s.echo(3.0, 0.7)
    return s.finish()


def lava():
    s = Scene(9)
    s.air(40, 220, 1.3, s.wave(5, 0.5), s.wave(9, 0.6))
    s.air(500, 2400, 0.3, s.wave(7, 0.4))
    s.scatter(50, bubble, 1.8)
    s.scatter(160, crackle, 0.9)
    s.scatter(4, gust, 1.0)
    s.echo(1.4, 0.3)
    return s.finish()


def castelo():
    s = Scene(10)
    s.air(80, 380, 1.0, s.wave(3, 0.5))
    s.air(300, 1200, 0.3, s.wave(23, 0.4), s.wave(37, 0.5))
    s.scatter(170, crackle, 0.9)
    s.scatter(8, typing, 0.75, 0.6)
    s.echo(2.2, 0.5)
    return s.finish()


def chuva():
    """Chuva lá fora, vista de dentro da masmorra: a tela de título."""
    s = Scene(11)
    s.air(700, 6500, 1.0, s.wave(5, 0.7), s.wave(9, 0.8))
    s.air(150, 600, 0.5, s.wave(3, 0.4), s.wave(7, 0.6))
    s.scatter(26, drop, 1.6)
    s.scatter(120, crackle, 0.8)
    s.echo(1.8, 0.25)
    return s.finish(4)


# ---- trovões ----
def thunder(seed, seconds, near):
    """Estalo, depois o ronco que rola e vai embora. near: 1 é em cima da torre, 0 é longe."""
    rng = np.random.default_rng(seed)
    out = np.zeros((int(RATE * seconds), 2))
    rolls = [(0.0, 1.0)] + [(at, 0.75 - 0.5 * at / seconds) for at in np.sort(rng.uniform(0.25, seconds * 0.55, 6))]
    for side in (0, 1):
        for i, (at, volume) in enumerate(rolls):
            size = seconds - at
            roll = band(noise(size, seed * 100 + i * 10 + side), 55, 260 + 420 * near) + band(noise(size, seed * 100 + i * 10 + side + 5), 250, 1300) * (0.25 + 0.35 * near)
            t = time(size)[:roll.size]
            roll = roll * (1 - np.exp(-t * (14 + 30 * near))) * np.exp(-t * (2.6 + rng.random()))
            begin = int(at * RATE)
            end = min(len(out), begin + roll.size)
            out[begin:end, side] += roll[:end - begin] * volume
        crack = band(noise(0.35, seed + side), 700, 6000) * np.exp(-time(0.35) * 16) * near
        out[:crack.size, side] += crack * 0.55
    out *= np.linspace(1, 0, len(out))[:, None] ** 0.7
    return np.tanh(out / np.abs(out).max() * 1.6) * (0.16 + 0.14 * near)


def trovao_1():
    return thunder(61, 4.5, 0.9)


def trovao_2():
    return thunder(62, 5.0, 0.5)


def trovao_3():
    return thunder(63, 5.5, 0.15)


PLACES = (floresta, lago, patio, escola, deserto, tempestade, refinaria, torre, lava, castelo, chuva)
THUNDERS = (trovao_1, trovao_2, trovao_3)

if __name__ == "__main__":
    import soundfile

    folder = sys.argv[1] if len(sys.argv) > 1 else "assets/sons/fundo"
    os.makedirs(folder, exist_ok=True)
    for make in PLACES + THUNDERS:
        x = make()
        with soundfile.SoundFile(f"{folder}/{make.__name__}.ogg", "w", RATE, 2, format="OGG", subtype="VORBIS") as out:
            # Em blocos: de uma vez só, o codificador estoura a pilha.
            for i in range(0, len(x), RATE):
                out.write(x[i:i + RATE])
