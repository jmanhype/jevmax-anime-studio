# jevmax-anime-studio

Jay Guthrie's anime production skill — a fork of [seeconever/anime-studio](https://github.com/seeconever/anime-studio) (MIT), rewired onto the stack he actually owns.

## What the fork changes

The upstream skill is a good craft core wrapped around 18 third-party repos, most of which Jay doesn't run. The fork keeps the craft and swaps the departments:

| Stage | Upstream | This fork |
|---|---|---|
| Story / script | AI Anime Series, Shuohao Skills | Jay's short-drama suite (13 skills) + screenwriting library |
| Characters | 6-line model sheet | SGFLIX character bible with identity locks + plates; poster-first Cannon test |
| Staging | MCP for Blender | Baku + Sculta + Blender, composition-only previz |
| Gate before generation | "stop and show the user" | Jay's continuity-log pre-generation gate (2026-12-16), previz approval required |
| Colour | style2paints (flagged all-rights-reserved) | style2paints — Jay's ruling 2026-12-25: usable, not paid work |
| Stills / video | Wan2.2, AniSora, ComfyUI defaults | PixVerse picks (GPT-image 2.5/2.6, Nano Banana 3, Seedream, Kling Image), Nano Banana Pro, Kling ECP/CPP, FLUX 3 where authorized, Codex drafts — plus the local 3090 lane (AniSora/Wan2.2/ComfyUI) |
| Voice | GPT-SoVITS | Caramel-2 first (standing default), GPT-SoVITS where a clone is the job |
| QC | self-check list | SGFLIX QC validate + visual-take QC + cross-family judge, Jay final |

Kept verbatim in substance from upstream: ground rules, timing in frames (§4), line and colour (§5), voice/lips/music craft (§6), sharpen/smooth order (§7), the done-checklist core (§8), troubleshooting (§9), licence table (§10).

## Layout

- `SKILL.md` — the skill itself (Claude Code skill format).
- `NOTICE.md` — upstream attribution and licence notes.
- `FORK-MAP.md` — the inventory this fork was built from: Jay's tools/skills mapped to the upstream stages, with the gaps named.

## Status

First commit 2026-12-25; published the same night on Jay's order to [github.com/jmanhype/jevmax-anime-studio](https://github.com/jmanhype/jevmax-anime-studio) (public, `main`).
The skill file is not yet installed over the copies at `~/workspace/custom-skills/anime-studio/` or `~/.claude/skills/anime-studio/` — swapping the live skill for the fork is a separate, explicit step.
