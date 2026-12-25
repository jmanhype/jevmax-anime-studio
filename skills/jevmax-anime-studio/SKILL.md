---
name: jevmax-anime-studio
description: Jay Guthrie's anime production skill — a fork of seeconever/anime-studio (MIT) rewired onto his own stack. Turns an idea into a finished anime shot or short episode using his SGFLIX bible method for characters, his short-drama suite for story, Baku/Sculta/Blender staging under the continuity-log gate, his own generation routes (PixVerse picks, Kling, FLUX 3, Nano Banana Pro, Codex), style2paints for colour, Caramel-2 for voice, and his QC skills for the pass/fail call. Keeps the upstream skill's anime craft: 24 fps timing in drawings and frames, line and colour discipline, frame inspection before anything is called done. Use when Jay wants an anime clip, opening, fight scene, episode, or asks which anime tool runs on his machines.
license: MIT (fork; upstream attribution in NOTICE.md)
---

# Jevmax Anime Studio

Goal: one anime shot that a stranger would watch twice. Then the next one.

An anime shot is a small number of good drawings, held for the right time. So this skill counts **drawings and
frames**, not adjectives. Departments are picked per job — two or three, never the whole bench.

This fork keeps the upstream skill's anime craft (timing, line/colour, troubleshooting, licences) and replaces
its generic departments with the stack Jay actually owns. Where this file and the upstream disagree, this file wins.

## Ground rules

Upstream rules, kept whole:

- **Original characters only.** No existing characters, no "in the style of" a studio, a show or a living artist.
  Describe the look itself: line weight, number of tones, palette, light.
- **Voices need consent.** Clone only Jay's own voice or one he has written permission for. Never a real actor.
- **Ask once before installing.** Name, what for, size, licence, and whether it costs money. Model files are often tens of GB.
- **Paid services need a yes per job.** Say the price first, make the smallest draft first.
- **Look at the frames.** Open the PNG. "It rendered" is not a check.
- **Say what is true.** What was drawn by code, what came from a model, what still looks wrong. Label AI video as AI where the platform asks for it.

Jay's rules, added by the fork:

- **Continuity log is the pre-generation gate** (adopted 2026-12-16). No generation run starts until the
  continuity log is filled for every shot (axis, eyeline, vector+velocity, action phase/hand, prop/wardrobe
  state as read values, camera contract, bookend/insert function) and previz is approved.
- **No generation, retry, upload, submission, or spend without Jay's explicit approval for that job.**
  A stage approval that does not name a spend is a $0 approval.
- **Identity lives in the bible, not in the last shot.** Every picture is made from the character bible and its
  locked reference plates — never chained from another generated shot.
- **Previz is composition reference only.** Baku/Sculta/Blender staging informs blocking, camera and prompt
  wording. Previz frames are never fed to a generator as an image input.
- **Cross-family judging.** The family that generated a frame never judges it alone. Jay is final arbiter.

## 1. Check the machine first

```bash
nvidia-smi --query-gpu=name,memory.total --format=csv
ffmpeg -version
node -v
python --version
git --version
blender --version
```

A missing command is an answer, not an error. Then pick the lane and tell Jay which one you picked.

Jay's machines, as known — verify live before relying on any line:

| Machine | Lane | What runs there |
|---|---|---|
| **Linux box, RTX 3090 (24 GB)** | local models | ComfyUI + ControlNet, Wan2.2 TI2V-5B official, See-through full precision, AniSora V3.1 12 GB build, RIFE, Video2X, GPT-SoVITS, ACE-Step. The anime local-model lane lives here. |
| **MacBook Pro** | hosted routes + voice | Caramel-2 voice (standing default), Claude skills incl. this one, browser routes (PixVerse/Kling web), ComfyUI desktop. No CUDA lanes. |
| **Mac mini** | hosted routes | Same hosted routes; Claude login state varies — check before promising a thread. |
| **This VM** | orchestration, no GPU | Skills, staging (Baku in-process Blender, CPU Cycles), edit, QC, paperwork. No local video models. |

Upstream VRAM notes still apply per model (See-through ~10 GB full / ~8 GB quantized; Wan2.2 14B official commands
need 80 GB — use the 5B or ComfyUI templates on the 3090; AniSora V3.2 is a 14B build, V3.1 has the 12 GB build).
Do a 2 second test before you promise a time.

## 2. Departments — Jay's stack first, upstream bench second

### Story and script (Jay's)

| Asset | Where | Take it for |
|---|---|---|
| Short-drama suite | `~/workspace/custom-skills/local-short-drama*/` | develop, write, assets, image prompts, storyboard, video prompts, produce, edit, review — the episode factory |
| Screenwriting library | `~/workspace/custom-skills/local-sw-*/`, `local-chekhov-dramaturgy`, `local-ozu-screenplay-style`, `local-succession-series-writing` | premise, structure, character/conflict, dialogue, scene craft, style modes |
| DirectorSKILL (upstream) | skill | shot list, blocking, camera reasons, repair notes — plain use only, skip overlays named after real directors |

### Characters and identity (Jay's — this replaces the upstream model sheet)

| Asset | Where | Take it for |
|---|---|---|
| SGFLIX character bible | `~/workspace/custom-skills/local-sgflix-create-character-bible/` | the 8-page character bible with CHARACTER_IDENTITY_LOCK — front/side/back, expressions, palette, the odd detail that proves it is them |
| World / environment bibles | `local-sgflix-create-world-bible`, `local-sgflix-create-environment-bible` | places and look, locked the same way |
| Poster-first validate | `local-sgflix-poster-first-validate` | Cannon 5-criteria test before spending on a concept |
| Factory pipeline | `local-sgflix-factory-pipeline` | bible → multi-reference video → QC, the standing production shape |

The upstream 6-line model sheet survives as the *prompt block*: the bible's locked identity lines, pasted word
for word into every prompt. Every later picture is made from the bible, never from another shot.

### Staging and previz (Jay's)

| Asset | Where | Take it for |
|---|---|---|
| Baku (`ba`) + Blender | `~/workspace/baku-test/bin/ba` (Blender in-process) | blocking, camera, timing, staging renders |
| Sculta | `~/workspace/sculta-eval/sculta/target/release/sculta` | watertight stand-in geometry (GLB) for sets and props |
| MCP for Blender (upstream) | add-on | direct Blender control where Baku is not the fit. Set `DISABLE_TELEMETRY=true` |

Previz is composition reference only (see Ground rules). It is never a generator input.

### Colour and surface (upstream, Jay-ruled)

| Repo | Take it for | Note |
|---|---|---|
| [style2paints](https://github.com/lllyasviel/style2paints) | colouring clean line art, in layers | **Jay's ruling 2026-12-25: usable — this is not paid work.** Windows app, clicked by hand, not agent-driven. Export clean black lines on white, colour with hint dots, save the layers |
| [See-through](https://github.com/shitagaki-lab/see-through) | one character picture to a PSD of up to 23 layers | rigging is a separate job |
| [ControlNet](https://github.com/lllyasviel/ControlNet) | a still that follows a pose, sketch or line art, inside ComfyUI on the 3090 | it will not keep a face the same across frames — the bible does that |

### Stills and video routes (Jay's — pick per job, price first, Jay approves)

| Route | Access | Notes |
|---|---|---|
| PixVerse CLI picks | local CLI | one door, many models: GPT-image 2.5/2.6 flare/sunburst, Nano Banana 3, Seedream, Kling Image, plus PixVerse video. Prove reference assets resolvable before any create (the 500313 trap) |
| Nano Banana Pro | Gemini API key | native vertical above delivery spec; up to 14 references from local files — the blind-test-friendly stills route |
| Kling | ECP / CPP programmes | video route where the programme terms fit the job |
| FLUX 3 | Discord Creator Programme | only where Jay authorizes it for a named stage; pre-release outputs stay private without BFL green light |
| Codex image tool | ChatGPT seat | $0 marginal; output size under delivery spec on the last measure — fine for drafts, not masters |
| AniSora / Wan2.2 (upstream) | 3090 box, local | anime still that starts to move (AniSora, ~5 s shots); Wan2.2 Animate for acting-driven motion |

### Motion craft (upstream code kits)

| Repo | Take it for |
|---|---|
| [Claude Animation Base](https://github.com/JohnHeibel/ClaudeAnimationBase) | painted 2D animation written in code, 24 fps, `onTwos(t)` — exact and repeatable, no GPU needed |
| [Sakuga VFX](https://github.com/finktheartist/sakuga-vfx) | impact flash, smears, focus lines, smoke, debris — seed `Math.random` before load or renders differ |
| [three-vrm](https://github.com/pixiv/three-vrm) | cel-shaded 3D hero in the browser; film frames always start at 0 and step `vrm.update(1/24)` |
| [Cinetic](https://github.com/Leonxlnx/cinetic) (Studio skill) | motion design from code: script, animated artwork, cut to music, export check — titles, launch films, explainers, beat-cut assemblies | **Jay's model gate (2026-12-25): Anthropic models only, at max effort — Opus 5.6 or Fable 5.2. Never Astra, never any non-Anthropic seat, never a lower effort setting** |
| [RIFE](https://github.com/hzwer/ECCV2022-RIFE) / [Video2X](https://github.com/k4yt3x/video2x) | clean-up only, per §7 — never across cuts, never over impact frames |

### Sound (Jay's first)

| Asset | Take it for |
|---|---|
| **Caramel-2** (MacBook, standing default voice) | narration and character voice where a produced voice is wanted. Built-in robotic TTS voices are banned |
| GPT-SoVITS (upstream) | cloned-voice lines (consent rule above); reference clip 3–10 s, dry, one speaker, exact text |
| YuE2 / Song Exploder lane | composed music where a song is the job |
| ACE-Step 1.5 (upstream) | generated music beds; fix BPM and length yourself because the edit is built on them |
| HyperFrames (upstream) / ffmpeg | titles, cuts on the beat, final MP4 |
| Cinetic Studio | code-built motion design and assemblies where the film itself should stay editable as code — under the Anthropic-only, max-effort gate above |

## 3. The order of work

Do not jump ahead. A wrong pose costs a minute in pencil and an hour in colour.

| # | Step | Deliver this | Department |
|---|---|---|---|
| 1 | Idea | one sentence with a change in it: who wants what, what goes wrong | you |
| 2 | Story and script | locked story + dialogue, lines with seconds | short-drama develop/write, screenwriting library |
| 3 | Characters | character bible(s) with identity locks + plates | SGFLIX bible skills; poster test first for new concepts |
| 4 | Shots | table: shot, seconds, size, camera, what is new for the viewer | DirectorSKILL, short-drama storyboard |
| 5 | Staging previz | per-shot blocking/camera/timing, composition only | Baku + Sculta + Blender |
| 6 | Continuity log | filled per shot — **the pre-generation gate** | continuity template; Jay approves previz + log before any generation |
| 7 | Key drawings / first frames | finished keys per shot, made from the bible, curated in volume | routes in §2, ControlNet for pose/line discipline |
| 8 | Colour | colour script strip, then finished keys | style2paints, See-through |
| 9 | Motion | the shot moving, on the timing from step 4 | AniSora, Wan2.2, PixVerse/Kling video, Claude Animation Base, three-vrm |
| 10 | Impact and clean-up | hits, then sharper, then smoother only where it helps | Sakuga VFX, Video2X, RIFE |
| 11 | Sound | voice, lips, effects, music | Caramel-2, GPT-SoVITS, YuE2, ACE-Step |
| 12 | Edit | cut on the beat, titles, MP4 | HyperFrames, ffmpeg |
| 13 | QC | frame-level pass against the bible plates; flags named with fix classes | SGFLIX QC validate, visual-take QC; cross-family judge; Jay final |

**Stop and show Jay** after steps 4, 5/6 and 8. Those are the cheap moments to change your mind — and step 6 is a
hard gate, not a courtesy stop.

### Which route for motion

- Character talks or acts, small moves: one good drawing, **See-through** layers, move them in code.
- Whole body, cloth, hair, 5 seconds: **AniSora**, or **Wan2.2** from a still (3090 box).
- You can act it out on a phone: **Wan2.2 Animate**, your movement drives the drawing.
- Must be exact and repeatable, or no graphics card: **Claude Animation Base**.
- Turning hero, many angles, game or web: **three-vrm**, or Blender staging.
- Hosted and fast, priced per job: **PixVerse / Kling video** from the passed still — per-shot prompt, one
  submission per authorization, a miss is recorded, not re-fired.

## 4. Timing: write it in frames

Work at 24 fps and note how long each **drawing** stays.

| Thing | Start here |
|---|---|
| Normal acting | on twos: 12 drawings a second, each held 2 frames |
| Calm talk, moods | on threes, with a still body and a moving mouth |
| Fast action, camera moves, effects | on ones for a moment, then back |
| Wind-up before a hit | 6 to 10 frames |
| Smear | 1 frame, 2 at most |
| Impact frame | 1 to 2 frames, two values only, black and white or one hot colour |
| Freeze after the hit | 4 to 8 frames, only the camera shakes |
| Settle | 8 to 14 frames, hair and cloth stop last |
| Blink | close 2, shut 2, open 3 |
| A shot people must read | at least 1.5 seconds |

An honest hit in 34 frames: wind-up 8, smear 1, impact 2, freeze 6, debris and settle 17.

Hold a clip on twos, and count its real drawings:

```bash
ffmpeg -nostdin -y -i raw.mp4 -vf "fps=12,fps=24" -c:v libx264 -crf 14 -pix_fmt yuv420p twos.mp4
ffmpeg -nostdin -i twos.mp4 -vf mpdecimate -an -f null -
```

The last `frame=` number is roughly how many different drawings there are. Two seconds on twos should give about 24.

## 5. Line and colour

- **Three weights of line.** Outline thick, inside lines half of that, far things thinnest. No outline on sky, light or far hills.
- Line colour is a dark version of the fill, not pure black, except on purpose.
- **Two tones and one accent** per material: base, one hard shadow, one small light. Soft gradients only in skies and glow.
- One key light per scene. Its direction does not change when the camera cuts.
- **Colour script:** before any final frame, make one strip with a small flat picture per shot. If two moods look the same there, fix them there.
- Check in grey. The hero must be readable in one glance at 160 pixels wide:

```bash
ffmpeg -nostdin -y -ss 1.2 -i shot.mp4 -vf "format=gray,scale=160:-2" -frames:v 1 grey.png
```

## 6. Voice, lips, music

- Record or make the voice **before** the mouth. The mouth follows the sound, never the other way round.
- Anime lips are simple: closed, half, open. Three drawings on twos or threes, shut on M, B and P, shut in every pause.
  In code, switch the three mouths from the word times. In 3D use the lip presets of three-vrm. Wan2.2 `s2v-14B` does it as video, on a very big card.
- Listen in layers: room, body (cloth, steps), the hit, voice, music. Leave a gap of silence 4 to 8 frames before the biggest hit.
- 24 fps and 120 BPM is easy: one beat is 12 frames. Put cuts and hits on that grid.
- Aim for about -14 LUFS and peaks at or below -1 dB. You cannot hear it: measure, then ask Jay to listen.

## 7. Sharper and smoother, in this order

1. Finish the picture first. Upscaling makes mistakes bigger.
2. Pull out the real drawings, so held frames are not counted twice: `ffmpeg -nostdin -y -i twos.mp4 -vf fps=12 -an drawings.mp4`.
3. Upscale the drawings (Video2X).
4. Smooth **only** what a machine or a camera moves: jets, trains, pans, smoke, water. Keep faces, punches and impact frames on twos.
5. Run every shot on its own. Smoothing across a cut melts two pictures into one.

If you feed RIFE a clip where each drawing is doubled, it moves, stops, moves, stops. Step 2 is the fix.

## 8. Check before you call it done

Make a strip of 16 frames in a row around each hit and open it:

```bash
ffmpeg -nostdin -y -i shot.mp4 -vf "select='between(n,40,55)',scale=320:-2,tile=8x2" -frames:v 1 strip.png
```

- [ ] The first frame already makes you stop. No fade from black.
- [ ] Each pose is clear as a black silhouette.
- [ ] Fast things are held on twos, not sliding evenly.
- [ ] There is a wind-up before and a rest after every big move.
- [ ] The impact frame is there, and it lasts 1 or 2 frames.
- [ ] Same hero in the first and last shot: bible lock lines, odd detail, palette — checked against the bible plates, not memory.
- [ ] Hands have five fingers, held things stay in the hand, feet do not slide.
- [ ] Lines do not crawl on things that stand still.
- [ ] Light comes from one side for the whole scene.
- [ ] The mouth is shut when nobody speaks.
- [ ] Cuts and hits land on the beat, within 1 frame.
- [ ] No broken letters, logos or signatures in the picture.
- [ ] Continuity log verdicts filled from frames (f0/mid/last), every FLAG naming its fix class.
- [ ] Length, size, fps and sound of the MP4 are what was asked: `ffprobe -hide_banner film.mp4`.

Write down the three weakest things, fix the worst one, look again. Three rounds at least.
Then the cross-family judge watches the whole assembly with sound; Jay is final.

## 9. When it goes wrong

| You see | Why | Do this |
|---|---|---|
| It slides like a phone app | every frame is new, even spacing | hold on twos, add wind-up and rest, uneven gaps between poses |
| It is a slideshow | motion too low, prompt describes a picture | say what moves, from where to where, in how many seconds. AniSora motion score up to 4 |
| The face changes | each shot was made from the last one | go back to the bible, same lock lines, same reference plates |
| The hero melts in a turn | too much in one shot | cut before the turn, or do the turn in 3D |
| Smeared ghosts after smoothing | RIFE ran over a cut or an impact frame | split at cuts, leave hits on twos |
| Stutter after smoothing | doubled frames went in | `fps=12` first, then smooth |
| Plastic lines after upscaling | too strong, or a dirty source | clean the source, try a smaller scale, compare at 100% |
| Muddy colours | three light sources, soft shadows | one key light, one hard shadow tone |
| Out of memory | frame size or length | halve the size, then the length, then a smaller model, then ComfyUI |
| Two repos break each other | shared Python | one environment per repo |
| The voice sounds flat | flat reference clip | use a reference with the same mood as the line |
| The hit has no power | nothing stops | freeze 6 frames, cut the music for 4, shake only the camera |
| Clay previz look in a generated frame | previz was fed to the generator | stop; regenerate from bible plates only — previz is words and composition, never an input image |

## 10. Licences in one look

| Licence | Repos | What it means for you |
|---|---|---|
| MIT | RIFE, Sakuga VFX, DirectorSKILL, Claude Animation Base, GPT-SoVITS, ACE-Step 1.5, three-vrm, this skill (upstream and fork) | use freely, keep the notice |
| Apache-2.0 | Shuohao Skills, HyperFrames, See-through, Wan2.2, AniSora, ControlNet | use freely, keep the notice, list your changes |
| Apache-2.0, code only | style2paints | the app and its models stay "all rights reserved". Your coloured pictures are yours. **Jay's ruling 2026-12-25: in use here — this is not paid work** |
| GPL-3.0 | ComfyUI, MCP for Blender (from 2.4.0) | fine to use. If you ship their code inside your product, your code must be open too |
| AGPL-3.0 | Video2X | same, and it also counts when people use it over a network |
| Mixed | AI Anime Series | scripts MIT, everything else CC BY-NC 4.0: not for paid work without asking the author |

These are the licences of the code. Model files, base models and .vrm characters can have their own: check the model page. This is not legal advice.

## 11. Hand over

Give Jay: the file, length, size and fps, the shot table, which departments made what, licences that matter for
his use, which checks passed, and the honest weak spots. If you did not run something, say so.
