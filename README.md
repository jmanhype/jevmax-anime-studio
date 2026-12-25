# Jevmax Anime Studio

![Jevmax Anime Studio — Mika at the konbini door at dawn](assets/banner.webp)

One skill that runs a small anime studio out of a single chat — on the stack its owner actually has.

It turns an idea into a finished anime shot or short episode: story, character bibles with locked identity,
shot table, staged previz, a continuity log that gates all generation, key drawings, cel colour, motion timed
in frames, voice, music, edit, and a QC pass that looks at the frames before anything is called done.

This is a fork of [seeconever/anime-studio](https://github.com/seeconever/anime-studio) (MIT). His skill points
at 18 public repos. This one keeps his craft — timing in drawings and frames, line and colour discipline,
clean-up order, honest hand-over — and points instead at the departments its owner built and runs: the SGFLIX
bible factory, a 13-skill short-drama suite, Baku/Sculta staging, and his own generation routes. Attribution
and the full list of changes: `NOTICE.md` and `FORK-MAP.md`.

## How it works

Thirteen steps, in order, with three stops to show the owner (shot table, previz + continuity log, colour):

1. Idea — one sentence with a change in it.
2. Story and script — locked, lines with seconds.
3. Characters — an 8-page bible per hero, identity locked, plates first.
4. Shots — a table: shot, seconds, size, camera, what is new.
5. Staging previz — blocking and camera in Blender, composition only.
6. **Continuity log — the pre-generation gate. Nothing generates until it is filled and previz is approved.**
7. Key drawings — from the bible plates, never from another shot.
8. Colour — colour script strip first, then finished keys (style2paints).
9. Motion — on the timing from the shot table: twos, threes, ones where it counts.
10. Impact and clean-up — hits first, sharpen, smooth only what a machine or camera moves.
11. Sound — voice before mouth, always.
12. Edit — cut on the beat.
13. QC — frame-level, against the bible, judged cross-family. The owner is final.

The full method, the timing tables and the troubleshooting page live in the skill itself:
[`skills/jevmax-anime-studio/SKILL.md`](skills/jevmax-anime-studio/SKILL.md).

## The departments

| Stage | Department |
|---|---|
| Story / script | Short-drama suite + screenwriting library (Jay's skills) |
| Characters | SGFLIX character / world / environment bibles, poster-first validate |
| Staging | Baku + Sculta + Blender |
| Colour | style2paints, See-through, ControlNet in ComfyUI |
| Stills | PixVerse picks (GPT-image 2.5/2.6, Nano Banana 3, Seedream, Kling Image), Nano Banana Pro, FLUX 3, Codex |
| Motion | AniSora and Wan2.2 on the owner's 3090 box, PixVerse / Kling video, Claude Animation Base, three-vrm |
| Effects / clean-up | Sakuga VFX, Video2X, RIFE |
| Voice | Caramel-2 first; GPT-SoVITS where a consented clone is the job |
| Music | YuE2 lane, ACE-Step 1.5 |
| Motion design / assemblies | Cinetic Studio — code-built films, Anthropic models only at max effort (Jay's gate) |
| Edit / QC | HyperFrames + ffmpeg; SGFLIX QC validate + visual-take QC |

Credits for every department, his and the upstream bench: `CREDITS.md`.

## Examples

[`examples/01-first-shot.md`](examples/01-first-shot.md) — one original shot specced end to end the way the
skill runs it. Finished episodes join the folder as they are made; nothing is listed before it exists.

![The studio launch film — 60 seconds, every frame counted](assets/film.webp)

The launch film above is a real Cinetic Studio production: a script and a 50-event edit map
rehearsed before a single frame rendered, narration in the owner's standing voice, a licensed
score retimed to a frame-exact beat grid and arranged on picture changes, 93 placed sound
effects, and a measured review pass on the decoded export. Full picture + sound:
[`assets/film.mp4`](assets/film.mp4) (1920×1080, 60 fps, 60.0 s). The code that builds it lives
in [`film/`](film/) — the film and the code to change it. The still strip it was cut from is
`assets/film-strip.webp`.

## Use it

Copy `skills/jevmax-anime-studio/` into your Claude skills folder and restart. Then ask for a machine check:
the skill reads the machine first and says honestly which lane it is in. On any machine but the owner's, most
departments will be missing — the skill is written for his stack, and says so.

## Status

- 2026-12-25: forked, published, and installed as the owner's live anime-studio skill on his VM and MacBook
  Pro (hash-verified copies; the pristine upstream file is preserved separately).
- Repo art made 2026-12-25 on the owner's order: `assets/banner.webp`, `assets/film.webp`,
  `assets/social-preview.png`, and six department cards in `assets/cards/` — all inspected before commit;
  the one nit (a still-white apron on the colour card, mid-colouring as depicted) is recorded in `CREDITS.md`.
  Setting the social preview on GitHub itself is a repo-settings click only the owner can make.
- Cinetic added as a department the same night, under the owner's gate: Anthropic models only
  (Opus 5.6 / Fable 5.2), max effort. Its first job shipped twice: v1 (a quick silent compositor
  piece, `assets/build_film.py`) was rejected by the owner on sight — "nowhere near" Cinetic's own
  launch film, and silent. v2 (24 s, full Cinetic workflow, with sound) shipped the same night;
  the owner then ordered the real thing at the demo's own length and standard — v3, the film
  above: 60 seconds, scripted and edit-mapped first, built with Cinetic's kinetic-type stack
  after a frame-by-frame dissection of Cinetic's own launch film. v4 followed on the owner's
  polish verdict: a physical hanging sign, ink-stamp QC, grain over the whole picture, Kokoro
  narration, layered sound. Details in `CREDITS.md` and `film/`.
- The two Grok bots briefed on the upstream skill (2026-12-25) have not yet been re-briefed on the fork.

## Licence

MIT — see `LICENSE`. Upstream portions remain under their MIT terms; see `NOTICE.md`.
