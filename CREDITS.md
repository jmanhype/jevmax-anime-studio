# Credits

## The upstream skill

This repo is a fork of **anime-studio** by seeco (@seeconvm):

- Repo: https://github.com/seeconever/anime-studio
- Launch post: https://x.com/seeconvm/status/2136205325078290732
- Course (the post the upstream README links as its full course): https://x.com/seeconvm/status/2135124526451294633
- Licence: MIT. The fork keeps his craft sections in substance and lists its changes in `FORK-MAP.md`, under "What the fork changes".

His repo pairs 18 example clips with 18 repos as an editorial showcase. His own credits file states, and we
repeat it here because it is the honest version: **the clip authors did not say they used the repos they are
paired with, and they are not part of his project.** This fork makes no such pairings. There are no third-party
clips or stills in this repo. Third-party audio used in the launch film is credited under Repo art.

## The departments

Jay's own, built before this fork and not part of it — the skill calls them, it does not contain them:

- SGFLIX character / world / environment bible skills, poster-first validate, factory pipeline, QC validate — Jay Guthrie.
- Short-drama suite (develop, write, assets, image prompts, storyboard, video prompts, produce, edit, review) — Jay Guthrie.
- Screenwriting library (structure, character/conflict, dialogue, scene craft, style modes) — Jay Guthrie, distilled from the published sources named inside each skill.
- Baku and Sculta — Jay's staging tools (Baku `ba` 0.5.1, Sculta 0.4.6, verified 2026-12-25).
- Caramel-2 — Jay's standing narration voice, on his MacBook.
- The YuE2 / Song Exploder music lane and `visual_take_reference_qc` — named in Jay's inventory (`FORK-MAP.md`).
  This repo does not record who made the tools under them.

Hosted routes and other tools the skill sends work to: PixVerse, Nano Banana Pro (Gemini 3 Pro Image), Kling,
FLUX 3, the Codex image tool, Blender for staging, and ffmpeg for sound effects, the edit and the frame checks.
They belong to their own makers. The skill calls them; this repo holds none of their code or models.

Upstream bench, linked not vendored — each under its own licence (table in `skills/jevmax-anime-studio/licences.md`):

- [DirectorSKILL](https://github.com/wuwangzhang1216/DirectorSKILL), [style2paints](https://github.com/lllyasviel/style2paints), [ControlNet](https://github.com/lllyasviel/ControlNet), [See-through](https://github.com/shitagaki-lab/see-through), [Claude Animation Base](https://github.com/JohnHeibel/ClaudeAnimationBase), [Sakuga VFX](https://github.com/finktheartist/sakuga-vfx), [Wan2.2](https://github.com/Wan-Video/Wan2.2), [AniSora](https://github.com/bilibili/Index-anisora), [ComfyUI](https://github.com/Comfy-Org/ComfyUI), [MCP for Blender](https://github.com/ahujasid/mcp-for-blender), [three-vrm](https://github.com/pixiv/three-vrm), [Video2X](https://github.com/k4yt3x/video2x), [RIFE](https://github.com/hzwer/ECCV2022-RIFE), [GPT-SoVITS](https://github.com/bilibili/GPT-SoVITS), [ACE-Step 1.5](https://github.com/ACE-Music/ACE-Step-1.5), [HyperFrames](https://github.com/heygen-com/hyperframes).
- [Cinetic](https://github.com/Leonxlnx/cinetic) by Leon Lin — motion design from code (MIT). Added to the fork 2026-12-25 on Jay's order, under his gate: Anthropic models only (Opus 5.6 / Fable 5.2), max effort.
- [AI Anime Series](https://github.com/10291124jcjc-dotcom/ai-anime-series) and [Shuohao Skills](https://github.com/eternityspring/shuohao-skills) — the upstream skill's script department. This fork does not route work to either (`FORK-MAP.md`).

## Repo art

Made for this repo on 2026-12-25, AI-generated on Jay's order and inspected frame by frame before commit.
A review the same day found the defects listed below the film entry; none is fixed yet.

- `assets/banner.webp` — Mika (the original character from `examples/01-first-shot.md`: black bob, chipped
  red star hairpin, teal polo, black apron) at the konbini door at dawn; title rendered in-image.
- `assets/social-preview.png` — Mika from about the waist up, holding a blank clapperboard, on a dark title card;
  titles rendered in-image.
- `assets/film-strip.webp` — six illustrative frames for the example shot, as a film strip: reach, key,
  relief, flip, CLOSED, forehead on glass. They picture the idea. They are not frames of the logged shot.
- `assets/cards/` — six department cards (bible, staging, colour, motion, sound, qc) sliced from one grid.
  Known nit, recorded honestly: on the colour card her apron is still white — the drawing is mid-colouring,
  which is what the card depicts.
- `assets/film.webp` / `assets/film.mp4` — the studio launch film, v4 (2026-12-25), built with
  Cinetic Studio under Jay's gate (Anthropic models only, max effort). The owner rejected v1
  (8 s, silent, a PIL compositor piece) on sight and then ordered v2's 24 s superseded by the
  full 60 seconds at Cinetic's own demo standard. v3 was made the way the demo was: script
  first (`film/SCRIPT-60.md`), a 50-event edit map (`film/edit60.json`) rehearsed with
  `review.py --plan` before rendering (16 lines, 26.7 s of clear reading, no flags), picture
  drawn with Cinetic's stage/kinetic/lettering stack (Skia + HarfBuzz) in `film/scene60.py`
  from the AI-generated stills listed above, mixed in `film/mix60.py`. 60.000 s, 1920×1080, 60 fps,
  3,600 frames. Two carries run the whole film: Mika's red star (falling star → hairpin → QC stamp →
  end-mark) and the frame counter (first frame → 24 frames = 1 second → the closing 3,599, the last of
  3,600 frames numbered from 0).
  Narration: v3 had Caramel-2, the owner's standing voice, nine lines recorded on his MacBook.
  v4, the film that ships, has Kokoro-82M instead (see v4, below).
  Music: "Monolithic" by Nihilore — https://www.nihilore.com/drum-n-bass — CC BY 4.0
  (https://creativecommons.org/licenses/by/4.0/; licence: https://www.nihilore.com/license),
  retimed from 176 to 180 BPM so one beat is exactly 20 frames, and arranged in four landmarks
  cut on picture changes (source 0.0 / 150.0 / 255.0 / 398.0 s of the retimed copy).
  Effects: 93 placed contacts in v3 and 96 in v4, every one verified against its frame. BigSoundBank
  (CC0 1.0, https://bigsoundbank.com/licenses.html): 8mm projector, mechanical winder, turned page,
  switch, electric switch, two air passes, typewriter space bar, camera trigger, pencil
  sketch, industrial relay, slide projector. `film/audio/wet/` holds processed copies of three of
  them: the switch, the turned page and the relay. The page file's tags still name David Greck as
  copyright holder; its source page gives the sound as CC0 (read 2026-12-26). The counter tick, the
  resolve tone and the low thump were synthesized in project (ffmpeg).
  Not in this film: "Holga shuttersound" by Doitashimashite (public domain dedication,
  https://commons.wikimedia.org/wiki/File:Holga_shuttersound.ogg). It was v2's latch sound, and the file
  is still in the repo (`film/audio/holga.ogg`).
  Type: Noto Sans Regular and Medium, version 2.004, copyright 2015 Google LLC, in `film/fonts/` under
  the SIL Open Font License 1.1 (`film/fonts/OFL.txt`).
  v4 (2026-12-25, same day, on the owner's verdict that v3 read "basic"): the sign is now a
  physical object — lit paper, printed border, letterpress type, chains and a hook, an edge
  seen mid-flip, a decaying swing; the QC stamp strikes as ink (double strike, ring, rotated);
  a grain and vignette pass runs over the whole picture. Narration re-recorded with Kokoro-82M
  (https://huggingface.co/hexgrad/Kokoro-82M, Apache-2.0; voice af_heart — the engine Cinetic's own demo
  used). The Caramel-2 mix is `film/mix60.py` at commit 8300a42; its voice files are not in the repo.
  Sound layered: the landing carries a synthesized
  low thump, the flip a whoosh under the latch, the stamp a wet relay plus a paper slap —
  96 contacts, all verified. Export verified: 60.000 s, 1920×1080, 60 fps, −14.5 LUFS,
  −1.6 dBTP. The mix master (183 MB — grain is expensive) stays local; the shipped asset is a
  crf-19 delivery encode of it, audio copied bit-exact: SHA-256
  2652049ad560d3ef34a6faa35c0dea3a3369fe28a8d90166152dc0ae5b82c61e.
  The 30-second social cut (`assets/film-social-30s.mp4`, 2026-12-25) is cut from this
  master — cold open, demonstration, count — with its own mix (`film/mix30.py`): the score
  re-arranged on the cut's boundaries, six of the nine narration lines re-timed, 36 foley
  contacts mapped through the segment map and re-verified. 30.000 s, 1920×1080, 60 fps,
  −14.6 LUFS, −1.8 dBTP. It ends on the banner and the tagline; the closing count
  belongs to the full film. (One correction to v2's entry, which this replaces: its claim
  that "the film ends where the record ends" was wrong — v2's last landmark played the source
  to 420.15 s of a 434.02 s track under a fade.)
  Neither film names its music on screen or in its tags, and the 30-second cut does not show this repo's
  address (checked 2026-12-26). CC BY 4.0 asks for the credit wherever a film is shared, so a post of either
  one must credit the music. This line does it: Music: "Monolithic" by Nihilore,
  https://www.nihilore.com/drum-n-bass, CC BY 4.0, https://creativecommons.org/licenses/by/4.0/, retimed, cut
  and mixed with narration and sound effects.

Known defects in the art, found in review on 2026-12-25 against the example's bible block and the
skill's own checklist (§8):

- **Hands.** The fists in strip frames 2 and 4 are malformed: no fingers can be counted. The small fist
  in frame 1 is a grey blur. The launch film shows all six strip frames in its panels, these included.
- **Hairpin side.** In 10 of the 11 images that show the pin it sits on Mika's own right. Only the social
  preview has it on her own left. Until this review the bible block said only "left side"; the example's log put
  the pin at screen-left for a camera inside with the door ahead, which is her own left. Jay to confirm.
- **Hairpin shape.** On the bible card the close-up has five points, but the clearest of the small heads shows
  four. Four points and a small stub on four other cards, five points elsewhere (counted 2026-12-26). The chip
  shows on the strip, the banner and the social preview, and on none of the cards.
- **Name tag.** No image shows a tag that reads MIKA. It is blank or smudged where it appears, and missing
  on the banner.
- **Apron.** Dark teal in strip frame 3, where the bible says black. White on the colour card, the nit
  recorded above.
- **Camera side.** Strip frames 4 and 5 and the banner are seen from the street. The example's log puts
  the camera inside. Only frame 6 fits it. No still shows the sign reading OPEN; the film
  draws its own sign, which does.
- **Extras.** The social preview gives her a white sleeve stripe and a pen in her apron pocket. She has
  neither in any other image.

## Clips and stills

None yet. When a shot is finished with this skill, its entry goes here: what it is, which departments made
what, and where it was posted. Nothing gets an entry before it exists.
