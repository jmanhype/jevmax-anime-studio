# Credits

## The upstream skill

This repo is a fork of **anime-studio** by seeco (@seeconvm):

- Repo: https://github.com/seeconever/anime-studio
- Post: https://x.com/seeconvm/status/2135124526451294633
- Licence: MIT. The fork keeps his craft sections in substance and marks its changes in `README.md` and `FORK-MAP.md`.

His repo pairs 18 example clips with 18 repos as an editorial showcase. His own credits file states, and we
repeat it here because it is the honest version: **the clip authors did not say they used the repos they are
paired with, and they are not part of his project.** This fork makes no such pairings. There are no third-party
clips or stills in this repo.

## The departments

Jay's own, built before this fork and not part of it — the skill calls them, it does not contain them:

- SGFLIX character / world / environment bible skills, poster-first validate, factory pipeline, QC validate — Jay Guthrie.
- Short-drama suite (develop, write, assets, image prompts, storyboard, video prompts, produce, edit, review) — Jay Guthrie.
- Screenwriting library (structure, character/conflict, dialogue, scene craft, style modes) — Jay Guthrie, distilled from the published sources named inside each skill.
- Baku and Sculta — Jay's staging tools (Baku `ba` 0.5.1, Sculta 0.4.6, verified 2026-12-25).
- Caramel-2 — Jay's standing narration voice, on his MacBook.

Upstream bench, linked not vendored — each under its own licence (table in the SKILL.md, §10):

- [AI Anime Series](https://github.com/10291124jcjc-dotcom/ai-anime-series), [Shuohao Skills](https://github.com/eternityspring/shuohao-skills), [DirectorSKILL](https://github.com/wuwangzhang1216/DirectorSKILL), [style2paints](https://github.com/lllyasviel/style2paints), [ControlNet](https://github.com/lllyasviel/ControlNet), [See-through](https://github.com/shitagaki-lab/see-through), [Claude Animation Base](https://github.com/JohnHeibel/ClaudeAnimationBase), [Sakuga VFX](https://github.com/finktheartist/sakuga-vfx), [Wan2.2](https://github.com/Wan-Video/Wan2.2), [AniSora](https://github.com/bilibili/Index-anisora), [ComfyUI](https://github.com/Comfy-Org/ComfyUI), [MCP for Blender](https://github.com/ahujasid/mcp-for-blender), [three-vrm](https://github.com/pixiv/three-vrm), [Video2X](https://github.com/k4yt3x/video2x), [RIFE](https://github.com/hzwer/ECCV2022-RIFE), [GPT-SoVITS](https://github.com/bilibili/GPT-SoVITS), [ACE-Step 1.5](https://github.com/ACE-Music/ACE-Step-1.5), [HyperFrames](https://github.com/heygen-com/hyperframes).
- [Cinetic](https://github.com/Leonxlnx/cinetic) by Leon Lin — motion design from code (MIT). Added to the fork 2026-12-25 on Jay's order, under his gate: Anthropic models only (Opus 5.6 / Fable 5.2), max effort.

## Repo art

Made for this repo on 2026-12-25, AI-generated on Jay's order and inspected frame by frame before commit:

- `assets/banner.webp` and `assets/social-preview.png` — Mika (the original character from
  `examples/01-first-shot.md`: black bob, chipped red star hairpin, teal polo, black apron) at the konbini
  door at dawn; titles rendered in-image.
- `assets/film.webp` — the example shot as a six-frame film strip: reach, key, relief, flip, CLOSED, forehead
  on glass.
- `assets/cards/` — six department cards (bible, staging, colour, motion, sound, qc) sliced from one grid.
  Known nit, recorded honestly: on the colour card her apron is still white — the drawing is mid-colouring,
  which is what the card depicts.
- `assets/film.webp` / `assets/film.mp4` — the studio launch film, Cinetic's first real job here
  (2026-12-25), directed by an Anthropic model at max effort per Jay's gate, built entirely from
  code (`film/scene.py` on Cinetic's `stage.py`/`fx.py`; every frame a pure function of t).
  24.0 s, 1920×1080, 60 fps. Five beats: the sign flip lands with EVERY FRAME; six frames rush past
  and stop dead — COUNTED.; six department bands resolve — ONE SKILL.; the dawn frame resolves
  coarse to final — NOTHING SHIPS UNCHECKED.; the banner is the end mark. Export verified on the
  decoded file: −14.3 LUFS integrated, −1.5 dBTP, cue peaks within 0.4 ms of their frames.
  Music: "Monolithic" by Nihilore — https://www.nihilore.com/drum-n-bass — CC BY 4.0
  (https://creativecommons.org/licenses/by/4.0/; licence: https://www.nihilore.com/license).
  The arrangement is two landmarks of the track cut on its own beat grid; the film ends where the
  record ends. Effects: "Holga shuttersound" by Doitashimashite (public domain dedication,
  https://commons.wikimedia.org/wiki/File:Holga_shuttersound.ogg); the band slice and the resolve
  tone were synthesized in project (ffmpeg) and are credited as recorded for this film.
  An earlier v1 (8 s, silent, a PIL compositor piece, `assets/build_film.py`) shipped first and was
  rejected by the owner the same night; v2 replaced it. The still strip is `assets/film-strip.webp`.

## Clips and stills

None yet. When a shot is finished with this skill, its entry goes here: what it is, which departments made
what, and where it was posted. Nothing gets an entry before it exists.
