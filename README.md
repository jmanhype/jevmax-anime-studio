# Jevmax Anime Studio

![Jevmax Anime Studio — Mika at the konbini door at dawn](assets/banner.webp)

One skill that runs a small anime studio out of a single chat — on the stack its owner actually has.

It turns an idea into a finished anime shot or short episode: story, character bibles with locked identity,
shot table, staged previz, a continuity log that gates shot generation, key drawings, cel colour, motion timed
in frames, voice, music, edit, and a QC pass that looks at the frames before anything is called done.

This is a fork of [seeconever/anime-studio](https://github.com/seeconever/anime-studio) (MIT). His skill points
at 18 public repos. This one keeps his craft — timing in drawings and frames, line and colour discipline,
clean-up order, honest hand-over — and points instead at the departments its owner built and runs: the SGFLIX
bible factory, a 13-skill short-drama suite, Baku/Sculta staging, and his own generation routes. Attribution:
`NOTICE.md`. The list of changes: `FORK-MAP.md`, under "What the fork changes".

## How it works

Thirteen steps, in order, with three stops to show the owner (shot table, previz + continuity log, colour):

1. Idea — one sentence with a change in it.
2. Story and script — locked, lines with seconds.
3. Characters — an 8-page bible per hero, identity locked, plates first.
4. Shots — a table: shot, seconds, size, camera, what is new.
5. Staging previz — blocking and camera in Blender, composition only.
6. **Continuity log — the pre-generation gate. No shot is generated until it is filled and previz is approved.**
7. Key drawings — first, extreme and last pose in line only, from the bible plates, never from another shot.
8. Colour — colour script strip first, then finished keys: style2paints in the owner's hand, or a stills route
   the owner picks.
9. Motion — on the timing from the shot table: twos, threes, ones where it counts.
10. Impact and clean-up — hits first, sharpen, smooth only what a machine or camera moves.
11. Sound — voice before mouth, always.
12. Edit — cut on the beat.
13. QC — frame-level, against the bible, judged cross-family. The owner is final.

The full method and the timing tables are in
[`skills/jevmax-anime-studio/SKILL.md`](skills/jevmax-anime-studio/SKILL.md). The troubleshooting page, the
licence table, the continuity-log form and the per-tool notes sit beside it in the same folder.

## The departments

| Stage | Department |
|---|---|
| Story / script | Short-drama suite + screenwriting library (the owner's skills); DirectorSKILL for the shot table |
| Characters | SGFLIX character / world / environment bibles, poster-first validate, factory pipeline |
| Staging | Baku + Sculta + Blender; MCP for Blender where Baku is not the fit |
| Colour / surface | style2paints, See-through, ControlNet in ComfyUI |
| Stills | PixVerse picks (GPT-image 2.5/2.6, Nano Banana 3, Seedream, Kling Image), Nano Banana Pro, FLUX 3, Codex |
| Motion | AniSora and Wan2.2 on the owner's 3090 box, PixVerse / Kling video, Claude Animation Base, three-vrm |
| Effects / clean-up | Sakuga VFX, Video2X, RIFE |
| Voice | Caramel-2 first; GPT-SoVITS where a consented clone is the job |
| Music / sound effects | YuE2 lane, ACE-Step 1.5; effects made with ffmpeg, or a credited public-domain or CC0 recording |
| Motion design / assemblies | Cinetic Studio — code-built films, Anthropic models only at max effort (the owner's gate) |
| Edit / QC | HyperFrames + ffmpeg; SGFLIX QC validate + visual-take QC; a cross-family judge; the owner is final |

Credits for the owner's skills, the upstream bench, the hosted routes and the film's audio: `CREDITS.md`.

## Examples

[`examples/01-first-shot.md`](examples/01-first-shot.md) — one original shot specced end to end the way the
skill runs it. Finished episodes join the folder as they are made; nothing is listed before it exists.

![The studio launch film — 60 seconds, every frame counted](assets/film.webp)

The launch film above is a real Cinetic Studio production: a script and a 50-event edit map
rehearsed before a single frame rendered, a licensed score retimed to a frame-exact beat grid and
arranged on picture changes, 96 placed sound effects, narration by the Kokoro-82M voice model, and
a measured review pass on the decoded export. It is drawn and assembled in code from this repo's
AI-generated stills: the six-frame strip (`assets/film-strip.webp`), the banner and the six
department cards. Those pictures were made for the repo. They are not output of the skill, and no
shot has been made with the skill yet. Full picture + sound: [`assets/film.mp4`](assets/film.mp4)
(1920×1080, 60 fps, 60.0 s). A 30-second cut is
[`assets/film-social-30s.mp4`](assets/film-social-30s.mp4). The code is in [`film/`](film/); what a
rebuild needs is in [`film/README.md`](film/README.md).

## Use it

Copy the whole `skills/jevmax-anime-studio/` folder into your Claude skills folder and restart. The skill file
points to the reference files beside it, so copy all of them. Then ask for a machine check: the skill reads
the machine first and says honestly which lane it is in. On any machine but the owner's, most departments will
be missing — the skill is written for his stack, and says so.

## Status

- 2026-12-25: forked, published, and installed as the owner's live anime-studio skill on his VM and MacBook
  Pro (copies hash-verified at install; the pristine upstream file is preserved separately).
- Repo art made 2026-12-25 on the owner's order: `assets/banner.webp`, `assets/film-strip.webp`,
  `assets/social-preview.png`, and six department cards in `assets/cards/` — inspected before commit. One nit
  was recorded then (a still-white apron on the colour card, mid-colouring as depicted). A review the same day
  found more; the known defects are listed in `CREDITS.md`, and none is fixed yet.
  Setting the social preview on GitHub itself is a repo-settings click only the owner can make.
- Cinetic added as a department the same night, under the owner's gate: Anthropic models only
  (Opus 5.6 / Fable 5.2), max effort. Its first job shipped in four versions, all on 2026-12-25: v1 (a quick
  silent compositor piece, `assets/build_film.py`) was rejected by the owner on sight — "nowhere near" Cinetic's
  own launch film, and silent. v2 (24 s, full Cinetic workflow, with sound) shipped the same night;
  the owner then ordered the real thing at the demo's own length and standard — v3: 60 seconds,
  scripted and edit-mapped first, built with Cinetic's kinetic-type stack after a frame-by-frame
  dissection of Cinetic's own launch film. v4, the film above, followed on the owner's
  polish verdict: a physical hanging sign, ink-stamp QC, grain over the whole picture, Kokoro
  narration, layered sound. Details in `CREDITS.md` and `film/`.
- The two Grok bots briefed on the upstream skill (2026-12-25) have not yet been re-briefed on the fork.
- 2026-12-25 and 26, review pass: the skill file was corrected, and five files now sit beside it
  (`continuity-log.md`, `tool-notes.md`, `troubleshooting.md`, `licences.md`, `LICENSE`). The installed copies
  were not re-checked in this pass. By the record they hold the skill file as it was before it (SHA-256
  `98c103f2…2ede15`, commit cd0ae3b, whose message records the last re-sync), so they no longer match the
  repo. To update an install, copy every file in `skills/jevmax-anime-studio/` into the installed skill
  folder, over its `SKILL.md`. By the record in `FORK-MAP.md`, that folder is named `anime-studio` on the
  owner's machines.

## Licence

MIT — see `LICENSE`. Upstream portions remain under their MIT terms; see `NOTICE.md`.

The launch films hold third-party audio under its own terms: "Monolithic" by Nihilore (CC BY 4.0) and sound
effects from BigSoundBank (CC0 1.0). The Noto Sans font files in `film/fonts/` are under the SIL Open Font
License 1.1 (`film/fonts/OFL.txt`). `film/audio/holga.ogg`, from an earlier version, is public domain. Credits
and links, and the music credit to post with either film: `CREDITS.md`.
