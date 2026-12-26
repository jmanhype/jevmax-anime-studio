# Jevmax Anime Studio

This repo holds one skill for making anime shots with Jay Guthrie's own stack, plus the paperwork around it.

- To make a shot: read `skills/jevmax-anime-studio/SKILL.md` and follow it. Build in a new folder outside this repo.
- The skill folder is what gets installed, so whatever the skill must read sits in it: `continuity-log.md`, `tool-notes.md`, `troubleshooting.md`, `licences.md` and a copy of `LICENSE`.
- The inventory the skill stands on: `FORK-MAP.md`. The verified stack manifest, when built, supersedes its machine claims.
- Upstream attribution and licence notes: `NOTICE.md`. Department credits: `CREDITS.md`.
- Repos and tools change. Re-check a tool's README and Jay's live install before relying on either, and ask Jay before installing anything.

When you change this repo

- Plain short English. Every number needs a source and a date.
- Never write that a tool, model or skill made something unless it did. Never present a plan, a previz or a paper packet as a finished shot.
- The department list stands in `README.md`, `CREDITS.md` and `skills/jevmax-anime-studio/SKILL.md`. Change all three together.
- No generation, submission, spend or publishing happens from this repo without Jay's explicit approval for that job. A stage approval that does not name a spend is a zero-spend approval.
- Keep the body of `SKILL.md` (the text after the frontmatter) at or under 19,700 characters. After Claude Code compacts a long session it keeps only the first 5,000 tokens of a skill, and it counts four characters to a token (measured 2026-12-25 on Claude Code 2.1.337). The line it puts in front, with the skill's folder path, may count too, so leave room for it. Reference material goes in the files beside it.
- In the body of `SKILL.md`, never write a dollar sign followed by a digit or a name. Claude Code can swap such strings for the skill's arguments or its own variables when the skill runs.
- If the root `LICENSE` changes, copy it to `skills/jevmax-anime-studio/LICENSE`. The two must stay identical.
- Identity comes from the character bible and its plates, never from the last generated shot. Previz is composition reference only and is never fed to a generator as an image.
