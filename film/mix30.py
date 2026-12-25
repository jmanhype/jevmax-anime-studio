# 30-second social cut, mixed fresh for its own timeline:
# music re-arranged from the same 180 BPM master track, narration re-timed
# (6 of the 9 Caramel-2 lines; the department lines go with their section),
# foley = the 60 s film's cue table mapped through the segment map.
# Run from film/: .venv/bin/python mix30.py work/master30.mp4 work/film30.mp4
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(Path.home() / ".claude/skills/cinetic-studio/scripts"))
import stage as st

import wave


def read_wav(path):
    w = wave.open(str(path))
    assert w.getframerate() == RATE and w.getsampwidth() == 2, path
    a = np.frombuffer(w.readframes(w.getnframes()), dtype=np.int16).astype(np.float32)
    a = a.reshape(-1, w.getnchannels()) / 32768.0
    if a.shape[1] == 1:
        a = np.repeat(a, 2, axis=1)
    return a


def db(v):
    return 10 ** (v / 20.0)

A = HERE / "audio"
RATE = 48000
N = 30 * RATE

SEGMENTS = [(0, 300), (418, 610), (660, 1060), (1240, 1513), (2730, 3185), (3240, 3420)]


def to_dest(src_frame):
    dest = 0
    for a, b in SEGMENTS:
        if a <= src_frame < b:
            return dest + (src_frame - a)
        dest += b - a
    return None


# ---- bed
music = st.music_cut(str(A / "monolithic-180.wav"),
                     [(0, 0.0), (492, 24.0), (1165, 255.0), (1620, 398.0)],
                     seconds=30, fps=60)
music = np.array(music, dtype=np.float32)
mrms = float(np.mean(music ** 2)) ** 0.5
music *= db(-22) / mrms

voice = np.zeros((N, 2), dtype=np.float32)
LINES = [(60, "kok60-02.wav"), (400, "kok60-03.wav"), (700, "kok60-04.wav"),
         (950, "kok60-05.wav"), (1330, "kok60-09.wav"), (1575, "kok60-10.wav")]
for frame, name in LINES:
    line = read_wav(HERE / "work" / name.replace(".wav", "-16.wav"))
    peak = float(np.abs(line).max())
    line *= db(-3.0) / (peak + 1e-9)
    at = round(frame / 60 * RATE)
    end = min(N, at + len(line))
    voice[at:end] += line[:end - at]

win = RATE // 20
env = np.sqrt(np.convolve((voice ** 2).mean(axis=1), np.ones(win) / win, mode="same"))
env = np.convolve(env, np.ones(win) / win, mode="same")
duck = 1.0 - 0.44 * np.clip(env / 0.05, 0, 1)
bed = music * duck[:, None] + voice

# ---- cues: the 60 s table, in source frames
SLICE = str(A / "slice.wav")
PING = str(A / "ping.wav")
RELAY = str(A / "bsb-3061.mp3")
MUTE = str(A / "wet" / "mute-wet.mp3")
THUD = str(A / "thud.wav")
ELEC = str(A / "bsb-0026.mp3")
AIR = str(A / "bsb-1801.mp3")
AIRS = str(A / "bsb-1800.mp3")
PAGE = str(A / "bsb-0164.mp3")
SPACE = str(A / "bsb-2843.mp3")
TRIG = str(A / "bsb-2394.mp3")
PENCIL = str(A / "bsb-3233.mp3")
SLIDEP = str(A / "bsb-2964.mp3")
PROJ = str(A / "bsb-2824.mp3")

raw = [
    (SLICE, 18, 0, 0, 0.05, -16, "the strip starts"),
    (AIRS, 51, 318, 0, 0.7, -18, "the star begins to fall"),
    (SLICE, 86, 0, 0, 0.05, -10, "the star lands"),
    (RELAY, 86, 69, 0, 0.3, -16, "the landing ticks"),
    (THUD, 86, 0, 0, 0.3, -13, "the landing thumps"),
    (AIRS, 152, 318, 0, 0.7, -19, "the flip whooshes"),
    (AIR, 110, 294, 0, 0.8, -20, "the push-in"),
    (ELEC, 150, 269, 0, 0.5, -14, "the flip starts"),
    (MUTE, 159, 291, 0, 0.4, -12, "the card snaps over"),
    (PING, 168, 0, 0, 0.9, -20, "OPEN blooms"),
    (PING, 210, 0, 0, 0.9, -22, "the ring forms from the O"),
    (AIRS, 418, 318, 0, 0.7, -20, "the name arrives"),
    (SLICE, 454, 0, 0, 0.05, -16, "the star accent lands"),
    (SLICE, 488, 0, 0, 0.05, -18, "one skill arrives"),
    (SLICE, 551, 0, 0, 0.05, -18, "the line grows"),
    (PAGE, 762, 133, 0, 0.6, -14, "the bible page turns"),
    (PENCIL, 800, 2143, 0.8, 2.6, -24, "the pencil draws the sheet"),
    (SLICE, 935, 0, 0, 0.05, -16, "the caption writes in"),
    (MUTE, 1240, 291, 0, 0.4, -15, "the panel flip starts"),
    (SLICE, 1258, 0, 0, 0.05, -12, "the panel card snaps OPEN"),
    (AIR, 1405, 294, 0, 0.8, -16, "the panel expands"),
    (SLICE, 1513, 0, 0, 0.05, -14, "the dawn crossfade"),
    (PING, 2980, 0, 0, 0.9, -21, "the promise lands"),
    (PROJ, 3240, 1746, 1.0, 3.0, -23, "the projector runs under the banner"),
    (SLICE, 3330, 0, 0, 0.05, -16, "the tagline arrives"),
]
raw += [(SLICE, 266 + i * 6, 0, 0, 0.04, -18, "a grid cell draws in") for i in range(6)]
raw += [(TRIG, 329 + i * 6, 81, 0, 0.3, -16, "a strip frame fills") for i in range(3)]
raw += [(SPACE, f, 134, 0, 0.3, -13, "a typewriter clack")
        for f in (666, 684, 702, 717, 729, 741)]
raw += [(SLIDEP, 1100 + i * 15, 5720, 5.65, 0.5, -15, "a panel advances in") for i in range(3)]

cues = []
for file, f, hit, start, length, gain, action in raw:
    d = to_dest(f)
    if d is None:
        continue
    cues.append(st.Cue(file, d, hit, start, length, gain, action))
cues.sort(key=lambda c: c.frame)
for c in cues:
    c.contact()
print("cues:", len(cues), "all contacts verified")

st.finish(sys.argv[1], sys.argv[2], 30, 60, bed=bed, cues=cues,
          fade=0.7, log=str(HERE / "work" / "cues30.json"))
print("mixed:", sys.argv[2])
