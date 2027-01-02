"""Variações da música de luta, uma por região: python tools/batalhas.py [pasta, padrão assets/musica] [nomes].

O tema é o de musica.py. Cada região muda os instrumentos, o ritmo e a cor da escala.
"""
import os
import sys

from musica import *

CALM = 2


def transpose(notes, old, new):
    """Troca uma nota por outra em um trecho, em qualquer oitava: 'E5 1' vira 'Eb5 1'."""
    return " ".join(new + word[1:] if word[0] == old and word[1:].isdigit() else word for word in notes.split())


def swing(beat):
    """Leva a batida reta para o balanço de três: a segunda metade chega atrasada."""
    whole, part = int(beat // 1), beat % 1
    return whole + (part * 4 / 3 if part <= 0.5 else 2 / 3 + (part - 0.5) * 2 / 3)


def tune(song, track, parts, play, only=range(4), shift=0, feel=lambda beat: beat, hold=0.94, pan=0.0):
    """A melodia das partes pedidas. feel muda o lugar de cada batida."""
    for part in only:
        at = part * 32.0
        words = [word for word in parts[part][1].split() if word != "|"]
        for name, length in zip(words[::2], words[1::2]):
            start, end = feel(at), feel(at + float(length))
            if name != "-":
                song.add(track, start, play(pitch(name) + shift, song.seconds((end - start) * hold)), 1.0, pan)
            at += float(length)


def sharp(midi, size):
    """O som da luta de sempre, para a melodia não perder o corte."""
    return lead(midi, size, 0.25)


def fill(song, at, freqs=(190, 190, 140, 105)):
    for i, freq in enumerate(freqs):
        song.add("tom", at + 3 + i / 4, tom(freq), 1.0, 0.4 - i * 0.27)


def battle_lake():
    """Região 1: flauta, harpa correndo e tambor de mão. A mais leve."""
    song = Song(150, 128)
    tune(song, "lead", BATTLE, flute)
    tune(song, "edge", BATTLE, sharp, (0, 1, 3))
    tune(song, "bells", BATTLE, celesta, (3,), 12)
    for part, bar, at, low, tones in bars(song, BATTLE, 4):
        seed = part * 1000 + bar * 20
        calm = part == CALM
        for i, k in enumerate((0, 1, 2, 3, 4, 3, 2, 1) * 2):
            song.add("harp", at + i / 4, strum(tones[k % 3] + 12 * (k // 3), song.seconds(0.22)), 1.0 if i % 4 == 0 else 0.7, 0.5 if i % 2 else -0.5)
        for i, tone in enumerate(tones):
            song.add("pad", at, strings(tone + 12, song.seconds(3.96)), 1.0, (i - 1) * 0.6)
        for beat, step in ((0, 0), (1.5, 0), (2, 7), (3, 0), (3.5, 7)) if not calm else ((0, 0), (2, 7)):
            song.add("bass", at + beat, bass(low + step, song.seconds(0.45)))
        for beat, freq, volume in ((0, 80, 1.0), (1, 170, 0.7), (1.5, 120, 0.6), (2, 80, 1.0), (2.75, 170, 0.5), (3, 170, 0.8), (3.5, 120, 0.6)):
            if not calm or beat in (0, 2):
                song.add("drum", at + beat, tom(freq), volume, 0.25 if freq > 100 else 0.0)
        for i in range(8):
            song.add("shaker", at + i / 2, hat(seed + i, 0.025), 1.0 if i % 2 else 0.5, 0.35)
        if not calm:
            for beat in (1, 3):
                song.add("snare", at + beat, snare(seed + beat), 0.7)
        if bar == 0:
            song.add("crash", at, crash(seed), 1.0, 0.2)
        if bar == 7:
            fill(song, at)
    song.echo("lead", 0.75, 0.24)
    return song.master({
        "lead": 0.42, "edge": 0.3, "bells": 0.12, "harp": 0.24, "pad": 0.28, "bass": 0.48, "drum": 0.66, "shaker": 0.8, "snare": 0.85, "crash": 0.4, "tom": 0.45,
    })


def battle_school():
    """Região 2: caixinha de música e órgão em balanço de três, como um carrossel que não para."""
    song = Song(138, 128)
    tune(song, "lead", BATTLE, celesta, range(4), 0, swing)
    tune(song, "edge", BATTLE, lambda m, n: lead(m, n, 0.125), range(4), 0, swing)
    tune(song, "low", BATTLE, flute, (CALM, 3), -12, swing)
    for part, bar, at, low, tones in bars(song, BATTLE, 4):
        seed = part * 1000 + bar * 20
        calm = part == CALM
        for beat in range(4):
            song.add("bass", at + beat, bass(low + (7 if beat % 2 else 0), song.seconds(0.55)))
            # O pum-tchá-tchá da valsa cabe em cada batida.
            for third in (1, 2):
                for i, tone in enumerate(tones):
                    song.add("pizz", at + beat + third / 3, strum(tone + 12, song.seconds(0.15)), 1.0 if third == 1 else 0.7, (i - 1) * 0.5)
            song.add("clock", at + beat, hat(seed + beat, 0.014), 1.0, 0.5 if beat % 2 else -0.5)
            song.add("clock", at + beat + 2 / 3, hat(seed + 8 + beat, 0.014), 0.6, -0.5 if beat % 2 else 0.5)
        for i, tone in enumerate(tones):
            song.add("organ", at, organ(tone, song.seconds(3.9)), 1.0, (i - 1) * 0.5)
        for beat in (0, 2) if calm else (0, 5 / 3, 2):
            song.add("kick", at + beat, kick())
        for beat in () if calm else (1, 3):
            song.add("snare", at + beat, snare(seed + beat), 0.8)
        if bar == 0:
            song.add("crash", at, crash(seed), 1.0, -0.2)
        if bar == 7:
            for i, freq in enumerate((190, 140, 105)):
                song.add("tom", at + 3 + i / 3, tom(freq), 1.0, 0.4 - i * 0.4)
    song.echo("lead", 2 / 3, 0.28)
    return song.master({
        "lead": 0.52, "edge": 0.22, "low": 0.24, "bass": 0.42, "pizz": 0.2, "clock": 0.8, "organ": 0.18, "kick": 0.62, "snare": 0.95, "crash": 0.4, "tom": 0.5,
    })


def desert_parts():
    """O ré menor com o mi abaixado, a escala do deserto. Nos acordes de lá o mi volta, para a frase fechar."""
    parts = []
    for chords, notes in BATTLE:
        names, lines = chords.split(), notes.split("|")
        for i, name in enumerate(names):
            if name in ("Dm", "Bb", "F", "Gm", "C"):
                lines[i] = transpose(lines[i], "E", "Eb")
                names[i] = "Cm" if name == "C" else name
        parts.append((" ".join(names), " | ".join(lines)))
    return parts


def battle_desert():
    """Região 3: palheta, alaúde e tambor de mão sobre um bordão que não sai do lugar."""
    song = Song(144, 128)
    parts = desert_parts()
    tune(song, "lead", parts, reed, (0, 1, 3))
    tune(song, "lute", parts, strum, (CALM,))
    tune(song, "lute", parts, strum, (3,), -12)
    for part, bar, at, low, tones in bars(song, parts, 4):
        seed = part * 1000 + bar * 20
        calm = part == CALM
        for i in range(16):
            tone = (tones[0], tones[2], tones[0] + 12, tones[2], tones[1] + 12, tones[2], tones[0] + 12, tones[2])[i % 8]
            song.add("strings", at + i / 4, strum(tone, song.seconds(0.2)), 1.0 if i % 4 == 0 else 0.6, -0.4)
            song.add("shaker", at + i / 4, hat(seed + i, 0.018), 1.0 if i % 4 == 2 else 0.4, 0.4)
        song.add("drone", at, strings(pitch("D2"), song.seconds(3.98)))
        song.add("drone", at, strings(pitch("A2"), song.seconds(3.98)), 0.6)
        for beat in (0, 0.75, 1.5, 2.5, 3) if not calm else (0, 1.5):
            song.add("bass", at + beat, bass(low, song.seconds(0.5)))
        for beat, freq, volume in ((0, 75, 1.0), (0.75, 190, 0.6), (1, 190, 0.9), (1.5, 75, 0.9), (2, 75, 1.0), (2.5, 190, 0.5), (3, 190, 1.0), (3.25, 190, 0.5), (3.5, 190, 0.7)):
            if not calm or beat in (0, 1, 2, 3):
                song.add("drum", at + beat, tom(freq), volume, 0.25 if freq > 100 else 0.0)
        for beat in () if calm else (1, 3):
            song.add("snare", at + beat, snare(seed + beat), 0.6)
        if not calm:
            for beat in (0, 1.5, 3):
                for tone in (tones[0], tones[2]):
                    song.add("brass", at + beat, brass(tone + 12, song.seconds(0.35)), 1.0, -0.25)
        if bar == 0:
            song.add("crash", at, crash(seed), 1.0, 0.2)
        if bar == 7:
            fill(song, at, (190, 190, 190, 75))
    song.echo("lead", 0.75, 0.24)
    song.echo("lute", 0.75, 0.25)
    return song.master({
        "lead": 0.38, "lute": 0.5, "strings": 0.22, "drone": 0.22, "bass": 0.42, "drum": 0.64, "shaker": 0.7, "snare": 0.75, "brass": 0.3, "crash": 0.4, "tom": 0.45,
    })


def battle_tower():
    """Região 4: coro e órgão sobre uma bateria na metade da pressa. A mais pesada."""
    song = Song(132, 128)
    tune(song, "lead", BATTLE, organ, (0, 1, 3))
    tune(song, "edge", BATTLE, sharp, (0, 1, 3))
    tune(song, "flute", BATTLE, flute, (CALM,))
    tune(song, "voice", BATTLE, voice, (1, 3), -12)
    for part, bar, at, low, tones in bars(song, BATTLE, 4):
        seed = part * 1000 + bar * 20
        calm = part == CALM
        for i, tone in enumerate(tones):
            song.add("choir", at, voice(tone + 12, song.seconds(3.98)), 1.0, (i - 1) * 0.7)
            song.add("pad", at, strings(tone, song.seconds(3.98)), 1.0, (1 - i) * 0.7)
        for beat, step in ((0, 0), (0.5, 0), (1.5, 0), (2, 0), (2.5, 7), (3.5, 12)) if not calm else ((0, 0), (2.5, 7)):
            song.add("bass", at + beat, bass(low + step - (12 if low > 45 else 0), song.seconds(0.45)))
        for i in range(8):
            song.add("clock", at + i / 2, hat(seed + i, 0.014), 1.0 if i % 2 == 0 else 0.6, 0.5 if i % 2 else -0.5)
        song.add("timpani", at, timpani(low), 1.0)
        if not calm:
            for beat in (0, 0.75, 2.5):
                song.add("kick", at + beat, kick())
            # A caixa só na terceira batida: a luta inteira parece maior e mais lenta.
            song.add("snare", at + 2, snare(seed), 1.0)
        if bar == 0:
            song.add("crash", at, crash(seed), 1.0, 0.2)
        if bar == 7:
            fill(song, at)
            # O painel chama uma senha. Continua não sendo a sua.
            song.add("bell", at + 2, celesta(pitch("E6"), song.seconds(0.5)))
            song.add("bell", at + 2.5, celesta(pitch("C#6"), song.seconds(0.5)))
    song.echo("lead", 0.75, 0.2)
    song.echo("flute", 1, 0.3)
    song.echo("bell", 0.5, 0.4)
    return song.master({
        "lead": 0.42, "edge": 0.3, "flute": 0.5, "voice": 0.5, "choir": 0.33, "pad": 0.24, "bass": 0.4, "clock": 0.45, "timpani": 0.4, "kick": 0.5, "snare": 0.85,
        "crash": 0.5, "tom": 0.5, "bell": 0.25,
    })


def battle_castle():
    """Região 5: marcha de metais com a máquina de escrever, no tom da música do Rei."""
    down = -2
    song = Song(146, 128)
    tune(song, "lead", BATTLE, brass, (0, 1, 3), down)
    tune(song, "edge", BATTLE, sharp, (0, 1, 3), down)
    tune(song, "bell", BATTLE, celesta, (CALM,), down)
    tune(song, "low", BATTLE, reed, (CALM, 3), down - 12)
    for part, bar, at, low, tones in bars(song, BATTLE, 4):
        seed = part * 1000 + bar * 20
        calm = part == CALM
        low, tones = low + down, [tone + down for tone in tones]
        for i, tone in enumerate(tones):
            song.add("pad", at, strings(tone + 12, song.seconds(3.98)), 1.0, (i - 1) * 0.6)
        for i in range(8) if not calm else (0, 4):
            song.add("bass", at + i / 2, bass(low + (7 if i % 4 == 3 else 0) - (12 if low > 45 else 0), song.seconds(0.4)))
        if not calm:
            for beat in (0.5, 1.5, 2.5, 3.5):
                for i, tone in enumerate(tones):
                    song.add("stab", at + beat, brass(tone + 12, song.seconds(0.2)), 1.0, (i - 1) * 0.5)
            for beat in (0, 1, 2, 3):
                song.add("kick", at + beat, kick(), 1.0 if beat % 2 == 0 else 0.7)
            # Caixa de marcha, com o rufo no fim de cada dois compassos.
            for beat, volume in ((1, 1.0), (1.75, 0.4), (2.25, 0.4), (3, 1.0)) + (((3.25, 0.4), (3.5, 0.6), (3.75, 0.7)) if bar % 2 else ()):
                song.add("snare", at + beat, snare(seed + int(beat * 4)), volume)
        song.add("timpani", at, timpani(low), 1.0)
        song.add("timpani", at + 2, timpani(low), 0.7)
        keys = np.random.default_rng(seed)
        for i in range(16):
            if keys.random() < 0.7:
                song.add("keys", at + i / 4, hat(seed + i, 0.008), 0.5 + 0.5 * keys.random(), 0.5)
        if bar % 4 == 3:
            song.add("ding", at + 3, celesta(pitch("G6"), song.seconds(0.4)), 1.0, 0.5)
        if bar == 0:
            song.add("crash", at, crash(seed), 1.0, 0.2)
        if bar == 7:
            fill(song, at)
    song.echo("lead", 0.5, 0.18)
    song.echo("bell", 1, 0.3)
    return song.master({
        "lead": 0.58, "edge": 0.32, "bell": 0.5, "low": 0.2, "pad": 0.23, "bass": 0.34, "stab": 0.2, "kick": 0.42, "snare": 0.6, "timpani": 0.34,
        "keys": 0.6, "ding": 0.2, "crash": 0.5, "tom": 0.5,
    })


VARIATIONS = {
    "batalha_1": battle_lake, "batalha_2": battle_school, "batalha_3": battle_desert, "batalha_4": battle_tower, "batalha_5": battle_castle,
}

if __name__ == "__main__":
    import soundfile

    folder = sys.argv[1] if len(sys.argv) > 1 else "assets/musica"
    os.makedirs(folder, exist_ok=True)
    for name in sys.argv[2:] or VARIATIONS:
        music = VARIATIONS[name]()
        with soundfile.SoundFile(f"{folder}/{name}.ogg", "w", RATE, 2, format="OGG", subtype="VORBIS") as out:
            for i in range(0, len(music), RATE):
                out.write(music[i:i + RATE])
