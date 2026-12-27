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
LOUDNESS = 0.11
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

    def master(self, levels):
        out = sum(x * levels.get(name, 1.0) for name, x in self.tracks.items())
        out -= out.mean(axis=0)
        out *= LOUDNESS / np.sqrt(np.mean(out ** 2))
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


# ---- tema de batalha ----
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


def battle():
    song = Song(152, 4 * sum(len(chords.split()) for chords, _ in BATTLE))
    start = 0
    for part, (chords, notes) in enumerate(BATTLE):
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


SONGS = {"batalha": battle}

if __name__ == "__main__":
    import soundfile

    folder = sys.argv[1] if len(sys.argv) > 1 else "assets/musica"
    os.makedirs(folder, exist_ok=True)
    for title, compose in SONGS.items():
        soundfile.write(f"{folder}/{title}.ogg", compose(), RATE, format="OGG", subtype="VORBIS")
