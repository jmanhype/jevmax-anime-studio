# Fork map — the inventory this fork was built from

Built 2026-12-25 from a live inventory of Jay's machines, skills, and chats (this VM's skill folders,
the Anime Studio deployment chat, and the Chief of Staff — Operations chat). This is the evidence under
the fork: what Jay already owns, stage by stage, against what the upstream skill promises.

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

## Gaps named honestly

- No verified ComfyUI **anime** workflow on the 3090 box yet (ComfyUI itself is proven there via other work).
- The upstream skill's episodes 4–18 example prompts remain locked on senyo-labs.xyz — examples 1–3 only.
- The MacBook's dedicated anime-studio Claude thread is blocked on an expired `claude auth login` for
  user `muse_agent` (Jay's hand; credentials untouched).

## Deployment state of the upstream skill (for reference)

- VM: byte-identical copies at `~/workspace/custom-skills/anime-studio/SKILL.md`,
  `~/.claude/skills/anime-studio/SKILL.md`, `~/workspace/anime-studio-intake/SKILL.md`
  (SHA-256 `fe155fe0…9ee6`).
- MacBook Pro: installed at `/Users/muse_agent/.claude/skills/anime-studio/SKILL.md`, hash-verified;
  dedicated project at `/Users/muse_agent/projects/anime-studio`.
- Grok bots (Creator Growth, Studio) briefed on the upstream skill and confirmed, 2026-12-25.

## Update 2026-12-25 (later the same night)

- Repo art added: `assets/banner.webp`, `assets/film.webp`, `assets/social-preview.png`, `assets/cards/` (6) — Mika from examples/01; one cards grid re-run for uniform drift; colour-card nit in CREDITS.md.
- **Cinetic Studio installed on this VM** (Jay's order): `~/.claude/skills/cinetic-studio/` and `~/workspace/custom-skills/cinetic-studio/`, 672K, from Leonxlnx/cinetic commit `3f7836b` (2026-12-19), MIT. Scripts scanned: URL parsing only, no outbound calls. Wired into the fork as the motion-design department under Jay's gate — **Anthropic models only (Opus 5.6 / Fable 5.2), max effort**.

## Update 2026-12-25 (the launch film, redone properly)

- v1 of the film (PIL compositor, silent) was rejected by Jay: "nowhere near" Cinetic's 60 s showcase, no audio. Owned: it had skipped the Cinetic workflow entirely.
- v2 built the Cinetic way: treatment first (`film/TREATMENT.md`), effects toolbox opened before storyboarding, score auditioned from the catalog (Monolithic by Nihilore won over Scott Buckley's Awakening for the counting rule), picture rendered by `stage.py` at 1920×1080/60, cut on the track's beat grid (`music_cut` landmarks), 12 placed cues verified by contact measurements, two-pass loudness −14.3 LUFS / −1.5 dBTP, tempo + review passes on the decoded export. Four takes: star placement fixed by measuring the actual frame (visual grounding), Beat 3 dead air fixed with a slow push, Beat 5 hold trimmed to a ~1.2 s clean ending.
- Score/effects are indexed in `film/audio/library.json` with credit forms; the two MP3s are gitignored (re-fetch from the credited sources).
