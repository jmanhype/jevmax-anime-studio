# The launch films: what is here and how they are built

This folder holds the code, the script, the fonts and part of the sound for two films:

- `assets/film.mp4` — the 60 second launch film, v4.
- `assets/film-social-30s.mp4` — the 30 second cut of it.

The plan is `TREATMENT.md`. The spoken words are in `SCRIPT-60.md`. The edit map, `edit60.json`, has the
on-screen lines. The credits are in `CREDITS.md` at the repo root.

This page was written in a review on 2026-12-26 by reading the code and measuring the shipped files. Neither
film was built again for it, and the review changed nothing in either film, its picture code or its sound. It did
change two scripts of the earlier films: `assets/build_film.py` now writes `film-v1.mp4` and `film-v1.webp`, so
that it cannot overwrite the launch film, and the header of `mix.py` was corrected.

## What a rebuild needs

A fresh clone cannot rebuild either film. These inputs are not in the repo. All paths here are inside `film/`.

| Missing | Used by | What is known about it |
|---|---|---|
| `work/plates/f1.png` to `f6.png` | `scene60.py` | the six pictures of `assets/film-strip.webp`, one file each. The command is not recorded, but the crops are `BOXES` in `scene.py` (lines 33 and 34): all six match the film to within a pixel (measured 2026-12-26) |
| `work/plates/f6-nostar.png` | `scene60.py` | the wrong frame that QC rejects: picture 6 without the star. How it was made is not recorded |
| `work/grain-0.png` to `grain-3.png` | `scene60.py` | the film grain. How it was made is not recorded |
| `audio/monolithic-180.wav` | `mix60.py`, `mix30.py` | "Monolithic" retimed from 176 to 180 BPM. The command is not recorded. `audio/library.json` has the source page and the SHA-256 of the original MP3 |
| `audio/voice/kok60-02.wav` to `kok60-10.wav` | `mix60.py` | the nine narration lines, spoken by Kokoro-82M (voice af_heart). By number they are lines 2 to 10 of `SCRIPT-60.md` |
| `audio/bsb-*.mp3`, eleven files | `mix60.py`, `mix30.py` | BigSoundBank recordings, CC0 1.0. `audio/library.json` has each source page and SHA-256 |

It also needs:

- **Python 3 with numpy, skia-python and uharfbuzz.** `scene60.py` and Cinetic's `lettering.py` import them.
- **ffmpeg** on the path. Cinetic's `stage.py` calls it.
- **Cinetic.** `mix60.py` and `mix30.py` look for it in `~/.claude/skills/cinetic-studio/scripts`.
  `scene60.py`, `render_full60.py` and `render_proof60.py` have a fixed path written in, near the top of each
  file: change it to yours. The owner's copy is [Leonxlnx/cinetic](https://github.com/Leonxlnx/cinetic) at
  commit `3f7836b` (`FORK-MAP.md`).

## The steps, 60 seconds

Run them from inside `film/`. The scripts use paths relative to it.

1. `python3 render_full60.py` draws the picture, 3,600 frames, into `work/master60.mp4`. It stops with an error
   if that file exists, so move the old one away first. It keeps rendered parts in `work/final-parts`. That cache
   watches only `scene60.py` and Cinetic's `stage.py`: after a picture, a font or another Cinetic script changes,
   delete it too, or old parts are reused.
2. `python3 mix60.py work/master60.mp4 work/film60.mp4` mixes the score, the narration and the 96 effects, and
   writes `work/cues60.json`. Cinetic's `finish` stops with an error if the output or the cue log exists.
   `mix60.py` makes a 48 kHz copy of each voice file once, `work/kok60-NN-16.wav`, and both mixers use that copy
   from then on. After a voice file changes, delete its copy, or the old line is mixed in without a warning.
3. The shipped `assets/film.mp4` is a smaller encode of that file (crf 19, sound copied: `CREDITS.md`). The
   command is not recorded.
4. `assets/film.webp` is 720 frames, 1024×576, 60 seconds, silent, looping (measured 2026-12-26). The command is
   not recorded.

`python3 render_proof60.py A B NAME` draws frames A to B-1 only, into `work/NAME.mp4`.

## The steps, 30 seconds

1. Cut the picture from the 60 second master into `work/master30.mp4`. The six segments are listed in `mix30.py`
   (`SEGMENTS`); they add up to 1,800 frames. The command is not recorded.
2. `python3 mix30.py work/master30.mp4 work/film30.mp4` mixes it, with 36 effects and six of the nine lines. It
   reads the `work/kok60-*-16.wav` files that `mix60.py` writes, so run that one first.

`mix60.py` and `mix30.py` (line 3 in both) and `SCRIPT-60.md` (lines 4 and 5) still name Caramel-2 as the voice.
The voice files the two mixers load are the Kokoro ones. The on-screen lines in `SCRIPT-60.md` are an early draft,
and `film/demo-study/`, which it names, is not in the repo.

`work/` is ignored by git.

## The earlier films

- **v2, 24 seconds**, was `assets/film.mp4` at commit c6b85f7. Its code is `scene.py`, `mix.py`, `render_full.py`
  and `render_proof.py`; its plan is the lower part of `TREATMENT.md`. A rebuild needs numpy, Pillow and OpenCV,
  Cinetic, `DejaVuSans.ttf` and `DejaVuSans-Bold.ttf` in a font folder of the system, and `audio/monolithic.mp3`,
  which is not in the repo. `scene.py` names a Linux font folder, but Pillow also finds the two files by name in
  a Mac's font folders (tested with Pillow 11.3.0, 2026-12-26). `audio/holga.ogg` is its shutter sound. The two
  current films do not use it.
- **v1, 8 seconds, silent**, was rejected. `assets/build_film.py` is kept for the record.
