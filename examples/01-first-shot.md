# Example 01 — First Shot (a worked spec, not a finished episode)

Upstream's `examples/` folder holds three paste-ready prompts for new scenes, for the first three of its 18
episodes. The other 15 prompts are only on its website (upstream `README.md`, commit d8b6ca1, read 2026-12-26).
This fork has no finished anime episode yet, so its first example is the honest equivalent: one original shot,
specced end to end the way the skill runs it, ready to produce the day the open items at the end are settled and
Jay approves a generation. When a shot is actually made, its file joins this folder and this one is marked as the
spec it came from.

## The shot

**Idea (one sentence, with a change in it):** A night-shift konbini clerk who has not slept in two days finally
locks the door at dawn — and the store's fluorescent lights, one by one, decide to stay on for her.

**Format:** one shot, 5 seconds, 24 fps, 9:16. On twos (12 drawings a second), one moment on ones.

**Shot table** (one row, because it is one shot; this is the first stop to show Jay):

| Shot | Seconds | Size | Camera | What is new for the viewer |
|---|---|---|---|---|
| 1 | 5.0 | open: set at previz | inside the store, behind her, door ahead; still, but for a 2 px drift in the freeze | she locks up at last, and the lights stay on for her |

## Character (bible block — pasted word for word into every prompt)

> Mika, 24, slight build, chin-length black bob with one uneven side she cut herself, dark circles she does
> not hide. Konbini uniform: teal polo, black apron, name tag reading MIKA in block letters. One odd detail:
> a chipped red star hairpin, on her own left side. Palette: #1E2A32 uniform shadow, #3FA7A0 teal, #F2EDE4
> skin light, #D94F3D hairpin red, #FFF6D8 fluorescent white.

Front, side and back on white come from the character bible before shot one. No picture is ever chained from
another shot's picture of her; keys come only from the bible plates.

The block gives four of the skill's six lock lines. Her eyes, and her clothes below the apron, are not
written yet. The bible skill writes them; this spec does not make them up.

## Timing (in frames, 120 total)

Frames count from 1 here. ffmpeg counts from 0, so its `n` is the frame number minus 1.

| Frames | What happens | Timing |
|---|---|---|
| 1–24 | She reaches the door, keys in hand, shoulders down. Fluorescents hum. | on twos |
| 25–40 | Key turns. Click. Her shoulders drop the last inch. | on twos |
| 41–48 | Wind-up: she pulls the door sign toward her to flip it to CLOSED. | on twos |
| 49–50 | The flip — sign snaps round. | on ones |
| 51–58 | Freeze. Only the camera breathes (2 px drift). One tube flickers. | held |
| 59–96 | Settle: she leans her forehead to the cool glass. Hair and apron strings stop last. | on twos |
| 97–120 | Hold. Dawn light warms one edge of the frame. The tubes stay on. | held drawing |

## Route (Jay's gates all run; bench picks: style2paints, AniSora, Claude Animation Base)

1. **Staging** — Baku/Blender previz for the door, the reach, the camera drift. Composition only; the previz
   frames are never fed to a generator.
2. **Continuity log** — drafted for the shot, below. Gate: Jay approves previz + log before any shot
   generation.
3. **Keys** — first, extreme and last drawings in line only, from the bible plates (route per the skill §2,
   priced and approved per job).
4. **Colour** — colour script strip first. Stop: show Jay the strip before any motion. Then the flat cel
   colour, a style2paints pass in Jay's hand.
5. **Motion** — AniSora from the passed key on the 3090, or code-held drawings via Claude Animation Base if
   the take slides. The two do not give the same timing. AniSora writes 16 fps (its READMEs, read 2026-12-25;
   see the skill's `tool-notes.md`), so its take holds on threes (`fps=8,fps=24`), not on the twos of the
   table, and it cannot put the two-frame flip on frames 49–50. Only the code route keeps the table frame for
   frame. Impact and clean-up per the skill §7 order.
6. **Sound** — no dialogue. Room tone, key click on frame 25, sign snap on 49, fluorescent hum throughout,
   music cut for the 4 frames before the snap. Caramel-2 is not needed; if a version adds a spoken line,
   the voice is made before the mouth.
7. **Edit** — picture and sound into one MP4 with ffmpeg, loudness measured, length and size checked.
8. **QC** — strip of 16 frames around the flip, grey check at 160 px, silhouette check, bible check on the
   first and last frames, log verdicts from the first, middle and last frame, then the cross-family judge
   on the assembly. Jay final.

### The continuity log for this shot

Drafted from this spec, before any previz or bible plate exists. It does not pass the gate: once the previz is
made, each value is read again off the previz and the plates. The form and how to fill it:
`skills/jevmax-anime-studio/continuity-log.md`. The form's verdict columns are left out here: no take exists.

| Field | Logged (before generation) |
|---|---|
| Axis | camera inside the store, behind Mika, door ahead; it stays on that side for the whole shot |
| Eyeline | her eyes are not in view from behind, so head direction is logged: turned down and to screen-right, toward the sign |
| Vector + velocity | reach: away from the lens, toward the door, frames 1–24. Sign: pulled toward her in frames 41–48, flipped in frames 49–50. Lean: forward to the glass, frames 59–96. Camera: 2 px drift in frames 51–58 |
| Action phase / hand | starts on the reach, ends on the settle and the hold. Right hand: keys, and the turn of the lock |
| Prop state | keys in the right hand; the lock turns in frames 25–40, click on frame 25. Sign: the street reads OPEN until the flip at frame 49, then CLOSED. The lens is inside and sees the sign's other face |
| Wardrobe state | teal polo, black apron with its strings in view. Hairpin on her own left, which is screen-left from behind. The name tag is on her front and not in view |
| Camera contract | 9:16, still. One move only: the 2 px drift in frames 51–58. Size and height are set at previz |
| Bookend / insert function | a single shot: it opens on the reach and closes on the held drawing. No cut to match on either side |

## What "done" looks like

5.000 s, 1080×1920, 24 fps, about 47 real drawings (24 + 2 + 1 + 19 + 1 by the timing table), sound measured
near −14 LUFS, and a `CREDITS.md` entry that says which departments made what. Anything less is a draft, and
gets called one.

## Open before production

- Mika's bible: her eyes, and her clothes below the apron.
- The shot's size and camera height.
- Which hand flips the sign, and what the sign's inside face shows to a lens that is inside.
- Which side the hairpin is on. The bible block says her own left. Most of the repo art shows her own right.
- The motion route. Only the code route (Claude Animation Base) can keep the timing table and its 47 drawings.
  A 16 fps AniSora take on threes gives 40 at most (8 a second for 5 seconds) and cannot place the flip. If
  Jay picks it, the timing table and the count are rewritten first.
- The repo art differs from this spec in several places, listed in `CREDITS.md`. Do not use it as a bible
  plate.
