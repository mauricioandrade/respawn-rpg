"""Compõe as músicas do jogo: python tools/musica.py (na raiz do projeto). Precisa do pacote soundfile.

As músicas são originais. Cada uma é uma lista de trechos com acordes e melodia, em batidas,
e repete sem emenda: a cauda das últimas notas entra no começo.
"""
import os
import sys

import numpy as np
from scipy import signal

RATE = 32000
NAMES = {"C": 0, "D": 2, "E": 4, "F": 5, "G": 7, "A": 9, "B": 11}
CHORDS = {"": (0, 4, 7), "m": (0, 3, 7), "7": (0, 4, 10), "dim": (0, 3, 6), "sus": (0, 5, 7)}
PEAK = 0.8


def pitch(name):
    """'C#5' ou 'Bb4' em número MIDI."""
    step = NAMES[name[0]] + name.count("#") - name[1:].count("b")
    return step + 12 * (int(name[-1]) + 1)


def hertz(midi):
    return 440.0 * 2 ** ((midi - 69) / 12)


def chord(name):
    """'Bbm' vira (nota de baixo, notas do acorde), em MIDI, perto do dó central."""
    size = 2 if len(name) > 1 and name[1] in "#b" else 1
    root = pitch(name[:size] + "3")
    return root, [root + step for step in CHORDS[name[size:]]]


def lowpass(x, freq):
    return signal.sosfilt(signal.butter(2, freq, "low", fs=RATE, output="sos"), x)


def highpass(x, freq):
    return signal.sosfilt(signal.butter(2, freq, "high", fs=RATE, output="sos"), x)


def saw(phase):
    return 2 * (phase % 1) - 1


def pulse(phase, duty):
    return np.where(phase % 1 < duty, 1.0, -1.0) - (2 * duty - 1)


def shape(size, attack, decay, level, release):
    """Sobe, cai até level e solta no fim, tudo em segundos."""
    t = np.arange(size) / RATE
    body = level + (1 - level) * np.exp(-t / decay)
    left = np.clip((size / RATE - t) / release, 0, 1)
    return np.minimum(1, t / attack) * body * left


class Song:
    def __init__(self, bpm, beats):
        self.beat = 60.0 / bpm
        self.size = int(round(beats * self.beat * RATE))
        self.tracks = {}

    def add(self, track, at, x, volume=1.0, pan=0.0):
        """Soma x a partir da batida at. O que passa do fim volta para o começo."""
        out = self.tracks.setdefault(track, np.zeros((self.size, 2)))
        place = (int(round(at * self.beat * RATE)) + np.arange(x.size)) % self.size
        angle = (pan + 1) * np.pi / 4
        np.add.at(out, place, np.outer(x * volume, (np.cos(angle), np.sin(angle))) * np.sqrt(2))

    def seconds(self, beats):
        return int(beats * self.beat * RATE)

    def echo(self, track, beats, volume, times=3):
        dry = self.tracks[track]
        wet = dry.copy()
        for i in range(1, times + 1):
            repeat = np.roll(dry, self.seconds(beats * i), axis=0) * volume ** i
            wet += repeat[:, ::-1] if i % 2 else repeat
        self.tracks[track] = wet

    def master(self, levels, loudness=0.11):
        out = sum(x * levels.get(name, 1.0) for name, x in self.tracks.items())
        out -= out.mean(axis=0)
        out *= loudness / np.sqrt(np.mean(out ** 2))
        # Joelho suave: só os picos são achatados.
        over = np.abs(out) > 0.45
        out[over] = np.sign(out[over]) * (0.45 + (PEAK - 0.45) * np.tanh((np.abs(out[over]) - 0.45) / (PEAK - 0.45)))
        return out


# ---- instrumentos ----
def lead(midi, size, duty=0.25):
    t = np.arange(size) / RATE
    vibrato = 1 + 0.006 * np.sin(2 * np.pi * 5.8 * t) * np.clip((t - 0.18) / 0.15, 0, 1)
    phase = np.cumsum(hertz(midi) * vibrato) / RATE
    x = pulse(phase, duty) * 0.7 + saw(phase * 1.004) * 0.35
    return lowpass(x, 5200) * shape(size, 0.006, 0.22, 0.62, 0.05)


def pluck(midi, size):
    phase = hertz(midi) * np.arange(size) / RATE
    return lowpass(pulse(phase, 0.125), 4200) * shape(size, 0.003, 0.07, 0.12, 0.02)


def bass(midi, size):
    phase = hertz(midi) * np.arange(size) / RATE
    x = np.tanh(1.6 * (saw(phase) * 0.6 + np.sin(2 * np.pi * phase) * 0.9))
    return lowpass(x, 1100) * shape(size, 0.004, 0.16, 0.55, 0.03)


def strings(midi, size):
    t = np.arange(size) / RATE
    x = sum(saw(hertz(midi) * k * t + i * 0.37) for i, k in enumerate((0.994, 1.0, 1.007)))
    return lowpass(x, 1900) * shape(size, 0.09, 1.0, 0.9, 0.12) / 3


def brass(midi, size):
    phase = np.cumsum(hertz(midi) * (1 + 0.02 * np.exp(-np.arange(size) / RATE / 0.02))) / RATE
    return lowpass(saw(phase) + saw(phase * 1.005), 2600) * shape(size, 0.012, 0.12, 0.6, 0.04) / 2


def flute(midi, size):
    t = np.arange(size) / RATE
    vibrato = 1 + 0.004 * np.sin(2 * np.pi * 5.2 * t) * np.clip((t - 0.25) / 0.2, 0, 1)
    phase = 2 * np.pi * np.cumsum(hertz(midi) * vibrato) / RATE
    breath = lowpass(np.random.default_rng(int(midi) * 7919 + size).normal(size=size), 3000) * 0.05
    x = np.sin(phase) + 0.28 * np.sin(2 * phase) + 0.1 * np.sin(3 * phase) + breath
    return x * shape(size, 0.035, 0.5, 0.75, 0.08)


def celesta(midi, size):
    """Caixinha de música: soa além da nota."""
    t = np.arange(size + int(RATE * 0.5)) / RATE
    f = 2 * np.pi * hertz(midi) * t
    x = np.sin(f) * np.exp(-t / 0.4) + 0.35 * np.sin(4 * f) * np.exp(-t / 0.12) + 0.15 * np.sin(6.2 * f) * np.exp(-t / 0.05)
    return x * np.minimum(1, t / 0.003) * np.clip((t[-1] - t) / 0.1, 0, 1)


def strum(midi, size):
    """Corda dedilhada, de harpa ou alaúde."""
    t = np.arange(size + int(RATE * 0.35)) / RATE
    x = sum(np.sin(2 * np.pi * hertz(midi) * k * t) / k * np.exp(-t * (2.2 + 1.7 * k)) for k in range(1, 7))
    return x * np.minimum(1, t / 0.002) * np.clip((t[-1] - t) / 0.1, 0, 1)


def reed(midi, size):
    """Palheta do deserto, com a nota chegando de baixo."""
    t = np.arange(size) / RATE
    bend = 1 - 0.03 * np.exp(-t / 0.04) + 0.008 * np.sin(2 * np.pi * 5.5 * t) * np.clip((t - 0.2) / 0.2, 0, 1)
    phase = np.cumsum(hertz(midi) * bend) / RATE
    return highpass(lowpass(pulse(phase, 0.38) + 0.4 * saw(phase), 2800), 350) * shape(size, 0.02, 0.4, 0.7, 0.05)


def organ(midi, size):
    t = np.arange(size) / RATE
    pipes = ((0.5, 0.5), (1, 1), (2, 0.6), (3, 0.35), (4, 0.3), (6, 0.15), (8, 0.12))
    x = sum(np.sin(2 * np.pi * hertz(midi) * k * t * (1 + 0.0008 * i) + i) * volume for i, (k, volume) in enumerate(pipes))
    return x * (1 + 0.06 * np.sin(2 * np.pi * 6.3 * t)) * shape(size, 0.025, 2, 0.95, 0.07) / 2.4


def voice(midi, size):
    """Coro cantando "a": o som passa só pelas faixas da boca."""
    t = np.arange(size) / RATE
    phase = np.cumsum(hertz(midi) * (1 + 0.005 * np.sin(2 * np.pi * 5.1 * t + midi))) / RATE
    cords = saw(phase) + saw(phase * 1.006) + saw(phase * 0.995)
    mouth = ((250, 900, 1), (950, 1500, 0.8), (2400, 3200, 0.3))
    x = sum(signal.sosfilt(signal.butter(2, (low, high), "band", fs=RATE, output="sos"), cords) * volume for low, high, volume in mouth)
    return x * shape(size, 0.07, 1.5, 0.9, 0.12) / 3


# ---- bateria ----
def kick():
    t = np.arange(int(RATE * 0.26)) / RATE
    return np.tanh(2.2 * np.sin(2 * np.pi * (48 * t + 9.5 * (1 - np.exp(-t / 0.032)))) * np.exp(-t / 0.085))


def snare(seed):
    size = int(RATE * 0.22)
    t = np.arange(size) / RATE
    rattle = highpass(np.random.default_rng(seed).normal(size=size), 1400) * np.exp(-t / 0.06)
    return rattle * 0.42 + np.sin(2 * np.pi * (185 * t + 3 * (1 - np.exp(-t / 0.02)))) * np.exp(-t / 0.05) * 0.8


def hat(seed, length=0.03):
    size = int(RATE * length * 6)
    return highpass(np.random.default_rng(seed).normal(size=size), 7000) * np.exp(-np.arange(size) / RATE / length) * 0.5


def crash(seed):
    size = int(RATE * 1.6)
    return highpass(np.random.default_rng(seed).normal(size=size), 3200) * np.exp(-np.arange(size) / RATE / 0.42) * 0.5


def tom(freq):
    t = np.arange(int(RATE * 0.28)) / RATE
    return np.sin(2 * np.pi * (freq * t + 2.5 * (1 - np.exp(-t / 0.05)))) * np.exp(-t / 0.1)


def timpani(midi):
    t = np.arange(int(RATE * 0.9)) / RATE
    skin = ((1, 1, 0.32), (1.5, 0.5, 0.2), (1.99, 0.3, 0.14))
    return np.tanh(1.5 * sum(
        np.sin(2 * np.pi * hertz(midi) * k * t + 0.8 * (1 - np.exp(-t / 0.03))) * volume * np.exp(-t / decay) for k, volume, decay in skin
    ))


def clank():
    """Metal da bomba de gasolina que virou trono."""
    t = np.arange(int(RATE * 0.8)) / RATE
    return sum(np.sin(2 * np.pi * freq * t) * np.exp(-t * decay) for freq, decay in ((523, 6), (1307, 9), (2110, 14), (3340, 22))) / 3


def melody(song, track, start, notes, play, volume=1.0, pan=0.0, shift=0):
    """notes: 'D5 1.5 | - .5 | ...' com nota e batidas. '-' é silêncio, '|' só separa compassos."""
    at = start
    words = [word for word in notes.split() if word != "|"]
    for name, length in zip(words[::2], words[1::2]):
        beats = float(length)
        if name != "-":
            song.add(track, at, play(pitch(name) + shift, song.seconds(beats * 0.94)), volume, pan)
        at += beats
    return at - start


# ---- lutas ----
THEME = "D5 .75 E5 .25 F5 .5 D5 .5 A5 1.5 G5 .5 | F5 .5 E5 .5 D5 .5 E5 .5 F5 1 D5 1 | D5 .75 F5 .25 Bb5 1 A5 .5 Bb5 .5 A5 .5 F5 .5 | G5 1.5 E5 .5 C5 1 E5 1 | "
BATTLE = [
    (
        "Dm Dm Bb C Dm F Gm A",
        THEME + "D5 .75 E5 .25 F5 .5 D5 .5 A5 1.5 G5 .5 | C6 1 A5 .5 F5 .5 A5 1 C6 1 | Bb5 .75 A5 .25 G5 .5 Bb5 .5 D6 1 Bb5 1 | A5 1.5 G5 .5 E5 .5 C#5 .5 A4 1",
    ),
    (
        "Dm Dm Bb C Bb C Dm A7",
        THEME + "D6 1 C6 .5 Bb5 .5 F5 1 Bb5 1 | E6 1 D6 .5 C6 .5 G5 1 C6 1 | D6 1.5 A5 .5 F5 .5 A5 .5 D6 1 | C#6 .5 E6 .5 C#6 .5 A5 .5 G5 .5 E5 .5 A5 1",
    ),
    (
        "Gm C F Bb Gm Edim A A7",
        "G5 2 Bb5 1 A5 1 | G5 1.5 E5 .5 C5 2 | A5 2 C6 1 Bb5 1 | A5 1.5 F5 .5 D5 2 | G5 1 A5 1 Bb5 1 D6 1 | Bb5 1 G5 1 E5 1 G5 1 | A5 3 E5 1 | C#6 .5 D6 .5 E6 1 C#6 1 A5 1",
    ),
    (
        "Bb C Am Dm Bb C Asus A",
        "F6 1.5 D6 .5 Bb5 1 D6 1 | E6 1.5 C6 .5 G5 1 C6 1 | E6 .5 C6 .5 A5 1 C6 .5 E6 .5 A5 1 | D6 1.5 A5 .5 F5 2 | D6 .5 D6 .5 C6 .5 Bb5 .5 F5 1 D5 1 | E5 .5 G5 .5 C6 1 E6 1 D6 1 | D6 1.5 A5 .5 E6 1 D6 1 | C#6 1 A5 .5 C#6 .5 E6 1 - 1",
    ),
]


BOSS = [
    (
        "Em F Em F Em G F B",
        "E5 .5 E5 .5 F5 .5 E5 .5 B5 1 G5 1 | A5 .5 C6 .5 A5 .5 F5 .5 C5 2 | E5 .5 E5 .5 F5 .5 E5 .5 B5 1 D6 1 | C6 1.5 A5 .5 F5 2 | E5 .75 F#5 .25 G5 .5 E5 .5 B5 1.5 A5 .5 | G5 .5 B5 .5 D6 1 B5 1 G5 1 | A5 1 C6 1 F6 1 C6 1 | B5 1 F#5 .5 B5 .5 D#6 1 B5 1",
    ),
    (
        "Em C Am B Em C F B",
        "E6 1.5 D6 .5 B5 1 G5 1 | C6 1.5 B5 .5 G5 1 E5 1 | A5 1 C6 1 E6 1.5 C6 .5 | D#6 1 B5 1 F#5 1 B5 1 | E6 1 G6 .5 F#6 .5 E6 1 B5 1 | G5 1 C6 1 E6 1 C6 1 | F6 1.5 E6 .5 C6 1 A5 1 | B5 1 D#6 1 F#6 2",
    ),
    (
        "Am Em F C Am Em F B",
        "A5 3 C6 1 | B5 2 G5 2 | A5 2 F5 1 C6 1 | G5 3 - 1 | C6 2 E6 1 A5 1 | B5 2 E5 1 G5 1 | F5 1 A5 1 C6 1 F6 1 | D#6 2 B5 1 F#5 1",
    ),
    (
        "C D Em Em C D B B7",
        "E6 1 E6 .5 D6 .5 C6 1 G5 1 | F#6 1 F#6 .5 E6 .5 D6 1 A5 1 | G6 1.5 F#6 .5 E6 1 B5 1 | E6 .5 D6 .5 B5 1 G5 1 E5 1 | C6 1 E6 1 G6 1 E6 1 | D6 1 F#6 1 A6 1 F#6 1 | B5 .5 D#6 .5 F#6 1 D#6 1 B5 1 | A5 .5 B5 .5 D#6 .5 F#6 .5 B5 1 - 1",
    ),
]


def battle():
    return fight(152, BATTLE)


def boss():
    return fight(170, BOSS)


def fight(bpm, parts):
    """Quatro partes: a terceira é a calma, e na quarta entra a segunda voz."""
    song = Song(bpm, 4 * sum(len(chords.split()) for chords, _ in parts))
    start = 0
    for part, (chords, notes) in enumerate(parts):
        names = chords.split()
        is_calm = part == 2
        length = melody(song, "lead", start, notes, lambda m, n: lead(m, n, 0.5 if is_calm else 0.25))
        assert abs(length - 4 * len(names)) < 1e-6, (part, length)
        if part == 3:
            melody(song, "harmony", start, notes, lambda m, n: lead(m, n, 0.125), 1.0, 0.3, -12)
        for bar, name in enumerate(names):
            at = start + bar * 4
            root, tones = chord(name)
            low = root - 12 if root - 12 >= 33 else root
            is_last = bar == len(names) - 1
            for i in range(8):
                step = 12 if i in (3, 6) else 7 if i == 7 and not is_calm else 0
                song.add("bass", at + i / 2, bass(low + step - (12 if low > 45 else 0), song.seconds(0.46)))
            high = [tones[k % 3] + 12 * (1 + k // 3) for k in (0, 1, 2, 3, 2, 1)]
            for i in range(16):
                song.add("arp", at + i / 4, pluck(high[i % 6], song.seconds(0.25)), 1.0, 0.55 if i % 2 else -0.55)
            for i, tone in enumerate(tones):
                song.add("pad", at, strings(tone + 12, song.seconds(3.96)), 1.0, (i - 1) * 0.6)
            if not is_calm:
                for hit in (0, 1.5, 3) if bar % 2 == 0 else (0, 1.5, 2.5, 3.5):
                    for tone in tones:
                        song.add("brass", at + hit, brass(tone + 12, song.seconds(0.4)), 1.0, -0.25)
            drums(song, at, bar, part, is_calm, is_last)
        start += 4 * len(names)
    song.echo("lead", 0.75, 0.26)
    song.echo("arp", 0.5, 0.3, 2)
    return song.master({
        "lead": 0.5, "harmony": 0.36, "bass": 0.44, "arp": 0.33, "pad": 0.36, "brass": 0.27,
        "kick": 0.5, "snare": 0.9, "hat": 0.6, "crash": 0.55, "tom": 0.55,
    })


def drums(song, at, bar, part, is_calm, is_last):
    seed = part * 100 + bar * 10
    if bar == 0:
        song.add("crash", at, crash(seed), 1.0, 0.2)
    for beat in (0, 2) if is_calm else (0, 0.75, 2, 2.5) if bar % 2 else (0, 1.5, 2):
        song.add("kick", at + beat, kick())
    for beat in (2,) if is_calm and bar < 4 else (1, 3):
        if not (is_last and beat == 3):
            song.add("snare", at + beat, snare(seed + int(beat)))
    for i in range(8):
        song.add("hat", at + i / 2, hat(seed + i, 0.09 if i == 7 else 0.03), 1.0 if i % 2 == 0 else 0.65, 0.3)
    if is_last:
        for i, freq in enumerate((190, 190, 140, 105)):
            song.add("tom", at + 3 + i / 4, tom(freq), 1.0, 0.4 - i * 0.27)
        song.add("snare", at + 3.75, snare(seed + 9))


# ---- o Rei Demônio ----
# Começa no motivo da batalha. A terceira parte é o tema do título: ele também queria voltar para casa.
KING = [
    (
        "Cm Cm Ab G Cm Eb Fm G",
        "C5 .75 D5 .25 Eb5 .5 C5 .5 G5 1.5 F5 .5 | Eb5 .5 D5 .5 C5 .5 D5 .5 Eb5 1 C5 1 | C5 .75 Eb5 .25 Ab5 1 G5 .5 Ab5 .5 G5 .5 Eb5 .5 | D5 1.5 B4 .5 G4 1 B4 1 | C5 .75 D5 .25 Eb5 .5 C5 .5 G5 1.5 Bb5 .5 | Bb5 1 G5 .5 Eb5 .5 G5 2 | Ab5 .75 G5 .25 F5 .5 Ab5 .5 C6 1.5 Ab5 .5 | B5 1 G5 1 D5 1 G5 1",
    ),
    (
        "Cm Db Cm Db Ab Bb G G7",
        "C6 1.5 B5 .5 C6 1 G5 1 | Db6 1.5 C6 .5 Ab5 1 F5 1 | Eb6 1.5 D6 .5 C6 1 G5 1 | F6 1 Db6 1 Ab5 1 Db6 1 | C6 .5 Eb6 .5 C6 1 Ab5 2 | D6 .5 F6 .5 D6 1 Bb5 2 | G5 .5 B5 .5 D6 1 F6 1.5 Eb6 .5 | D6 1 B5 1 G5 1 - 1",
    ),
    (
        "Eb Bb Cm Ab Eb Ab Fm G",
        "Eb5 .75 F5 .25 G5 .5 Eb5 .5 Bb5 2 | Ab5 .5 G5 .5 F5 1 D5 1 Bb4 1 | C5 .75 D5 .25 Eb5 .5 C5 .5 G5 2 | F5 .5 Eb5 .5 C5 1 Ab4 1 C5 1 | Eb5 .75 F5 .25 G5 .5 Eb5 .5 Bb5 1.5 Eb6 .5 | C6 1.5 Bb5 .5 Ab5 1 Eb5 1 | F5 1 Ab5 1 C6 1 Ab5 1 | G5 3 - 1",
    ),
    (
        "Cm Ab Fm Db Cm Ab G G7",
        "G6 1.5 F6 .5 Eb6 1 C6 1 | Eb6 1.5 D6 .5 C6 1 Ab5 1 | C6 .75 D6 .25 Eb6 .5 C6 .5 F6 2 | F6 1 Db6 1 Ab5 1 F5 1 | C6 .75 D6 .25 Eb6 .5 C6 .5 G6 2 | Eb6 1 C6 1 Ab5 1 C6 1 | B5 .5 D6 .5 F6 1 D6 1 B5 1 | G5 .5 B5 .5 D6 .5 F6 .5 G6 1 - 1",
    ),
]
KING_LEVELS = {
    1: {"lead": 0.55, "organ": 0.2, "bass": 0.24, "timpani": 0.36, "clock": 0.7, "clank": 0.4},
    2: {
        "lead": 0.46, "horn": 0.24, "organ": 0.2, "pad": 0.34, "bass": 0.42, "arp": 0.26, "brass": 0.25, "timpani": 0.35, "clock": 0.2,
        "clank": 0.25, "kick": 0.5, "snare": 0.85, "hat": 0.5, "crash": 0.55, "tom": 0.55,
    },
    3: {
        "lead": 0.44, "horn": 0.26, "voice": 0.5, "choir": 0.42, "organ": 0.18, "pad": 0.26, "bass": 0.36, "arp": 0.24, "brass": 0.27,
        "timpani": 0.35, "clock": 0.15, "clank": 0.25, "kick": 0.48, "snare": 0.85, "hat": 0.4, "crash": 0.55, "tom": 0.55,
    },
}


def king(stage):
    """Uma versão por etapa da luta, todas do mesmo tamanho: o jogo passa de uma para a outra no mesmo ponto."""
    song = Song(152, 128)
    for part, (chords, notes) in enumerate(KING):
        start = part * 32
        is_calm = part == 2
        king_melody(song, stage, part, start, notes, is_calm)
        for bar, name in enumerate(chords.split()):
            at = start + bar * 4
            root, tones = chord(name)
            low = root - 12 if root - 12 >= 33 else root
            low -= 12 if low > 45 else 0
            seed = part * 100 + bar * 10 + stage * 1000
            for i, tone in enumerate(tones):
                if stage == 1 or is_calm:
                    song.add("organ", at, organ(tone + 12 * (i > 0), song.seconds(3.96)), 1, (i - 1) * 0.5)
                else:
                    song.add("pad", at, strings(tone + 12, song.seconds(3.96)), 1, (i - 1) * 0.6)
                if stage == 3:
                    song.add("choir", at, voice(tone + (12 if part == 3 else 0), song.seconds(3.9)), 1, (i - 1) * 0.7)
            # O relógio de ponto não para nunca.
            ticks = 4 if stage == 1 else 8
            for i in range(ticks):
                song.add("clock", at + i * 4 / ticks, hat(seed + i, 0.01), 1 if i % 2 == 0 else 0.55, 0.5 if i % 2 else -0.5)
            if bar % 4 == 3:
                song.add("clank", at + 3, clank(), 1, 0.4)
            if stage == 1 or (is_calm and stage == 2):
                king_interview(song, stage, at, bar, low, seed, is_calm)
            else:
                king_fight(song, stage, at, bar, low, tones, seed, is_calm)
    song.echo("lead", 0.75, 0.26 if stage > 1 else 0.18)
    if "arp" in song.tracks:
        song.echo("arp", 0.5, 0.3, 2)
    song.echo("clank", 0.75, 0.4)
    return song.master(KING_LEVELS[stage], {1: 0.085, 2: 0.108, 3: 0.118}[stage])


def king_melody(song, stage, part, start, notes, is_calm):
    is_last = part == 3
    if stage == 1:
        melody(song, "lead", start, notes, organ, 1, -0.15, -12 if is_last else 0)
        return
    melody(song, "lead", start, notes, lambda m, n: lead(m, n, 0.5 if is_calm else 0.25))
    if not is_calm:
        melody(song, "horn", start, notes, brass, 1, -0.3, -12)
    if stage == 3:
        melody(song, "voice", start, notes, voice, 1, 0.25, -12 if is_last else 0)


def king_interview(song, stage, at, bar, low, seed, is_calm):
    """Baixo solto e tímpano: ele ainda está sentado."""
    is_last = bar == 7
    for beat, step in ((0, 0), (2.5, 7), (3, 0)):
        song.add("bass", at + beat, bass(low + step, song.seconds(1.4 if beat == 0 else 0.45)))
    for beat in (0,) if bar % 2 == 0 else (0, 3, 3.5):
        song.add("timpani", at + beat, timpani(low + 12 if low < 36 else low))
    if stage == 1 and is_last:
        for i in range(8):
            song.add("timpani", at + 2 + i / 4, timpani(43), 0.35 + 0.08 * i)
    if stage == 2 and is_calm and bar >= 4:
        for beat in (0, 2):
            song.add("kick", at + beat, kick())
        song.add("snare", at + 2, snare(seed), 0.7)
    if stage == 2 and is_last:
        for i in range(8):
            song.add("snare", at + 2 + i / 4, snare(seed + i), 0.35 + 0.09 * i)


def king_fight(song, stage, at, bar, low, tones, seed, is_calm):
    is_last = bar == 7
    is_fast = stage == 3 and not is_calm
    split = 2 if stage == 2 else 4
    for i in range(4 * split):
        step = 12 if i in ((3, 6) if stage == 2 else (3, 6, 11, 14)) else 0
        song.add("bass", at + i / split, bass(low + step, song.seconds(0.92 / split)))
    high = [tones[k % 3] + 12 * (1 + k // 3) for k in (0, 1, 2, 3, 2, 1)]
    for i in range(16):
        song.add("arp", at + i / 4, pluck(high[i % 6], song.seconds(0.25)), 1, 0.55 if i % 2 else -0.55)
    for beat in (0, 1.5, 3) if bar % 2 == 0 else (0, 1.5, 2.5, 3.5):
        for tone in tones:
            song.add("brass", at + beat, brass(tone + 12, song.seconds(0.4)), 1, 0.25)
    if bar == 0 or (stage == 3 and bar == 4):
        song.add("crash", at, crash(seed), 1, 0.2)
    song.add("timpani", at, timpani(low + 12 if low < 36 else low), 0.8)
    for beat in (0, 0.5, 1.5, 2, 2.5, 3.5) if is_fast else (0, 0.75, 2, 2.5) if bar % 2 else (0, 1.5, 2):
        song.add("kick", at + beat, kick())
    for beat in (1, 3):
        if not (is_last and beat == 3):
            song.add("snare", at + beat, snare(seed + beat))
    hats = 4 if is_fast else 2
    for i in range(4 * hats):
        song.add("hat", at + i / hats, hat(seed + i, 0.03), 1 if i % 2 == 0 else 0.55, 0.3)
    if is_last:
        for i, freq in enumerate((190, 190, 140, 105)):
            song.add("tom", at + 3 + i / 4, tom(freq), 1, 0.4 - i * 0.27)
        song.add("snare", at + 3.75, snare(seed + 9))


# ---- o Rival ----
def backwards(parts):
    """A mesma música de trás para a frente: compassos, notas e acordes."""
    out = []
    for chords, notes in parts:
        flipped = []
        for words in notes.split("|")[::-1]:
            pairs = words.split()
            for name, length in list(zip(pairs[::2], pairs[1::2]))[::-1]:
                flipped += [name, length]
        out.append((" ".join(chords.split()[::-1]), " ".join(flipped)))
    return out


def rival():
    """A batalha do avesso, com um reflexo que responde meia batida depois, do outro lado."""
    song = Song(158, 128)
    for part, (chords, notes) in enumerate(backwards(BATTLE)):
        start = part * 32
        is_calm = part == 2
        melody(song, "lead", start, notes, lambda m, n: lead(m, n, 0.5 if is_calm else 0.25), 1, -0.55)
        melody(song, "mirror", start + 0.5, notes, celesta if is_calm else lambda m, n: lead(m, n, 0.125), 1, 0.75)
        if part == 3:
            melody(song, "voice", start, notes, voice, 1, 0, -12)
        for bar, name in enumerate(chords.split()):
            at = start + bar * 4
            root, tones = chord(name)
            low = root - 12 if root - 12 >= 33 else root
            low -= 12 if low > 45 else 0
            for i, tone in enumerate(tones):
                song.add("choir", at, voice(tone + 12 * (part == 3), song.seconds(3.9)), 1, (i - 1) * 0.7)
            for i in range(8):
                song.add("bass", at + i / 2, bass(low + (12 if i in (1, 4) else 0), song.seconds(0.46)))
            high = [tones[k % 3] + 12 * (1 + k // 3) for k in (3, 2, 1, 0, 1, 2)]
            for i in range(16):
                note = pluck(high[i % 6], song.seconds(0.25)) if i % 2 else celesta(high[i % 6] + 12, song.seconds(0.2))
                song.add("arp", at + i / 4, note, 1, -0.6 if i % 2 else 0.6)
            rival_drums(song, at, bar, 5000 + part * 100 + bar * 10, is_calm)
    song.echo("mirror", 0.75, 0.3)
    song.echo("lead", 0.75, 0.18)
    return song.master({
        "lead": 0.44, "mirror": 0.24, "voice": 0.4, "choir": 0.34, "bass": 0.42, "arp": 0.17, "crash": 0.45, "kick": 0.5,
        "snare": 0.85, "sucked": 0.5, "hat": 0.5, "tom": 0.55,
    }, 0.108)


def rival_drums(song, at, bar, seed, is_calm):
    if bar == 0:
        # O prato também vem ao contrário, antes da hora.
        song.add("crash", at - 1.6 / song.beat, crash(seed)[::-1])
        song.add("crash", at, crash(seed + 1), 0.7)
    for beat in (0, 2) if is_calm else (0, 1.5, 2, 3.5) if bar % 2 else (0, 0.5, 2):
        song.add("kick", at + beat, kick())
    for beat in (2,) if is_calm else (1, 3):
        song.add("snare", at + beat, snare(seed + beat))
        if not is_calm and bar % 2:
            song.add("sucked", at + beat - 0.22 / song.beat, snare(seed + beat)[::-1], 0.5)
    for i in range(8):
        song.add("hat", at + i / 2, hat(seed + i), 1 if i % 2 else 0.6, -0.3)
    if bar == 7:
        for i, freq in enumerate((105, 140, 190, 190)):
            song.add("tom", at + 3 + i / 4, tom(freq), 1, -0.4 + i * 0.27)


# ---- título e regiões ----
TITLE = [
    (
        "D A Bm G D A G A",
        "D5 .75 E5 .25 F#5 .5 D5 .5 A5 2 | G5 .5 F#5 .5 E5 1 C#5 1 A4 1 | B4 .75 C#5 .25 D5 .5 B4 .5 F#5 2 | E5 .5 D5 .5 B4 1 G4 1 B4 1 | D5 .75 E5 .25 F#5 .5 D5 .5 A5 2 | C#5 1 E5 1 A5 1.5 G5 .5 | B5 1.5 A5 .5 G5 1 D5 1 | E5 3 - 1",
    ),
    (
        "Bm G D A Bm G Em A",
        "F#5 1.5 E5 .5 D5 1 B4 1 | D5 1 G5 1 B5 2 | A5 1.5 F#5 .5 D5 1 F#5 1 | E5 3 C#5 1 | D5 1 F#5 1 B5 1.5 A5 .5 | G5 1 B5 1 D6 2 | E6 1 D6 .5 B5 .5 G5 1 E5 1 | A5 2 C#6 2",
    ),
    (
        "D A Bm G D G A D",
        "D5 .75 E5 .25 F#5 .5 D5 .5 A5 1.5 D6 .5 | C#6 1 A5 1 E5 1 A5 1 | B5 .75 C#6 .25 D6 .5 B5 .5 F#5 1.5 A5 .5 | G5 1 B5 1 D6 2 | F#6 1.5 E6 .5 D6 1 A5 1 | B5 1 D6 .5 C#6 .5 B5 1 G5 1 | A5 1.5 B5 .5 C#6 1 E6 1 | D6 3 - 1",
    ),
]
LAKE = [
    (
        "G D Em C G D C D",
        "B4 1 D5 1 G5 1.5 F#5 .5 | A5 2 F#5 1 D5 1 | G5 1.5 F#5 .5 E5 1 B4 1 | C5 1 E5 1 G5 2 | B5 1.5 A5 .5 G5 1 D5 1 | F#5 1 A5 1 D5 2 | E5 1 G5 .5 F#5 .5 E5 1 C5 1 | D5 3 - 1",
    ),
    (
        "G D Em C G C D G",
        "B4 1 D5 1 G5 1.5 F#5 .5 | A5 2 F#5 1 A5 1 | B5 1.5 A5 .5 G5 1 E5 1 | G5 1 E5 1 C5 2 | D5 1 G5 1 B5 1 D6 1 | C6 1.5 B5 .5 G5 1 E5 1 | A5 1 F#5 1 D5 1 F#5 1 | G5 3 - 1",
    ),
    (
        "Em Bm C G Am Bm C D",
        "E5 2 G5 1 B5 1 | F#5 2 D5 1 B4 1 | C5 1 E5 1 G5 1 E5 1 | D5 3 - 1 | C5 1 E5 1 A5 1.5 G5 .5 | F#5 1 D5 1 B4 2 | E5 1 G5 1 C6 1 B5 1 | A5 3 - 1",
    ),
    (
        "C D Bm Em C D G G",
        "E5 1.5 F#5 .5 G5 1 C6 1 | D6 1.5 C6 .5 A5 1 F#5 1 | B5 1.5 A5 .5 F#5 1 D5 1 | G5 1 F#5 .5 E5 .5 B4 2 | C5 .5 D5 .5 E5 1 G5 1 A5 1 | F#5 1.5 G5 .5 A5 1 C6 1 | B5 1 G5 1 D5 1 B4 1 | G4 3 - 1",
    ),
]
WALTZ = "E5 1 A5 1 C6 1 | B5 .5 C6 .5 A5 2 | F5 1 A5 1 D6 1 | C6 .5 B5 .5 G#5 2 | "
WALTZ_END = ("Am Am Dm E F Dm E Am", WALTZ + "A5 1 C6 1 F5 1 | D6 1 A5 1 F5 1 | E5 .5 G#5 .5 B5 1 D6 1 | A5 2 - 1")
SCHOOL = [
    ("Am Am Dm E Am F Bdim E", WALTZ + "A5 .5 G#5 .5 A5 1 E5 1 | F5 .5 E5 .5 F5 1 C5 1 | D5 1 F5 1 B5 1 | G#5 2 - 1"),
    WALTZ_END,
    (
        "C G Am Em F C Dm E",
        "G5 2 E5 1 | D5 1 G5 1 B5 1 | C6 2 A5 1 | G5 1 E5 1 B4 1 | A5 2 F5 1 | E5 1 G5 1 C6 1 | D6 1 C6 .5 A5 .5 F5 1 | E5 1 G#5 1 B5 1",
    ),
    WALTZ_END,
    (
        "Am E Am Dm Bb F E E",
        "A5 1 - 1 A5 1 | G#5 1 - 1 G#5 1 | A5 1 C6 1 E6 1 | D6 2 A5 1 | Bb5 1 D6 1 F6 1 | C6 2 A5 1 | B5 1 G#5 1 E5 1 | G#5 2 - 1",
    ),
]
CARAVAN = (
    "E E F E E F Dm E",
    "E5 1.5 F5 .5 G#5 1 B5 1 | A5 .5 G#5 .5 F5 .5 G#5 .5 E5 2 | F5 1 A5 1 C6 1 A5 1 | B5 .5 A5 .5 G#5 3 | B5 1 E5 .5 F5 .5 G#5 2 | A5 .5 B5 .5 C6 1 A5 1 F5 1 | D5 .5 E5 .5 F5 1 A5 1 F5 1 | E5 3 - 1",
)
DESERT = [
    CARAVAN,
    (
        "Am G F E Am Dm F E",
        "C6 1.5 B5 .5 A5 1 E5 1 | B5 1.5 A5 .5 G5 1 D5 1 | A5 1.5 G5 .5 F5 1 C5 1 | G#5 1 F5 .5 G#5 .5 E5 2 | A5 .5 B5 .5 C6 1 E6 1.5 C6 .5 | D6 1 A5 1 F5 1 A5 1 | C6 1 A5 .5 G5 .5 F5 1 A5 1 | G#5 1 B5 1 E5 2",
    ),
    (
        "E E F E Dm F E E",
        "B4 3 E5 1 | G#5 1 F5 1 E5 2 | C5 3 F5 1 | E5 3 - 1 | D5 1 F5 1 A5 2 | C6 1.5 A5 .5 F5 2 | E5 .5 F5 .5 G#5 1 B5 2 | E5 3 - 1",
    ),
    CARAVAN,
]


def bars(song, parts, meter):
    """Toca a melodia de cada parte e devolve cada compasso: parte, número, batida e acorde."""
    start = 0
    for part, (chords, notes) in enumerate(parts):
        names = chords.split()
        for bar, words in enumerate(notes.split("|")):
            assert abs(sum(map(float, words.split()[1::2])) - meter) < 1e-6, (part, bar, words)
        assert bar == len(names) - 1, (part, bar)
        for bar, name in enumerate(names):
            root, tones = chord(name)
            yield part, bar, start + bar * meter, root - 12 if root > 45 else root, tones
        start += meter * len(names)


def sing(song, parts, meter, play, only=None, track="lead", shift=0):
    for part, (chords, notes) in enumerate(parts):
        if only is None or part in only:
            melody(song, track, part * 8 * meter, notes, play, 1.0, 0.0, shift)


def title():
    """Começa na caixinha de música e cresce até a orquestra. O motivo é o da batalha, em tom maior."""
    song = Song(92, 96)
    sing(song, TITLE, 4, celesta, (0,))
    sing(song, TITLE, 4, flute, (1,), "flute")
    sing(song, TITLE, 4, lambda m, n: lead(m, n, 0.5), (2,), "horn")
    sing(song, TITLE, 4, celesta, (2,), "lead", 12)
    for part, bar, at, low, tones in bars(song, TITLE, 4):
        for i, k in enumerate((0, 1, 2, 3, 4, 3, 2, 1)):
            song.add("harp", at + i / 2, strum(tones[k % 3] + 12 * (k // 3), song.seconds(0.5)), 1.0, 0.4 - i * 0.1)
        for i, tone in enumerate(tones):
            song.add("pad", at, strings(tone + 12, song.seconds(3.96)), 0.5 + 0.25 * part, (i - 1) * 0.6)
        if part > 0:
            for beat in (0, 2, 3) if part == 2 else (0, 2):
                song.add("bass", at + beat, bass(low, song.seconds(0.9)))
        if part == 2:
            for beat in (0, 2):
                song.add("kick", at + beat, kick())
            for beat in (1, 2.5, 3):
                song.add("snare", at + beat, snare(bar * 10 + int(beat * 2)), 0.5 if beat == 2.5 else 1.0)
        if bar == 0 and part == 2:
            song.add("crash", at, crash(part), 1.0, 0.2)
        if bar == 7 and part == 1:
            for i in range(8):
                song.add("snare", at + 2 + i / 4, snare(500 + i), 0.3 + 0.09 * i)
    song.echo("lead", 0.75, 0.3)
    song.echo("flute", 0.75, 0.25)
    return song.master({
        "lead": 0.42, "flute": 0.34, "horn": 0.42, "harp": 0.3, "pad": 0.42, "bass": 0.34, "kick": 0.36, "snare": 0.36, "crash": 0.4,
    }, 0.09)


def lake():
    """Região 1: passeio à beira do lago, com flauta e harpa."""
    song = Song(108, 128)
    sing(song, LAKE, 4, flute)
    sing(song, LAKE, 4, celesta, (1, 3), "bells", 12)
    for part, bar, at, low, tones in bars(song, LAKE, 4):
        for i, k in enumerate((0, 2, 3, 2, 4, 3, 2, 1)):
            song.add("harp", at + i / 2, strum(tones[k % 3] + 12 * (k // 3), song.seconds(0.5)), 1.0, 0.5 if i % 2 else -0.5)
        for i, tone in enumerate(tones):
            song.add("pad", at, strings(tone + 12, song.seconds(3.96)), 1.0, (i - 1) * 0.6)
        for beat, step in ((0, 0), (1.5, 0), (2, 7)):
            song.add("bass", at + beat, bass(low + step, song.seconds(0.8 if beat != 1.5 else 0.4)))
        if part > 0:
            for i in range(8):
                song.add("shaker", at + i / 2, hat(part * 100 + bar * 10 + i, 0.025), 1.0 if i % 4 == 2 else 0.45, 0.3)
            song.add("drum", at, tom(90))
            song.add("drum", at + 2.5, tom(120), 0.6)
    song.echo("lead", 1, 0.25)
    return song.master({"lead": 0.34, "bells": 0.14, "harp": 0.34, "pad": 0.26, "bass": 0.27, "shaker": 0.8, "drum": 0.3}, 0.07)


def school():
    """Região 2: valsa de caixinha de música para uma escola assombrada."""
    song = Song(126, 120)
    sing(song, SCHOOL, 3, celesta)
    sing(song, SCHOOL, 3, flute, (2, 3), "flute", -12)
    for part, bar, at, low, tones in bars(song, SCHOOL, 3):
        song.add("bass", at, bass(low, song.seconds(0.7)))
        for beat in (1, 2):
            for i, tone in enumerate(tones):
                song.add("pizz", at + beat, strum(tone + 12, song.seconds(0.2)), 1.0, (i - 1) * 0.5)
        for i, tone in enumerate(tones):
            song.add("pad", at, strings(tone, song.seconds(2.96)), 1.0 if part > 1 else 0.6, (i - 1) * 0.6)
        if part > 0:
            # O tique-taque do relógio da sala.
            for beat in range(3):
                song.add("clock", at + beat, hat(bar * 10 + beat, 0.012), 1.0 if beat == 0 else 0.6, 0.5 if beat % 2 else -0.5)
    song.echo("lead", 1, 0.32)
    return song.master({"lead": 0.5, "flute": 0.24, "bass": 0.32, "pizz": 0.2, "pad": 0.3, "clock": 0.5}, 0.07)


def desert():
    """Região 3: caravana no óleo negro, com palheta, alaúde e tambor de mão."""
    song = Song(104, 128)
    sing(song, DESERT, 4, reed, (0, 1, 3))
    sing(song, DESERT, 4, strum, (2,), "lute")
    sing(song, DESERT, 4, strum, (3,), "lute", -12)
    for part, bar, at, low, tones in bars(song, DESERT, 4):
        for i, k in enumerate((0, 2, 1, 2, 0, 2, 3, 2)):
            song.add("strings", at + i / 2, strum(tones[k % 3] + 12 * (k // 3), song.seconds(0.4)), 1.0 if i % 4 == 0 else 0.7, -0.35)
        # Bordão grave: a nota do deserto não sai do lugar.
        song.add("drone", at, strings(pitch("E2"), song.seconds(3.98)))
        song.add("drone", at, strings(pitch("B2"), song.seconds(3.98)), 0.6)
        for beat in (0, 1.5, 2.5):
            song.add("bass", at + beat, bass(low, song.seconds(0.6)))
        if part != 2 or bar > 3:
            for beat, freq, volume in ((0, 85, 1.0), (1, 190, 0.5), (1.5, 190, 0.6), (2, 85, 0.9), (3, 190, 0.7), (3.5, 190, 0.4)):
                song.add("drum", at + beat, tom(freq), volume, 0.2 if freq > 100 else 0.0)
        for i in range(16):
            song.add("shaker", at + i / 4, hat(part * 1000 + bar * 20 + i, 0.018), 1.0 if i % 4 == 2 else 0.35, 0.4)
    song.echo("lead", 0.75, 0.28)
    song.echo("lute", 0.75, 0.3)
    return song.master({"lead": 0.3, "lute": 0.5, "strings": 0.28, "drone": 0.22, "bass": 0.27, "drum": 0.4, "shaker": 0.6}, 0.07)


TOWER = [
    (
        "Dm Bb Gm A Dm Bb Gm A",
        "D5 1.5 F5 .5 A5 2 | Bb5 1 A5 1 F5 2 | G5 1.5 Bb5 .5 D6 1 Bb5 1 | A5 3 - 1 | D6 1.5 C6 .5 A5 2 | Bb5 1 F5 1 D5 2 | G5 1 F5 1 E5 1 D5 1 | C#5 3 - 1",
    ),
    (
        "F C Gm Dm Bb F Gm A",
        "A5 2 C6 1 A5 1 | G5 1.5 E5 .5 C5 2 | D5 1 G5 1 Bb5 1 A5 1 | F5 3 - 1 | D5 1 F5 1 Bb5 2 | C6 1.5 A5 .5 F5 2 | Bb5 1 A5 1 G5 1 E5 1 | A5 1 G5 1 E5 1 C#5 1",
    ),
    (
        "Dm Gm Dm A Bb Gm Edim A",
        "- 1 D5 1 F5 1 D5 1 | G5 3 - 1 | - 1 A5 1 D6 1 A5 1 | E5 3 - 1 | - 1 F5 1 Bb5 1 D6 1 | Bb5 2 G5 2 | E5 1 G5 1 Bb5 1 G5 1 | A5 2 C#6 2",
    ),
    (
        "Dm Bb Gm A Dm Bb A Dm",
        "D5 1.5 F5 .5 A5 2 | Bb5 1 A5 1 F5 2 | G5 1.5 Bb5 .5 D6 1 Bb5 1 | A5 3 - 1 | D6 1.5 C6 .5 A5 2 | Bb5 1 F5 1 D5 2 | E5 1 G5 1 A5 1 C#6 1 | D6 3 - 1",
    ),
]


def tower():
    """Região 4: música de sala de espera, do lado de lá. Coro, relógio e o sininho da senha."""
    song = Song(88, 128)
    sing(song, TOWER, 4, celesta, (0, 2, 3))
    sing(song, TOWER, 4, flute, (1, 3), "flute")
    for part, bar, at, low, tones in bars(song, TOWER, 4):
        for i, tone in enumerate(tones):
            song.add("choir", at, strings(tone + 12, song.seconds(3.98)), 1.0, (i - 1) * 0.7)
        # Balanço de elevador: baixo no 1 e no 3 e meio, acorde no contratempo.
        for beat, step in ((0, 0), (2.5, 7), (3, 0)) if part != 2 else ((0, 0),):
            song.add("bass", at + beat, bass(low + step, song.seconds(0.8)))
        for beat in (1, 2, 3.5) if part != 2 else ():
            for i, tone in enumerate(tones):
                song.add("harp", at + beat, strum(tone + 12, song.seconds(0.3)), 1.0, (i - 1) * 0.5)
        for beat in range(4):
            song.add("clock", at + beat, hat(bar * 10 + beat, 0.012), 1.0 if beat % 2 == 0 else 0.6, 0.5 if beat % 2 else -0.5)
        if bar == 7:
            # Chamaram uma senha. Não é a sua.
            song.add("bell", at + 3, celesta(pitch("E6"), song.seconds(0.5)))
            song.add("bell", at + 3.5, celesta(pitch("C#6"), song.seconds(0.5)))
    song.echo("lead", 0.75, 0.35)
    song.echo("flute", 1, 0.25)
    song.echo("bell", 0.5, 0.4)
    return song.master({"lead": 0.46, "flute": 0.24, "choir": 0.34, "bass": 0.27, "harp": 0.17, "clock": 0.45, "bell": 0.3}, 0.07)


CASTLE = [
    (
        "Cm Cm Ab G Cm Fm G G7",
        "C5 1 C5 .5 D5 .5 Eb5 1 G5 1 | F5 .5 Eb5 .5 D5 1 C5 2 | C5 1 C5 .5 Eb5 .5 Ab5 1 G5 1 | F5 .5 Eb5 .5 D5 1 B4 2 | C5 1 C5 .5 D5 .5 Eb5 1 G5 1 | Ab5 1 G5 .5 F5 .5 C6 2 | B5 1 Ab5 .5 G5 .5 F5 1 D5 1 | G5 2 - 2",
    ),
    (
        "Ab Eb Bb Cm Ab Fm Dm G",
        "Eb5 1.5 C5 .5 Ab5 2 | G5 1.5 Eb5 .5 Bb5 2 | D5 1 F5 1 Bb5 1 D6 1 | C6 1.5 G5 .5 Eb5 2 | C6 1 Bb5 .5 Ab5 .5 Eb5 2 | Ab5 1 G5 .5 F5 .5 C5 2 | D5 1 F5 1 A5 1 C6 1 | B5 2 G5 2",
    ),
    (
        "Cm Bdim Cm Fm Cm Ddim G G",
        "G4 1 - 1 Eb5 1 - 1 | D5 1 - 1 F5 1 - 1 | Eb5 1 - 1 G5 1 - 1 | Ab5 2 F5 2 | G5 1 - 1 C6 1 - 1 | Ab5 1 - 1 F5 1 - 1 | G5 .5 G5 .5 G5 .5 G5 .5 F5 1 D5 1 | B4 2 - 2",
    ),
    (
        "Cm Cm Ab G Cm Fm G Cm",
        "C6 1 C6 .5 D6 .5 Eb6 1 C6 1 | Bb5 .5 Ab5 .5 G5 1 Eb5 2 | Ab5 1 Ab5 .5 Bb5 .5 C6 1 Eb6 1 | D6 1.5 C6 .5 B5 2 | C6 1 C6 .5 D6 .5 Eb6 1 G5 1 | F5 1 Ab5 1 C6 2 | B5 1 D6 1 F6 .5 Eb6 .5 D6 1 | C6 2 - 2",
    ),
]


def castle():
    """Região 5: a marcha de quem bate ponto. Metais, máquina de escrever e o sino do fim da linha."""
    song = Song(112, 128)
    sing(song, CASTLE, 4, brass, (0, 1, 3))
    sing(song, CASTLE, 4, celesta, (2,), "bell")
    sing(song, CASTLE, 4, reed, (3,), "low", -12)
    for part, bar, at, low, tones in bars(song, CASTLE, 4):
        is_calm = part == 2
        for i, tone in enumerate(tones):
            song.add("choir", at, strings(tone + (12 if part == 3 else 0), song.seconds(3.98)), 1.0, (i - 1) * 0.6)
        # Passo de marcha: baixo e contratempo, sem pressa e sem parar.
        for beat, step in ((0, 0), (1, 7), (2, 0), (3, 7)) if not is_calm else ((0, 0), (2, 0)):
            song.add("bass", at + beat, bass(low + step - (12 if low + step > 50 else 0), song.seconds(0.5)))
        if not is_calm:
            for beat in range(4):
                for i, tone in enumerate(tones):
                    song.add("pizz", at + beat + 0.5, strum(tone + 12, song.seconds(0.2)), 1.0, (i - 1) * 0.5)
            for beat in (0, 2):
                song.add("drum", at + beat, tom(78))
            for beat in (1, 3, 3.5) if bar % 2 else (1, 3):
                song.add("snare", at + beat, snare(bar * 10 + int(beat * 2)), 1.0 if beat != 3.5 else 0.5)
        # Alguém nunca larga a máquina de escrever.
        keys = np.random.default_rng(part * 8 + bar)
        for i in range(16):
            if bar % 4 != 3 or i < 12:
                if keys.random() < 0.62:
                    song.add("keys", at + i / 4, hat(part * 1000 + bar * 20 + i, 0.008), 0.5 + 0.5 * keys.random(), 0.5)
        if bar % 4 == 3:
            song.add("ding", at + 3, celesta(pitch("G6"), song.seconds(0.4)), 1.0, 0.5)
            song.add("keys", at + 3.5, snare(900 + bar), 0.5, 0.3)
    song.echo("lead", 0.5, 0.2)
    song.echo("bell", 1, 0.35)
    return song.master({"lead": 0.46, "low": 0.16, "bell": 0.44, "choir": 0.3, "bass": 0.3, "pizz": 0.16, "drum": 0.36, "snare": 0.2, "keys": 0.55, "ding": 0.2}, 0.07)


def ending():
    """O tema do título, devagar: caixinha de música, depois flauta, depois cordas e coro."""
    song = Song(76, 96)
    sing(song, TITLE, 4, celesta, (0,))
    sing(song, TITLE, 4, flute, (1, 2), "flute")
    sing(song, TITLE, 4, strings, (2,), "strings")
    for part, bar, at, low, tones in bars(song, TITLE, 4):
        for i, k in enumerate((0, 1, 2, 3, 4, 3, 2, 1)):
            tone = tones[k % 3] + 12 * (k // 3) + (12 if part else 0)
            song.add("harp", at + i / 2, strum(tone, song.seconds(1.2)), 1 if i == 0 else 0.75, 0.5 if i % 2 else -0.5)
        song.add("bass", at, strum(low, song.seconds(3.6)))
        if part > 0 or bar >= 4:
            for i, tone in enumerate(tones):
                song.add("pad", at, strings(tone + 12 * (part == 2 and i > 0), song.seconds(3.99)), 1, (i - 1) * 0.6)
        if part == 2:
            for i, tone in enumerate(tones):
                song.add("choir", at, voice(tone + 12, song.seconds(3.95)), 1, (i - 1) * 0.7)
            if bar % 4 == 0:
                song.add("bell", at, celesta(tones[0] + 36, song.seconds(1)), 1, 0.3)
    for track in ("lead", "flute", "harp"):
        song.echo(track, 1, 0.3)
    return song.master({"lead": 0.5, "flute": 0.4, "strings": 0.5, "harp": 0.3, "bass": 0.5, "pad": 0.26, "choir": 0.2, "bell": 0.25}, 0.075)


SHOP = [
    (
        "Dm A7 Dm Gm Dm Gm A7 Dm",
        "A4 .5 D5 .5 F5 .5 E5 .5 D5 1 - 1 | C#5 .5 E5 .5 G5 .5 F5 .5 E5 1 - 1 | D5 .5 F5 .5 A5 .75 G#5 .25 A5 1 F5 1 | G5 .5 Bb5 .5 A5 .5 G5 .5 D5 2 | A5 .5 G#5 .5 A5 .5 F5 .5 D5 1 - 1 | Bb5 .5 A5 .5 G5 .5 D5 .5 G5 1 - 1 | E5 .5 G5 .5 C#6 .5 Bb5 .5 A5 .5 G5 .5 E5 1 | D5 1 - .5 A4 .5 D5 2",
    ),
    (
        "F C7 F A7 Dm Gm A7 Dm",
        "C5 .5 F5 .5 A5 1 G5 .5 F5 .5 A5 1 | Bb5 .5 A5 .5 G5 1 E5 1 C5 1 | A5 1 C6 .5 A5 .5 F5 2 | E5 .5 F5 .5 G5 .5 A5 .5 C#6 1 A5 1 | D6 1 A5 .5 F5 .5 D5 2 | Bb5 .5 D6 .5 Bb5 .5 G5 .5 D5 2 | C#5 .5 E5 .5 G5 .5 Bb5 .5 A5 1 - 1 | D5 1 - .5 D5 .5 D5 1 - 1",
    ),
] * 2


def shop():
    """Loja do Cogu: palheta, viola e um baixo na ponta do pé."""
    song = Song(116, 128)
    sing(song, SHOP, 4, reed, (0, 3))
    sing(song, SHOP, 4, strum, (1, 2), "string")
    sing(song, SHOP, 4, celesta, (2,), "bell", 12)
    sing(song, SHOP, 4, strum, (3,), "string", -12)
    for part, bar, at, low, tones in bars(song, SHOP, 4):
        third = tones[1] - tones[0]
        for beat, step in ((0, 0), (1.5, 7), (2, 0), (3, 7), (3.5, 12 if bar % 2 else third)):
            song.add("bass", at + beat, strum(low + step, song.seconds(0.35)), 1 if beat in (0, 2) else 0.7)
        for beat in (0.5, 1.25, 1.75, 2.5, 3.25):
            for i, tone in enumerate(tones):
                song.add("viola", at + beat, strum(tone + 12, song.seconds(0.12)), 0.8, (i - 1) * 0.5)
        for i in range(16):
            song.add("shaker", at + i / 4, hat(part * 300 + bar * 20 + i, 0.012), (1, 0.35, 0.6, 0.35)[i % 4], 0.45)
        for beat in (0, 1.5, 2.5) if part else (0, 2.5):
            song.add("drum", at + beat, tom(72), 1 if beat else 0.7)
        if part % 2 and bar % 4 == 3:
            # As moedas caindo no balcão.
            for i, midi in enumerate((88, 93)):
                song.add("coin", at + 3 + i * 0.2, celesta(midi, song.seconds(0.3)), 1, -0.4)
    song.echo("bell", 0.75, 0.3)
    song.echo("lead", 0.5, 0.15, 2)
    return song.master({"lead": 0.3, "string": 0.42, "bell": 0.2, "bass": 0.62, "viola": 0.17, "shaker": 0.45, "drum": 0.5, "coin": 0.25}, 0.075)


# A luta comum é o tema que batalhas.py varia, uma vez por região; "batalha" só sai se for pedida.
SONGS = {
    "chefe": boss, "rival": rival, "titulo": title, "final": ending, "loja": shop,
    "regiao_1": lake, "regiao_2": school, "regiao_3": desert, "regiao_4": tower, "regiao_5": castle,
    "rei_1": lambda: king(1), "rei_2": lambda: king(2), "rei_3": lambda: king(3),
}

if __name__ == "__main__":
    import soundfile

    folder = sys.argv[1] if len(sys.argv) > 1 else "assets/musica"
    os.makedirs(folder, exist_ok=True)
    # Só as músicas pedidas depois da pasta; sem pedido, todas.
    for name in sys.argv[2:] or SONGS:
        compose = battle if name == "batalha" else SONGS[name]
        music = compose()
        with soundfile.SoundFile(f"{folder}/{name}.ogg", "w", RATE, 2, format="OGG", subtype="VORBIS") as out:
            # Em blocos: de uma vez só, o codificador estoura a pilha em música longa.
            for i in range(0, len(music), RATE):
                out.write(music[i:i + RATE])
