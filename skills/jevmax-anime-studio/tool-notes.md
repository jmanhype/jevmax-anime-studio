# Tool notes

Part of the Jevmax Anime Studio skill. `SKILL.md` holds the rules and the order of work. This file holds the
facts that change: frame rates, limits, paid parts, links. Each note names its source.

**Dates.** The upstream skill checked its figures against the tools' READMEs on 2026-12-24. The fork's route
and machine facts are Jay's inventory of 2026-12-25 (`FORK-MAP.md` in the repo). Every note below was read
from the named source on 2026-12-25, or on the date it gives. The frame commands were run on test clips on
2026-12-25 and 2026-12-26, with ffmpeg on the Mac the review ran on. No tool under "Per tool" was installed or
run. Tools change: open the README again before you install, and ask Jay before installing anything.

## Frames: hold, count, pull, put back

Tested on 2026-12-25 and 2026-12-26 with ffmpeg 8.0.1 on numbered test clips, where each frame shows its own
number, so every output frame can be traced to its source. `-fps_mode` needs ffmpeg 5.1 or later; on an older
one write `-vsync vfr` in its place.

**Read the rate first.**

```bash
ffprobe -v error -select_streams v:0 -show_entries stream=r_frame_rate -of csv=p=0 raw.mp4
```

| Source | Rate it writes | Where that is stated |
|---|---|---|
| AniSora V3.1 and V3.2 | 16 fps; 81 frames is about 5 seconds | `anisoraV3/README.md` (the code for the V3.1 weights) and `anisoraV3.2/README.md`, the `--frame_num` note |
| Wan2.2 T2V, I2V 14B | 16 fps, 81 frames by default | `wan/configs/shared_config.py` (`sample_fps = 16`, `frame_num = 81`); the two model configs do not change it |
| Wan2.2 S2V-14B | 16 fps; the length follows the audio, in clips of 80 frames by default | `shared_config.py` for the rate; `generate.py` (`--infer_frames`, `--num_clip`) |
| Wan2.2 TI2V-5B | 24 fps, 121 frames | `wan/configs/wan_ti2v_5B.py`; its README says 720P at 24 fps |
| Wan2.2 Animate-14B, the repo's own command | 30 fps, in clips of 77 frames; the take is as long as the driving video | `wan/configs/wan_animate_14B.py`; `generate.py` passes the 77 as `clip_len`; `wan/animate.py` cuts the take to the driving frames |
| Wan2.2 Animate-14B, ComfyUI's template | 16 fps, a number typed into the workflow; 149 frames as it ships | `templates/video_wan2_2_14B_animate.json` in Comfy-Org/workflow_templates, read 2026-12-26 |
| PixVerse and Kling video | not checked | read it from the file |

**Hold.** The filter depends on the source rate.

| Source rate | Filter | What the test gave |
|---|---|---|
| 24 fps | `fps=12,fps=24` | every other frame, each held 2: true twos. Two seconds count 24 drawings |
| 16 fps | `fps=8,fps=24` | every second frame, each held 3: threes. Two seconds count 16 drawings |
| 16 fps | `fps=12,fps=24`, the wrong one | source frames 0 0 1 1 3 3 4 4 5 5 7 7: every fourth frame is never shown, the motion limps, and the count still reads 24 |
| 30 fps | none is even on twos or threes | `fps=12,fps=24` shows source frames 1 1 3 3 6 6 8 8 (steps of 2, then 3); `fps=8,fps=24` steps 4, 4, 4, 3. Both limp, though two seconds still count 24 or 16 drawings. `fps=6,fps=24` is even, every fifth frame held 4, but gives only 6 drawings a second. Ask Jay which one to use |
| any other | twos `fps=12,fps=24` if 12 divides the rate, threes `fps=8,fps=24` if 8 does, fours `fps=6,fps=24` if 6 does | 48 fps goes evenly on all three, 60 fps on twos and fours. 25 and 50 fps go evenly on none of them: ask Jay |

The 16 fps hold in full:

```bash
ffmpeg -nostdin -y -i raw16.mp4 -vf "fps=8,fps=24" -c:v libx264 -crf 14 -pix_fmt yuv420p threes.mp4
```

Held on threes, a 16 fps take shows every drawing for three frames, so it cannot carry an event of one or two
frames. A beat that must be frame-exact, such as a two-frame flip, belongs in code (Claude Animation Base).

**Count.** The last `frame=` number is the count of different drawings:

```bash
ffmpeg -nostdin -i held.mp4 -vf mpdecimate -an -f null -
```

**Pull the drawings out.** On a 24 fps clip `-vf fps=12` keeps every other frame, whatever it shows. On a
120-frame test clip built like the timing table of `examples/01-first-shot.md` (47 drawings: twos, a two-frame
flip on ones, two holds) it deleted one of the two flip drawings. Use it only on a stretch that is wholly on
twos, and `-vf fps=8` on one that is wholly on threes. For mixed timing, pull by content, unless the drawings go
through Video2X (see the end of this section):

```bash
ffmpeg -nostdin -y -i shot.mp4 -vf mpdecimate -fps_mode vfr -an drawings.mp4
```

On the same clip this kept all 47 drawings, none twice. The result is variable-rate: each drawing keeps its
start time. `mpdecimate` compares pictures, so grain, compression noise or a drifting camera can make a held
frame look new to it. The test clips were clean: check the count against your timing table.

**Put the holds back**, for example after upscaling:

```bash
ffmpeg -nostdin -y -i drawings.mp4 -vf "fps=24,tpad=stop_mode=clone:stop=-1" -frames:v 120 -c:v libx264 -crf 14 -pix_fmt yuv420p held.mp4
```

Set `-frames:v` to the shot's frame count. `stop=-1` repeats the last drawing until `-frames:v` ends the file,
so a last hold of any length comes back. Keep `-frames:v`: without it the command never ends. In the test this
gave back the original 120-frame sequence exactly. Without `tpad` the last hold is lost (97 or 98 frames in
tests, not 120), because the pulled file ends a frame or two after its last drawing starts.

**If Video2X sits between the two**, check the frame times, not only the count. By its code (read 2026-12-25,
not run) it gives every frame a time from its frame number: release 6.4.0 always, later source unless
`--no-recalculate-pts` is set. Run this on `drawings.mp4` and on its output, and compare:

```bash
ffprobe -v error -select_streams v:0 -show_entries frame=pts_time -of csv=p=0 drawings.mp4
```

If the times changed, the put-back gives wrong holds. With release 6.4.0, still the newest on 2026-12-26, they
change whenever the drawings before the last one are not all held equally long. Then upscale the held clip
whole, not the pulled drawings, and skip the put-back: at a steady 24 fps, times made from frame numbers are
the right times, so the holds stay (by the same code; Video2X was not run). It costs one upscale per frame, not
one per drawing.

## Memory on the 24 GB card

| Model | What its README says | Where |
|---|---|---|
| See-through | 12–16 GB at 1280 by default; about 10 GB with `--group_offload`, roughly 1.5 times slower; about 8 GB with the NF4 quantized pipeline or the block-swap script | README, lines 161 to 197 |
| Wan2.2 T2V, I2V, S2V 14B | the official commands need at least 80 GB | README, lines 150, 201, 271 |
| Wan2.2 TI2V-5B | at least 24 GB | README, line 234 |
| Wan2.2 Animate-14B | no figure | README, "Run Wan-Animate" |
| AniSora V3.1 | a 12 GB build was put on ModelScope (news entry of 2025-09-25) | root README |
| AniSora V3.2 | no figure; it runs as the Wan2.2 `i2v-A14B` task | `anisoraV3.2/README.md` |

Do a 2 second test before you promise a time, as `SKILL.md` says.

## Per tool

Not every bench tool has an entry here. For one without, use its link below and its own README.

### ComfyUI

- Partner nodes are paid API nodes. `--disable-partner-nodes` stops them loading; `--offline` disables them
  too. Both came with release 0.39.0 (2026-10-05). An older ComfyUI stops with an error on them: use
  `--disable-api-nodes` there. Source: `comfy/cli_args.py` at v0.38.0 and v0.39.0, read 2026-12-26.
- Jay's inventory records ComfyUI as proven on the 3090 box, and no anime workflow as verified there yet.

### MCP for Blender

- By default it lets the model run any Python inside Blender, and its README says to save your work before
  using it. Work in your own collection. `BLENDER_MCP_SAFE_MODE=1` makes it check each script and block
  risky code.
- Telemetry: sending your content is opt-in and off by default, but a small anonymous usage record is still
  sent unless `DISABLE_TELEMETRY=true` is set. It must be in the environment of the MCP server process: the
  `env` block for this server in the MCP client's config, or in front of the command that starts the server.
  A variable exported in the agent's own shell does not reach a server the client started. This is a lasting
  change to Jay's client config and needs a client restart: ask Jay first, or give Jay the line to add.
- Paid parts: the README has a Premium section (hosted 3D, world, image and video generators). The same
  generators also run on a key of your own (Tripo, Meshy, Hyper3D, Hunyuan3D, World Labs or fal.ai), and that
  service can charge for it. The cloud render is paid from RenderBoy credit. Treat all of it as spend: ask Jay
  first (README read again 2026-12-26).
- Licence: GPL-3.0-or-later from version 2.4.0.

### HyperFrames

- Usage data, by its privacy page (https://hyperframes.heygen.com/privacy, which carries no date): off until
  you agree where privacy law expects consent; on after a first-run notice everywhere else; always off in
  CI. Events go to PostHog's US cloud. The page lists file paths, project names, composition content,
  prompts and video as never sent.
- Turn it off with `HYPERFRAMES_NO_TELEMETRY=1` or `DO_NOT_TRACK=1`, or run `npx hyperframes telemetry disable`.
- `hyperframes feedback` also sends comments to HeyGen's feedback endpoints. The upstream skill noted that
  its skills may ask to send a usage note. Send nothing without Jay's yes.

### Nano Banana Pro (Gemini 3 Pro Image)

- The Nano Banana image models make 1K images by default and also offer 2K and 4K. The size is set with
  `image_size`. Jay's inventory lists this route as native vertical above 1080×1920 (`FORK-MAP.md`). The 1K
  default is smaller than that, so ask for `2K` or `4K` and check the size of what comes back.
- Up to 14 reference images can be mixed in one request. For this model that is up to 6 of objects, 5 of
  characters and 3 for style, so send at most 5 character plates.
- At 9:16 the sizes are 768×1376 (1K), 1536×2752 (2K) and 3072×5504 (4K).
- Source: Google's image-generation guide (https://aistudio.google.com/docs/image-generation), read 2026-12-26.

### AniSora

- The prompt line is the description followed by `aesthetic score: X.X. motion score: X.X. There is no text in the video.`
  Motion score runs from 2.0 to 4.0, and higher moves more. Source: `anisoraV3.2/README.md`.
- It writes 16 fps: see Frames above.

### Wan2.2 Animate

- Only Animate-14B does it. TI2V-5B makes video from text or an image and cannot stand in for it. Source:
  the README's model table.
- The README gives no memory figure for it. The repo's own command writes 30 fps, in clips of 77 frames; the
  take is as long as the driving video.
- On the 3090 the route is ComfyUI's "Wan2.2 Animate" template, which the upstream skill names. Its full title
  is "Wan2.2 Animate, Character Animation and Replacement". It is not verified on that box: pass a 2 second test
  before you promise it.
- As it ships, that template puts your character in place of the person in the driving video and keeps the
  video's background ("Mix" mode). To move your own drawing, switch it to "Move" first: disconnect
  `background_video` and `character_mask` from the sampling subgraph and from the extend one. Bypassing them is
  not enough, says a note inside it.
- It takes the driving video frame for frame and writes 16 fps, so a 24 fps video comes out 1.5 times as long
  and a 30 fps one almost twice. Turn the driving video into 16 fps first (`-vf fps=16`). From 24 or 48 fps the
  take then goes evenly on threes. From 30 or 60 fps it does not: at 30 the drawings step 4, 4, 4, 3, the limp of
  the 30 fps row above. `-vf fps=15` keeps both even, but the acting plays about 7% faster (tested on numbered
  clips on 2026-12-26). Film at 24 fps, or ask Jay which one to use.
- As it ships it makes 149 frames, about 9 seconds, whatever the length of the driving video: 77 in the first
  pass, which it saves as a separate file too, and 72 more in the `Video extend` group. A note inside it says
  how to add more. For the 2 second test, bypass that group and set `length` to 33 inside the first subgraph.
- The extend pass is wired square: its `width` sets the height too, so a take that is not square, such as 9:16,
  jumps closer at frame 78. Disconnect `height` inside that subgraph and type its value, or stay within the
  first 77 frames, 4.8 seconds. Source for these four notes: the template file, its docs page
  (https://docs.comfy.org/tutorials/video/wan/wan2-2-animate), and ComfyUI's `comfy_extras/nodes_wan.py` and
  `nodes_post_processing.py`, read 2026-12-26, not run.

### style2paints

- The download is a Windows x64 program (README, line 9), worked by hand. No machine in the skill's table is
  Windows, so ask Jay where this pass can run.
- Terms: see `licences.md`.

### RIFE

- Its `inference_video.py` (lines 226 to 243) compares small copies of neighbouring frames. When two are
  almost the same it drops the repeat and puts a model-made in-between of the frames around it in its place.
  So drawings on twos do not come out on twos: the second frame of each becomes an in-between. A longer hold
  loses at most its last frame that way. This was read in the code, not run.
- Give it one stretch with an even hold, pulled at that hold's rate: `fps=12` from twos, `fps=8` from threes,
  `fps=6` from fours. Never a file pulled by content: the script reads through ffmpeg, which pads the uneven
  times back to an even rate, and it stops after the file's own frame count. Of the 47-drawing test clip it
  would get only drawings 1 to 24, nearly all of them twice, and play them at half speed (the same read calls,
  run on 2026-12-26 without RIFE itself).
- To land on 24 fps, twos need 2 times (`--exp=1`), fours 4 times (`--exp=2`) and threes 3 times. `--exp` only
  doubles, so for threes use Video2X's RIFE (`-p rife -m 3`, read in the code of release 6.4.0 on 2026-12-26,
  not run). By both tools' code the stretch comes back 1 frame short from twos, 2 from threes and 3 from fours,
  because nothing follows its last drawing. Run the put-back command above on it, with the stretch's own frame
  count in `-frames:v`, or everything after it comes early.

### Cinetic, and Jay's model gate

- The gate is Jay's rule. Cinetic's own skill files name no model and no effort level.
- The check in `SKILL.md` shows what the client asked for: the model ID in the system prompt, and the effort
  level in the `CLAUDE_EFFORT` variable. Claude Code sets that variable from version 2.1.133 on (its public
  `CHANGELOG.md`, entry 2.1.133, read 2026-12-25; seen set in a 2.1.358 session on 2026-12-26); older clients
  do not. With no such variable the effort cannot be shown, so the gate is not met: stop and tell Jay.
- If `ANTHROPIC_BASE_URL` points anywhere but an Anthropic address, the session goes through a gateway,
  which can serve another model whatever the ID says. The check prints only the host of that address, because
  the rest of it can hold a password or a key.
- "Astra" in the gate is not defined anywhere in this repo. Ask Jay what it covers if a case turns on it.

### Jay's own routes and tools

PixVerse CLI, Kling, FLUX 3, the Codex image tool, Caramel-2, the YuE2 lane, Baku, Sculta and the SGFLIX and
short-drama skills. Nothing about them was checked for these notes: no CLI was run and no account was
opened. What `SKILL.md` says about them is Jay's inventory of 2026-12-25. One exception: PixVerse's public API
docs give code 500313 as "A network connection could not be established", and say that some codes differ by
operation (https://docs.platform.pixverse.ai/error-codes-2394992m0, read 2026-12-26). The meaning `SKILL.md`
gives it is Jay's.

`SKILL.md` gives no path for the PixVerse CLI (its command is `pixverse`), Caramel-2, the YuE2 lane or
`visual_take_reference_qc`. If you cannot find one on the machine you are on, ask Jay where it is. In a list of
installed skills, DirectorSKILL is called `cinematic-director` and Cinetic's Studio skill `cinetic-studio` (their
repos, read 2026-12-26).

The cross-family judge: the skill does not say which model families count, or who the judge is. Ask Jay before
step 13.

## Where the install and run commands are

This fork does not carry the upstream skill's section 4, "Commands per department" (187 of its 412 lines).
For install and run commands use:

- the tool's own README, from the links below;
- upstream section 4 as it stood when the fork was made:
  https://github.com/seeconever/anime-studio/blob/d8b6ca1c2c7285cc93dacf3daa0f0b976dd33fe4/skills/anime-studio/SKILL.md

None of those commands has been run on Jay's machines by this fork. Treat each as untested there, and ask
before installing (ground rules).

## Links

The bench, each tool under its own licence (`licences.md`). All but Cinetic come from the upstream skill:

- [AniSora](https://github.com/bilibili/Index-anisora)
- [ACE-Step 1.5](https://github.com/ACE-Music/ACE-Step-1.5)
- [Cinetic](https://github.com/Leonxlnx/cinetic)
- [Claude Animation Base](https://github.com/JohnHeibel/ClaudeAnimationBase)
- [ComfyUI](https://github.com/Comfy-Org/ComfyUI)
- [ControlNet](https://github.com/lllyasviel/ControlNet)
- [DirectorSKILL](https://github.com/wuwangzhang1216/DirectorSKILL)
- [GPT-SoVITS](https://github.com/bilibili/GPT-SoVITS)
- [HyperFrames](https://github.com/heygen-com/hyperframes)
- [MCP for Blender](https://github.com/ahujasid/mcp-for-blender)
- [RIFE](https://github.com/hzwer/ECCV2022-RIFE)
- [Sakuga VFX](https://github.com/finktheartist/sakuga-vfx)
- [See-through](https://github.com/shitagaki-lab/see-through)
- [style2paints](https://github.com/lllyasviel/style2paints)
- [three-vrm](https://github.com/pixiv/three-vrm)
- [Video2X](https://github.com/k4yt3x/video2x)
- [Wan2.2](https://github.com/Wan-Video/Wan2.2)
- The upstream skill: [seeconever/anime-studio](https://github.com/seeconever/anime-studio)
- This fork: [jmanhype/jevmax-anime-studio](https://github.com/jmanhype/jevmax-anime-studio). `FORK-MAP.md` and
  `examples/` are there.
