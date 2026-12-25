# Mix for the 60-second film (Cinetic stage.finish):
# bed = Monolithic retimed to 180 BPM, arranged on picture changes
# (stage.music_cut), ducked under the Caramel-2 narration by a voice
# envelope; ~90 foley contacts as stage.Cue objects.
# Run from film/: .venv/bin/python mix60.py work/master60.mp4 work/film60.mp4
import subprocess
import sys
import wave
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(Path.home() / ".claude/skills/cinetic-studio/scripts"))
import stage as st

A = HERE / "audio"
RATE = 48000
N = 60 * RATE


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


# ---- bed: music arranged on the grid, voice placed and ducking the music
music = st.music_cut(str(A / "monolithic-180.wav"),
                     [(0, 0.0), (1800, 150.0), (2700, 255.0), (3240, 398.0)],
                     seconds=60, fps=60)
music = np.array(music, dtype=np.float32)
mrms = float(np.mean(music ** 2)) ** 0.5
music *= db(-22) / mrms

voice = np.zeros((N, 2), dtype=np.float32)
LINES = [(216, "kok60-02.wav"), (534, "kok60-03.wav"), (845, "kok60-04.wav"),
         (1092, "kok60-05.wav"), (1890, "kok60-06.wav"), (2256, "kok60-07.wav"),
         (2658, "kok60-08.wav"), (2988, "kok60-09.wav"), (3324, "kok60-10.wav")]
for frame, name in LINES:
    src = A / "voice" / name
    tmp = HERE / "work" / (name.replace(".wav", "-16.wav"))
    if not tmp.exists():
        subprocess.run(["ffmpeg", "-nostdin", "-y", "-loglevel", "error",
                        "-i", str(src), "-ar", "48000", "-ac", "2",
                        "-c:a", "pcm_s16le", str(tmp)], check=True)
    line = read_wav(tmp)
    peak = float(np.abs(line).max())
    line *= db(-3.0) / (peak + 1e-9)
    at = round(frame / 60 * RATE)
    end = min(N, at + len(line))
    voice[at:end] += line[:end - at]

# duck: music dips ~5 dB wherever the voice is present (50 ms windows, smoothed)
win = RATE // 20
env = np.sqrt(np.convolve((voice ** 2).mean(axis=1),
                          np.ones(win) / win, mode="same"))
env = np.convolve(env, np.ones(win) / win, mode="same")
duck = 1.0 - 0.44 * np.clip(env / 0.05, 0, 1)
bed = music * duck[:, None] + voice

# ---- cues: (file, frame, hit_ms, trim_start, length, peak_dBFS, action)
SLICE = str(A / "slice.wav")
PING = str(A / "ping.wav")
RELAY = str(A / "bsb-3061.mp3")
MUTE = str(A / "wet" / "mute-wet.mp3")
RELAYW = str(A / "wet" / "relay-wet.mp3")
PAGEW = str(A / "wet" / "page-wet.mp3")
THUD = str(A / "thud.wav")
ELEC = str(A / "bsb-0026.mp3")
AIR = str(A / "bsb-1801.mp3")
AIRS = str(A / "bsb-1800.mp3")
PAGE = str(A / "bsb-0164.mp3")
SPACE = str(A / "bsb-2843.mp3")
TRIG = str(A / "bsb-2394.mp3")
PENCIL = str(A / "bsb-3233.mp3")
SLIDEP = str(A / "bsb-2964.mp3")
WINDER = str(A / "bsb-2668.mp3")
PROJ = str(A / "bsb-2824.mp3")

raw = [
    (SLICE, 18, 0, 0, 0.05, -16, "the strip starts"),
    (AIRS, 51, 318, 0, 0.7, -18, "the star begins to fall"),
    (SLICE, 86, 0, 0, 0.05, -10, "the star lands"),
    (RELAY, 86, 69, 0, 0.3, -16, "the landing ticks"),
    (THUD, 86, 0, 0, 0.3, -13, "the landing thumps"),
    (AIR, 110, 294, 0, 0.8, -20, "the push-in"),
    (ELEC, 150, 269, 0, 0.5, -14, "the flip starts"),
    (MUTE, 159, 291, 0, 0.4, -12, "the card snaps over"),
    (PING, 168, 0, 0, 0.9, -20, "OPEN blooms"),
    (PING, 210, 0, 0, 0.9, -22, "the ring forms from the O"),
    (AIRS, 418, 318, 0, 0.7, -20, "the name arrives"),
    (SLICE, 454, 0, 0, 0.05, -16, "the star accent lands"),
    (SLICE, 488, 0, 0, 0.05, -18, "one skill arrives"),
    (SLICE, 551, 0, 0, 0.05, -18, "the line grows"),
    (PAGE, 610, 133, 0, 0.6, -16, "the brief page rises"),
    (PAGE, 762, 133, 0, 0.6, -14, "the bible page turns"),
    (PENCIL, 800, 2143, 0.8, 2.6, -24, "the pencil draws the sheet"),
    (SLICE, 935, 0, 0, 0.05, -16, "the caption writes in"),
    (MUTE, 1240, 291, 0, 0.4, -15, "the panel flip starts"),
    (SLICE, 1258, 0, 0, 0.05, -12, "the panel card snaps OPEN"),
    (AIR, 1405, 294, 0, 0.8, -16, "the panel expands"),
    (SLICE, 1513, 0, 0, 0.05, -14, "the dawn crossfade"),
    (RELAY, 2460, 69, 0, 0.4, -10, "the wrong frame stops the line"),
    (SLICE, 2490, 0, 0, 0.05, -12, "the ring circles the miss"),
    (RELAYW, 2520, 69, 0, 0.9, -6, "the star stamps the frame"),
    (PAGEW, 2520, 133, 0, 0.6, -12, "the stamp slaps the paper"),
    (AIRS, 2555, 318, 0, 0.7, -16, "the ejected frame falls"),
    (TRIG, 2600, 81, 0, 0.3, -13, "the corrected frame lands"),
    (SLICE, 2620, 0, 0, 0.05, -15, "the drift line arrives"),
    (WINDER, 2700, 280, 0.2, 2.8, -20, "the counter winds up"),
    (AIR, 2880, 294, 0, 0.8, -17, "the frames compress"),
    (SLICE, 2940, 0, 0, 0.05, -15, "the bars multiply"),
    (PING, 2980, 0, 0, 0.9, -21, "the promise lands"),
    (WINDER, 3120, 280, 0.2, 2.8, -19, "the final wind"),
    (PROJ, 3240, 1746, 1.0, 5.9, -23, "the projector runs under the banner"),
    (SLICE, 3330, 0, 0, 0.05, -16, "the tagline arrives"),
    (SLICE, 3420, 0, 0, 0.05, -13, "the counter takes the center"),
    (SLICE, 3480, 0, 0, 0.05, -19, "the repo line arrives"),
    (ELEC, 3588, 269, 0, 0.6, -15, "the projector stops"),
    (AIRS, 152, 318, 0, 0.7, -19, "the flip whooshes"),
]
raw += [(SLICE, 266 + i * 6, 0, 0, 0.04, -18, "a grid cell draws in") for i in range(6)]
raw += [(TRIG, 329 + i * 6, 81, 0, 0.3, -16, "a strip frame fills") for i in range(6)]
raw += [(SPACE, f, 134, 0, 0.3, -13, "a typewriter clack")
        for f in (666, 684, 702, 717, 729, 741)]
raw += [(SLIDEP, 1100 + i * 15, 5720, 5.65, 0.5, -15, "a panel advances in") for i in range(6)]
raw += [(SLICE, f, 0, 0, 0.05, -18, "a copy forms below") for f in (1680, 1710, 1740)]
raw += [(RELAY, f, 69, 0, 0.35, -13, "the frame enters a station")
        for f in (1935, 2055, 2175, 2295, 2415)]
raw += [(SLICE, 2760 + i * 4, 0, 0, 0.04, -19, "a frame fans out") for i in range(24)]
raw.sort(key=lambda c: c[1])
cues = [st.Cue(*c) for c in raw]
for c in cues:
    c.contact()
print("cues:", len(cues), "all contacts verified")

st.finish(sys.argv[1], sys.argv[2], 60, 60, bed=bed, cues=cues,
          fade=1.2, log=str(HERE / "work" / "cues60.json"))
print("mixed:", sys.argv[2])
