# Continuity log

The form for step 6 of `SKILL.md`: the pre-generation gate. One log per shot. No shot generation starts until
every shot has a filled log and Jay has approved the previz and the logs.

**What this form is, and is not.** Jay's own continuity template and fix-class list are not in this repo
(2026-12-25). This form is built only from the seven field names in the skill's ground rules, so the gate
has something to fill until that template is added. One name, prop/wardrobe state, is split into two rows,
so the form has eight. The one-line readings below are the ordinary film-continuity meanings of those
words, written during a review of this repo. They are not Jay's definitions. Where Jay's template says
otherwise, it wins, and it replaces this file when it arrives.

## How to fill it

- Copy the section "The form" into the folder you build the shot in, one file per shot. Leave this file as it
  is: the next shot starts from it.
- Write values, not adjectives: `sign: CLOSED face to the street`, not "sign looks right".
- Give every value its viewpoint: whose left, which face the lens sees, screen direction as the camera sees it.
- Read each value off the previz and the bible plates. If it cannot be read there, write `not readable` and
  say why. Do not guess.
- Before generation: fill the Logged column for every shot, then show Jay the previz and the logs together.
- After a take exists: open three frames of it, the first (f0), the middle and the last, and give each field
  a verdict per frame. `PASS`, or `FLAG` plus what differs from the logged value. A still does not show
  direction or speed: judge those on a strip of frames across the move (`SKILL.md` §8), and write that verdict
  in the field's row, with the strip's frame numbers. That strip holds 16 frames: for a longer move make more
  than one. The log counts frames at 24 fps, so hold a 16 fps take first (`SKILL.md` §4) and pull the strip from
  the held clip. What you cannot see is `not readable`, never `PASS`.
- Every `FLAG` names its fix. Until Jay's fix classes are here, say in plain words what must change and which
  step it sends you back to. A fix that needs a new generation is a retry: record the miss and ask Jay.

Pull the three frames. ffmpeg counts frames from 0, so a 120-frame take runs from 0 to 119:

```bash
ffmpeg -nostdin -y -i take.mp4 -vf "select='eq(n,0)+eq(n,60)+eq(n,119)'" -fps_mode vfr f_%d.png
```

It writes `f_1.png` (f0), `f_2.png` (mid) and `f_3.png` (last). Tested with ffmpeg 8.0.1 on 2026-12-25. On
ffmpeg older than 5.1 write `-vsync vfr` in place of `-fps_mode vfr`.

These numbers fit a 120-frame take. For another length, put the take's middle frame number and its last one
(the frame count minus 1) in place of 60 and 119. This prints the count:

```bash
ffprobe -v error -count_frames -select_streams v:0 -show_entries stream=nb_read_frames -of csv=p=0 take.mp4
```

## The fields

| Field | What to write |
|---|---|
| Axis | the line of action in the shot and the side of it the camera stands on, so screen direction holds across cuts |
| Eyeline | where the character looks, in screen terms, and at what. If the eyes are not in view, write the head direction instead |
| Vector + velocity | the direction of each movement across the screen, and how fast: the frames it takes from start to end |
| Action phase / hand | the part of the action the shot starts on and ends on (reach, contact, release, settle), and which hand does it |
| Prop state | each prop's state as a value that can be read in the frame, and the frame where it changes |
| Wardrobe state | each garment and the odd detail from the bible, with its side in the character's own terms |
| Camera contract | size, height, angle, and the one move the camera may make, with its amount |
| Bookend / insert function | what the shot does in the cut: opens or closes a sequence, or sits inside one, and what it must match on each side |

## The form

Shot: ____ · Length: ____ s, ____ frames at 24 fps · Previz file: ____ · Bible plates used: ____

| Field | Logged (before generation) | f0 | mid | last |
|---|---|---|---|---|
| Axis | | | | |
| Eyeline | | | | |
| Vector + velocity | | | | |
| Action phase / hand | | | | |
| Prop state | | | | |
| Wardrobe state | | | | |
| Camera contract | | | | |
| Bookend / insert function | | | | |

Previz approved by Jay: ____ (date, Jay's words) · Log approved by Jay: ____ (date, Jay's words)

These are stage approvals. One that does not name a spend is a zero-spend approval: every generation, retry,
upload, submission or spend still needs Jay's explicit approval for that job. Load the skill again before the
first generation: when a long session is compacted, Claude Code can drop a skill that was loaded early (its
docs, the skills page, read 2026-12-26).

Flags and fixes, after the take:

| Field | Frame | What differs | Fix, and the step it sends you back to |
|---|---|---|---|
| | | | |

A draft log for one shot, written from its spec before any previz, is in the fork's repo, not in this folder:
`examples/01-first-shot.md`.
