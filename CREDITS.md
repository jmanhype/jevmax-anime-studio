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
- `assets/film.webp` / `assets/film.mp4` — the studio launch film, v3 (2026-12-25), built with
  Cinetic Studio under Jay's gate (Anthropic models only, max effort). The owner rejected v1
  (8 s, silent, a PIL compositor piece) on sight and then ordered v2's 24 s superseded by the
  full 60 seconds at Cinetic's own demo standard. v3 was made the way the demo was: script
  first (`film/SCRIPT-60.md`), a 50-event edit map (`film/edit60.json`) rehearsed with
  `review.py --plan` before rendering (16 lines, 26.7 s of clear reading, no flags), picture
  drawn with Cinetic's stage/kinetic/lettering stack (Skia + HarfBuzz) in `film/scene60.py`,
  mixed in `film/mix60.py`. 60.000 s, 1920×1080, 60 fps, 3,600 frames. Two carries run the
  whole film: Mika's red star (falling star → hairpin → QC stamp → end-mark) and the frame
  counter (first frame → 24 frames = 1 second → the closing 3,600).
  Narration: Caramel-2, the owner's standing voice, nine lines recorded on his MacBook.
  Music: "Monolithic" by Nihilore — https://www.nihilore.com/drum-n-bass — CC BY 4.0
  (https://creativecommons.org/licenses/by/4.0/; licence: https://www.nihilore.com/license),
  retimed from 176 to 180 BPM so one beat is exactly 20 frames, and arranged in four landmarks
  cut on picture changes (source 0.0 / 150.0 / 255.0 / 398.0 s of the retimed copy).
  Effects: 93 placed contacts, every one verified against its frame. BigSoundBank (CC0 1.0,
  https://bigsoundbank.com/licenses.html): 8mm projector, mechanical winder, turned page,
  switch, electric switch, two air passes, typewriter space bar, camera trigger, pencil
  sketch, industrial relay, slide projector. "Holga shuttersound" by Doitashimashite (public
  domain dedication, https://commons.wikimedia.org/wiki/File:Holga_shuttersound.ogg). The
  counter tick and the resolve tone were synthesized in project (ffmpeg).
  v4 (2026-12-25, same day, on the owner's verdict that v3 read "basic"): the sign is now a
  physical object — lit paper, printed border, letterpress type, chains and a hook, an edge
  seen mid-flip, a decaying swing; the QC stamp strikes as ink (double strike, ring, rotated);
  a grain and vignette pass runs over the whole picture. Narration re-recorded with Kokoro-82M
  (af_heart — the engine Cinetic's own demo used; the owner's Caramel-2 mix remains one
  command away in `film/mix60.py` history). Sound layered: the landing carries a synthesized
  low thump, the flip a whoosh under the latch, the stamp a wet relay plus a paper slap —
  96 contacts, all verified. Export verified: 60.000 s, 1920×1080, 60 fps, −14.5 LUFS,
  −1.6 dBTP. The mix master (183 MB — grain is expensive) stays local; the shipped asset is a
  crf-19 delivery encode of it, audio copied bit-exact: SHA-256
  2652049ad560d3ef34a6faa35c0dea3a3369fe28a8d90166152dc0ae5b82c61e.
  The 30-second social cut (`assets/film-social-30s.mp4`, 2026-12-25) is cut from this
  master — cold open, demonstration, count — with its own mix (`film/mix30.py`): the score
  re-arranged on the cut's boundaries, six of the nine narration lines re-timed, 34 foley
  contacts mapped through the segment map and re-verified. 30.000 s, 1920×1080, 60 fps,
  −14.5 LUFS, −1.6 dBTP. It ends on the banner and the tagline; the closing 3,600 landing
  belongs to the full film. (One correction to v2's entry, which this replaces: its claim
  that "the film ends where the record ends" was wrong — v2's last landmark played the source
  to 420.15 s of a 434.02 s track under a fade.)

## Clips and stills

None yet. When a shot is finished with this skill, its entry goes here: what it is, which departments made
what, and where it was posted. Nothing gets an entry before it exists.
