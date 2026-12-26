# Fork map — the inventory this fork was built from

Built 2026-12-25 from a live inventory of Jay's machines, skills, and chats (this VM's skill folders,
the Anime Studio deployment chat, and the Chief of Staff — Operations chat). This is the evidence under
the fork: what Jay already owns, stage by stage, against what the upstream skill promises.

Scope, noted in review on 2026-12-25: the sources are the three named in the brackets. No skill folder of
the MacBook or of the 3090 box is among them, so a skill that lives only there is not on this map.

## What Jay already has (stronger than upstream)

- **Story/script** — screenwriting library (`local-sw-*`: premise, structure, character/conflict, dialogue,
  scene craft, format/adaptation, industry) + style modes (Chekhov, Ozu, Succession) + short-drama
  develop/write. Upstream's script step is a paragraph by comparison.
- **Characters** — SGFLIX factory: `local-sgflix-create-character-bible` (8-page bibles, identity locks),
  world + environment bible skills, `local-sgflix-poster-first-validate` (Cannon test),
  `local-sgflix-factory-pipeline` (bible → multi-reference video → QC), `local-sgflix-qc-validate`.
- **Episode pipeline** — the 13-skill short-drama suite (`local-short-drama*`): develop, novel-analyze,
  write, assets, image-prompts, storyboard, video-prompts, produce, edit, review.
- **Staging** — Baku 0.5.1 + Sculta 0.4.6 + Blender (in-process), with the continuity-log pre-generation
  gate as a standing rule since 2026-12-16, and previz-is-composition-only learned the hard way
  (16 generations, 0 usable, when a clay guide was fed to a generator).
- **Routes** — PixVerse CLI (picks include GPT-image 2.5/2.6 flare/sunburst, Nano Banana 3, Seedream,
  Kling Image), Nano Banana Pro via Gemini key (native vertical above 1080×1920, up to 14 references),
  Kling ECP/CPP, FLUX 3 via Discord Creator Programme, Codex image tool ($0, under-spec size),
  ComfyUI experience (RecastRoom), RTX 3090 Linux box for local models.
- **Voice/music** — Caramel-2 on the MacBook (standing explainer voice; built-in robotic TTS banned),
  YuE2 / Song Exploder music lane.
- **QC** — `local-sgflix-qc-validate`, `visual_take_reference_qc`, frame-level inspection as habit,
  cross-family judging rule (the generating family never judges alone).

## What the upstream skill genuinely adds

- 24 fps timing discipline written in frames (on twos/threes, wind-up/smear/impact/freeze/settle numbers).
- The department-picking method: 2–3 repos per job, never all 18.
- Line and colour discipline (three line weights, two tones + accent, colour script, grey check).
- Clean-up order (finish → extract drawings → upscale → smooth only machine/camera motion).
- style2paints as the colour department — **Jay's ruling 2026-12-25: usable, not paid work.**
- The upstream bench for local anime models on the 3090 (AniSora, Wan2.2, See-through, ControlNet, RIFE, Video2X).

## What the fork changes

This is the one list of changes. `README.md`, `NOTICE.md` and `CREDITS.md` point here.

The stage table is the one the README carried until commit 771dfc1. It was put back on 2026-12-25 and
brought up to date: the count of short-drama skills is left out (the inventory above says 13 and names ten),
and the last four rows are new.

| Stage | Upstream | This fork |
|---|---|---|
| Story / script | AI Anime Series, Shuohao Skills | Jay's short-drama suite + screenwriting library |
| Characters | 6-line model sheet | SGFLIX character bible with identity locks + plates; poster-first Cannon test |
| Staging | MCP for Blender | Baku + Sculta + Blender, composition-only previz |
| Gate before generation | "stop and show the user" | Jay's continuity-log pre-generation gate (2026-12-16), previz approval required |
| Colour | style2paints (flagged all-rights-reserved) | style2paints — Jay's ruling 2026-12-25: usable, not paid work |
| Stills / video | Wan2.2, AniSora, ComfyUI defaults | PixVerse picks (GPT-image 2.5/2.6, Nano Banana 3, Seedream, Kling Image), Nano Banana Pro, Kling ECP/CPP, FLUX 3 where authorized, Codex drafts — plus the local 3090 lane (AniSora/Wan2.2/ComfyUI) |
| Voice | GPT-SoVITS | Caramel-2 first (standing default), GPT-SoVITS where a clone is the job |
| QC | self-check list | SGFLIX QC validate + visual-take QC + cross-family judge, Jay final |
| Music | ACE-Step 1.5 | YuE2 / Song Exploder lane where a song is the job, ACE-Step 1.5 for beds |
| Motion design from code | not in upstream | Cinetic Studio, added 2026-12-25 under Jay's model gate |
| Order of work | 9 steps, stops after steps 3, 4 and 5 | 13 steps, stops after steps 4, 5/6 and 8; step 6 is a hard gate |
| Spend | paid services need a yes per job | the same, plus: no generation, retry, upload, submission or spend without Jay's approval for that job |

Kept in substance from upstream: the goal paragraph, ground rules, the machine-check commands, timing in
frames, line and colour, voice/lips/music craft, sharpen/smooth order, the done-checklist core, the
troubleshooting table, the licence table and the hand-over. `NOTICE.md` has the longer list of carried
sections.

Removed from the skill:

- **Upstream section 4, "Commands per department"**, 187 of the upstream file's 412 lines. Its install and run
  commands are gone: `skills/jevmax-anime-studio/tool-notes.md` says where to find them. Some of its cautions
  and usage notes are kept, in the skill's §2 tables and in `tool-notes.md`.
- **The lane table by graphics-card size** (five lanes, from no card to 80 GB) and the note on which tools
  have no Mac install. The fork has a table of Jay's four machines instead, and keeps the memory notes that
  matter for the 24 GB card.
- **The "It will not" column of upstream's department table**, one limit per repo. The fork keeps the limit, in
  its own words, for style2paints, ControlNet, See-through, AniSora, Wan2.2 and RIFE only.
- **The model-sheet section.** The character bible replaces it; its six lines survive as the prompt block.
- **The script department.** AI Anime Series and Shuohao Skills are no longer routed to. The other 16 of
  upstream's 18 repos stay on the bench.

Moved on 2026-12-25, in the review pass: the troubleshooting table and the licence table left `SKILL.md` for
`troubleshooting.md` and `licences.md` in the skill folder. `continuity-log.md` (a form for the gate) and
`tool-notes.md` (limits, paid parts, links, frame commands) were added beside them. The reason is size: Claude
Code keeps the first 5,000 tokens of a skill after it compacts a long session, and it counts a token as four
characters (measured on Claude Code 2.1.337, 2026-12-25). The skill body is kept under that.

## Gaps named honestly

- No verified ComfyUI **anime** workflow on the 3090 box yet (ComfyUI itself is proven there via other work).
- The upstream skill's episodes 4–18 example prompts remain locked on senyo-labs.xyz — examples 1–3 only.
- The MacBook's dedicated anime-studio Claude thread is blocked on an expired `claude auth login` for
  user `muse_agent` (Jay's hand; credentials untouched).

Added in review, 2026-12-25 and 26:

- Jay's continuity-log template and fix-class list are not in this repo. The skill's `continuity-log.md` is
  a stand-in form built from the seven field names (eight rows: prop and wardrobe state are split).
- The skill asks for a cross-family judge. It does not say which model families count, or who the judge is.
- "Astra", in the Cinetic model gate, is not defined in this repo.
- Mika's bible block in `examples/01-first-shot.md` gives four of the six lock lines. Her eyes and her
  clothes below the apron are open.
- Under "Jay's rules" the skill now carries wording from the review, not from Jay: the gate's scope (steps 7 to
  9; bible plates, the poster test and the 2 second test come before it), and two sentences of the spend rule
  (name what a run uses; approval only from Jay in the session). Jay to confirm.
- No machine in the skill's table is Windows. Who runs the style2paints pass, and where, is not recorded.
- A fresh clone cannot rebuild the launch film. The working plates, the grain, the retimed score and the voice
  files are not in the repo, and several steps have no recorded command (`film/README.md`).

## Deployment state of the upstream skill, before the fork was installed (for reference)

Review note, 2026-12-25: `README.md` says the fork was installed over these copies later the same day. Its
wording at commit 6f8f051 named the two VM skill folders and the MacBook copy as holding the fork, with the
upstream file kept at the intake path. The installed copies were not re-checked in the review, so the lines
below are the earlier state.

- VM: byte-identical copies at `~/workspace/custom-skills/anime-studio/SKILL.md`,
  `~/.claude/skills/anime-studio/SKILL.md`, `~/workspace/anime-studio-intake/SKILL.md`
  (SHA-256 `fe155fe0…9ee6`).
- MacBook Pro: installed at `/Users/muse_agent/.claude/skills/anime-studio/SKILL.md`, hash-verified;
  dedicated project at `/Users/muse_agent/projects/anime-studio`.
- Grok bots (Creator Growth, Studio) briefed on the upstream skill and confirmed, 2026-12-25.

## Update 2026-12-25 (later the same night)

- Repo art added: `assets/banner.webp`, `assets/film.webp`, `assets/social-preview.png`, `assets/cards/` (6) — Mika from examples/01; one cards grid re-run for uniform drift; colour-card nit in CREDITS.md. (Since commit dcd5c8d the strip is `assets/film-strip.webp`; `assets/film.webp` is now the animated film.)
- **Cinetic Studio installed on this VM** (Jay's order): `~/.claude/skills/cinetic-studio/` and `~/workspace/custom-skills/cinetic-studio/`, 672K, from Leonxlnx/cinetic commit `3f7836b` (2026-12-19), MIT. Scripts scanned: URL parsing only, no outbound calls. Wired into the fork as the motion-design department under Jay's gate — **Anthropic models only (Opus 5.6 / Fable 5.2), max effort**.

## Update 2026-12-25 (the launch film, redone properly)

- v1 of the film (PIL compositor, silent) was rejected by Jay: "nowhere near" Cinetic's 60 s showcase, no audio. Owned: it had skipped the Cinetic workflow entirely.
- v2 built the Cinetic way: treatment first (`film/TREATMENT.md`), effects toolbox opened before storyboarding, score auditioned from the catalog (Monolithic by Nihilore won over Scott Buckley's Awakening for the counting rule), picture rendered by `stage.py` at 1920×1080/60, cut on the track's beat grid (`music_cut` landmarks), 12 placed cues verified by contact measurements, two-pass loudness −14.3 LUFS / −1.5 dBTP, tempo + review passes on the decoded export. Four takes: star placement fixed by measuring the actual frame (visual grounding), Beat 3 dead air fixed with a slow push, Beat 5 hold trimmed to a ~1.2 s clean ending.
- Score/effects are indexed in `film/audio/library.json` with credit forms; the two MP3s are gitignored (re-fetch from the credited sources).
- Added in review, 2026-12-26: v2 is not the film that ships. v3 and v4 (60 seconds) and a 30 second cut followed the same day; `CREDITS.md` describes them.
