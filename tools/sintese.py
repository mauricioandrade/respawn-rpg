"""Peças para sintetizar sons, usadas por sons_batalha.py e sons_mundo.py.

Todo som sai com o mesmo volume percebido, medido no trecho mais forte de 60 ms.
"""
import os
import sys
import wave

import numpy as np
from scipy import signal

RATE = 22050
LOUDNESS = 0.2
PEAK = 0.92


class Bank:
    """Conjunto de sons de um arquivo: decore cada função com @bank.sound e grave com bank.save()."""

    def __init__(self, folder, softer, rooms=None):
        """rooms: eco de cada som, em (segundos, quanto). None: tudo em mono e sem eco."""
        self.folder = folder
        self.softer = softer
        self.rooms = rooms
        self.sounds = {}

    def sound(self, function):
        self.sounds[function.__name__] = function
        return function

    def save(self, loops=()):
        """loops: sons que repetem, e por isso não baixam no fim."""
        folder = sys.argv[1] if len(sys.argv) > 1 else self.folder
        os.makedirs(folder, exist_ok=True)
        for name, make in self.sounds.items():
            data = make()
            if self.rooms is not None:
                data = place(brighten(data), *self.rooms.get(name, self.rooms["padrao"]))
            data = finish(data, self.softer.get(name, 0), name in loops)
            with wave.open(f"{folder}/{name}.wav", "wb") as out:
                out.setnchannels(data.ndim)
                out.setsampwidth(2)
                out.setframerate(RATE)
                out.writeframes((data * 32767).astype("<i2").tobytes())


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


def brighten(x):
    """Agudos tirados do próprio som, para ele não soar abafado."""
    edge = np.abs(band(x, 1500, 8000))
    return x + band(edge, 5000, None) * 0.8


def place(x, seconds, wet):
    """Estéreo: um eco curto do lugar, diferente em cada ouvido. Sem eco, os dois lados ficam iguais."""
    if wet == 0:
        return np.stack((x, x), 1)
    sides = []
    for seed in (901, 902):
        echo = band(noise(seconds, seed), 200, 5500) * np.exp(-time(seconds) * 6.5 / seconds)
        echo /= np.sqrt(np.sum(echo ** 2))
        tail = signal.fftconvolve(x, echo)
        sides.append(np.pad(x, (0, tail.size - x.size)) + tail * wet)
    out = np.stack(sides, 1)
    # Corta o fim que ninguém mais ouve.
    heard = np.flatnonzero(np.abs(out).max(1) > np.abs(out).max() * 0.004)
    return out[:heard[-1] + 1]


def loudest(x):
    if x.ndim == 2:
        x = x.mean(1)
    size = int(RATE * 0.06)
    power = np.convolve(x ** 2, np.ones(size) / size, "same") if x.size > size else np.array([np.mean(x ** 2)])
    return np.sqrt(power.max())


def finish(x, softer, is_loop=False):
    x = band(x.T, 40, None).T
    edge = min(len(x) // 4, int(RATE * 0.012))
    if not is_loop:
        x[-edge:] = (x[-edge:].T * np.linspace(1, 0, edge)).T
    x *= LOUDNESS * 10 ** (-softer / 20) / loudest(x)
    # Só arredonda os picos que passariam do limite.
    over = np.abs(x) > 0.6
    x[over] = np.sign(x[over]) * (0.6 + (PEAK - 0.6) * np.tanh((np.abs(x[over]) - 0.6) / (PEAK - 0.6)))
    return x
