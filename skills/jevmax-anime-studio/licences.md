# Licences in one look

Part of the Jevmax Anime Studio skill (`SKILL.md` §10). The table is carried from the upstream skill's
section 11, which was dated 2026-12-24. Each row was checked again against the repo's own LICENSE and README
on 2026-12-25.

| Licence | Repos | What it means for you |
|---|---|---|
| MIT | RIFE, Sakuga VFX, DirectorSKILL, Claude Animation Base, GPT-SoVITS, ACE-Step 1.5, three-vrm, Cinetic, this skill (upstream and fork) | use freely, keep the notice |
| Apache-2.0 | Shuohao Skills, HyperFrames, See-through, Wan2.2, AniSora (with added terms for fine-tuning: see Notes), ControlNet | use freely, keep the notice, list your changes |
| Apache-2.0, code only | style2paints | the app and its models stay "all rights reserved". Your coloured pictures are yours, also for paid work. **Jay's ruling 2026-12-25: in use here — this is not paid work** |
| GPL-3.0 | ComfyUI, MCP for Blender (GPL-3.0-or-later, from 2.4.0) | fine to use. If you ship their code inside your product, your code must be open too |
| AGPL-3.0 | Video2X | same, and it also counts when people use it over a network |
| Mixed | AI Anime Series | scripts MIT, everything else CC BY-NC 4.0: not for paid work without asking the author |

These are the licences of the code. Model files, base models and .vrm characters can have their own: check the model page. This is not legal advice.

Notes:

- **This skill.** `LICENSE` in this folder is the MIT text with both copyright lines: the fork's and the
  upstream skill's. Keep that file with any copy of the skill.
- **style2paints.** Its README says three things (lines 231 to 235, read 2026-12-25): the code is Apache-2.0;
  the authors keep all rights on the pretrained models and the binary releases; coloured results belong to
  the person who made them, for commercial and non-commercial use. The ruling is Jay's decision to use it
  for this work. This repo records no ruling for paid work. The tool's own terms do not ask that the work be
  unpaid.
- **AniSora.** Its LICENSE file is the Apache-2.0 text with a model licence agreement added at the end (lines
  203 to 213, read 2026-12-26). The added terms bind anyone who fine-tunes, retrains or builds on the model.
  Among them: lawful use and output, no illegal or infringing training data, the same terms passed on to
  everyone who uses the result, the notice and these terms kept on every copy, and you cover the company's
  losses if your work brings a claim. Its README and Hugging Face page say only Apache 2.0. Read those lines
  before you train anything on it, a LoRA included.
- **AI Anime Series and Shuohao Skills** were the upstream skill's script department. This fork replaced
  that department with Jay's own skills and does not route work to either. The rows stay so the table matches
  the credits.
- **Not in this table:** Jay's own tools and the hosted routes (PixVerse, Kling, FLUX 3, Nano Banana Pro,
  the Codex image tool). Their terms are the accounts' and programmes' own. Read them for the job at hand.
