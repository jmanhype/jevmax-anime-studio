#!/usr/bin/env python3
"""Mix the 24 second launch film (v2, since replaced: mix60.py mixes the film
that ships): Monolithic arrangement + placed effects, Cinetic stage.

Music arrangement (stage.music_cut, absolute landmarks):
  film f0    <- Monolithic 7.87 s  (a downbeat; pulse established)
  film f840  <- Monolithic 410.15 s (a downbeat) -> the film's last sample
  is 420.15 s of a 434.02 s track (audio/library.json), under finish()'s
  default 0.7 s fade. The film does not end where the record ends.
Effects (stage.Cue: file, destination frame, source hit ms, trim, length,
peak dBFS, action):
  flip latch on the sign landing, shutter ticks under the rush, a brake at
  the dead stop, one slice per department band, one clear tone at the resolve.
A 5 dB duck under the dead stop makes the gap read.
"""
import sys
from pathlib import Path
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(Path.home() / ".claude/skills/cinetic-studio/scripts"))
import stage as st

A = HERE / "audio"
if __name__ == "__main__":
    bed = st.music_cut(str(A / "monolithic.mp3"),
                       [(0, 7.87), (840, 410.15)], seconds=24, fps=60)
    cues = [
        st.Cue(str(A / "holga.ogg"), 146, 381, 0, 0.50, -10, "Sign lands CLOSED"),
        st.Cue(str(A / "holga.ogg"), 250, 381, 0.30, 0.30, -21, "Rush tick 1"),
        st.Cue(str(A / "holga.ogg"), 310, 381, 0.30, 0.30, -21, "Rush tick 2"),
        st.Cue(str(A / "holga.ogg"), 370, 381, 0.30, 0.30, -21, "Rush tick 3"),
        st.Cue(str(A / "holga.ogg"), 418, 829, 0.70, 0.50, -12, "Dead stop brake"),
        st.Cue(str(A / "slice.wav"), 516, 12, 0, 0.14, -16, "Band 1 lands"),
        st.Cue(str(A / "slice.wav"), 540, 12, 0, 0.14, -16, "Band 2 lands"),
        st.Cue(str(A / "slice.wav"), 564, 12, 0, 0.14, -16, "Band 3 lands"),
        st.Cue(str(A / "slice.wav"), 582, 12, 0, 0.14, -16, "Band 4 lands"),
        st.Cue(str(A / "slice.wav"), 612, 12, 0, 0.14, -16, "Band 5 lands"),
        st.Cue(str(A / "slice.wav"), 636, 12, 0, 0.14, -16, "Band 6 lands"),
        st.Cue(str(A / "ping.wav"), 990, 5, 0, 0.70, -14, "Resolve tone"),
    ]
    for c in cues:
        print(c.action, c.contact())
    take = sys.argv[1] if len(sys.argv) > 1 else "3"
    st.finish(str(HERE / "work" / "picture.mp4"),
              str(HERE / "work" / f"master-take{take}.mp4"),
              24, 60, bed=bed, cues=cues,
              ducks=[(418, 0.16, 1.10, 5)],
              log=str(HERE / "work" / f"cues-take{take}.json"))
    print(f"master take {take} mixed")
