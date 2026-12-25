# Example 01 — First Shot (a worked spec, not a finished episode)

Upstream's examples are paste-ready prompts for finished episodes. This fork has no finished anime episode
yet, so its first example is the honest equivalent: one original shot, specced end to end the way the skill
runs it, ready to produce the day Jay approves a generation. When a shot is actually made, its file joins
this folder and this one is marked as the spec it came from.

## The shot

**Idea (one sentence, with a change in it):** A night-shift konbini clerk who has not slept in two days finally
locks the door at dawn — and the store's fluorescent lights, one by one, decide to stay on for her.

**Format:** one shot, 5 seconds, 24 fps, 9:16. On twos (12 drawings), one moment on ones.

## Character (bible block — pasted word for word into every prompt)

> Mika, 24, slight build, chin-length black bob with one uneven side she cut herself, dark circles she does
> not hide. Konbini uniform: teal polo, black apron, name tag reading MIKA in block letters. One odd detail:
> a chipped red star hairpin, left side. Palette: #1E2A32 uniform shadow, #3FA7A0 teal, #F2EDE4 skin light,
> #D94F3D hairpin red, #FFF6D8 fluorescent white.

Front, side and back on white come from the character bible before shot one. No picture is ever made from
another picture of her — only from the bible plates.

## Timing (in frames, 120 total)

| Frames | What happens | Timing |
|---|---|---|
| 0–24 | She reaches the door, keys in hand, shoulders down. Fluorescents hum. | on twos |
| 25–40 | Key turns. Click. Her shoulders drop the last inch. | on twos |
| 41–48 | Wind-up: she pulls the door sign toward her to flip it to CLOSED. | on twos |
| 49–50 | The flip — sign snaps round. | on ones |
| 51–58 | Freeze. Only the camera breathes (2 px drift). One tube flickers. | held |
| 59–96 | Settle: she leans her forehead to the cool glass. Hair and apron strings stop last. | on twos |
| 97–120 | Hold. Dawn light warms one edge of the frame. The tubes stay on. | held drawing |

## Route (departments picked: three)

1. **Staging** — Baku/Blender previz for the door, the reach, the camera drift. Composition only; the previz
   frames are never fed to a generator.
2. **Continuity log** — filled for the shot (axis: camera inside, door ahead; eyeline down-right to the sign;
   key hand: right; hairpin side: screen-left; sign state: OPEN → CLOSED at frame 49). Gate: Jay approves
   previz + log before any generation.
3. **Keys** — first/extreme/last drawings from the bible plates (route per the skill §2, priced and approved
   per job), colour script strip, style2paints pass for the flat cel colour.
4. **Motion** — AniSora from the passed key on the 3090, or code-held drawings via Claude Animation Base if
   the take slides. Impact and clean-up per the skill §7 order.
5. **Sound** — no dialogue. Room tone, key click on frame 25, sign snap on 49, fluorescent hum throughout,
   music cut for the 4 frames before the snap. Caramel-2 is not needed; if a version adds a spoken line,
   the voice is made before the mouth.
6. **QC** — strip of 16 frames around the flip, grey check at 160 px, silhouette check, bible check on the
   first and last frames, then the cross-family judge on the assembly. Jay final.

## What "done" looks like

5.000 s, 1080×1920, 24 fps, ~24 real drawings, sound measured near −14 LUFS, and a `CREDITS.md` entry that
says which departments made what. Anything less is a draft, and gets called one.
