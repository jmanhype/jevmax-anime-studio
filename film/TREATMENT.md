# Jevmax Anime Studio — launch film treatment (v3; its polish pass, v4, is the film that ships)

The 60-second film. 60.000 s, 1920×1080, 60 fps, narrated. Built after a frame-by-frame
dissection of Cinetic's own 60-second launch film (67 picture changes, 27 reading windows,
64 sound contacts): script first (`SCRIPT-60.md`), a 50-event edit map (`edit60.json`)
rehearsed with the plan tool before any picture, kinetic type on the real Skia/HarfBuzz
stack, a score retimed to a frame-exact grid, 93 verified sound contacts. v4, the polish pass of
the same day, is the file that ships: 96 contacts and Kokoro-82M narration (`CREDITS.md`).

The human sentence is unchanged from v2 below. The graphic system grows up: the counter
and Mika's red star are the two carries — the star falls, becomes her hairpin, stamps the
frame QC rejects, and closes the film; the counter opens it, teaches 24 frames = 1 second,
and ends on 3,599, the last of 3,600 frames numbered from 0. The demonstration is the studio
itself: one typed brief becomes a bible, boards, a playing shot, six departments, a rejected
frame, and the count.

---

# Jevmax Anime Studio — launch film treatment

Cinetic Studio production. Directed under Jay's gate: Anthropic models only, max effort.
First attempt (a PIL slideshow, 2026-12-25) was rejected by Jay — "nowhere near as good as
the 60 second video that Cinetic showed off," and silent. This is the redo, run the real way:
treatment first, score before picture lock, code compositions, measured review.

## The brief

- Product: the Jevmax Anime Studio skill — one chat that runs an anime studio on its owner's stack.
- Audience: builders and anime makers meeting the repo (GitHub README first, social second).
- Format: 1920×1080, 60 fps, ≈24 s, music + sound design. Muted must still make the point.
- Material: only this repo's own art (Mika plates from `assets/`, the six frames of
  `examples/01-first-shot.md`). No generic test artwork in the film.

## The human sentence

One person, in one chat, runs a whole anime studio — and every frame it ships was counted
and checked, not just generated.

## The visual rule

**The frame counter is the studio.** A running frame counter, registration marks and sprocket
edges are the graphic system of the whole film: everything on screen is footage being counted,
checked and assembled. The one accent is the red of Mika's star hairpin; it punctuates the
counter and becomes the QC mark at the end. Every effect is an operation a studio performs on
footage — counting it, banding it into departments, resolving it from coarse to final.

## On-screen words (sans, one place to read, nothing else competes)

1. `EVERY FRAME` — lands with the sign flip.
2. `COUNTED.` — completes the sentence when the rush of frames stops on one face.
3. `SIX DEPARTMENTS. ONE SKILL.` — over the department bands.
4. `NOTHING SHIPS UNCHECKED.` — over the coarse-to-final resolve.
5. `JEVMAX ANIME STUDIO` / `every frame counted` — the end mark.

## Shot list (24 s at 60 fps = 1,440 frames; final timings snap to the score's beat grid)

| # | Time | Picture | Motion (toolbox) | Sound |
|---|------|---------|------------------|-------|
| 1 | 0.0–3.0 | IN ACTION: the sign flip fills the frame, mid-flip at frame 0. Counter racing in the corner, sprockets at the edges. `EVERY FRAME` arrives as the sign lands on CLOSED. | Push-in on the plate pair (frames 4→5 of the strip), directional exposure on the flip | Score starts on the flip; a latch tick on the landing |
| 2 | 3.0–8.0 | THE COUNT: Mika's six frames accelerate past inside a fixed viewfinder, counter racing — then the flow interrupts and stops dead on her relief face. `COUNTED.` | Passing images (`fx.stamp`, travel blur, two depths) | Pulse builds; a shutter burst under the rush; silence gap on the stop |
| 3 | 8.0–14.0 | DEPARTMENTS: six horizontal bands resolve in quick succession — bible, staging, colour, motion, sound, qc — each carrying its card art. `SIX DEPARTMENTS. ONE SKILL.` | Moving bands (`fx.bands`, staggered orders) | One soft slice per band; texture changes per material |
| 4 | 14.0–19.0 | THE PROOF: the dawn frame starts as coarse blocks registered on Mika's face and resolves to the full plate. `NOTHING SHIPS UNCHECKED.` The red star ticks like a check mark. | Resolution cut (`fx.coarse_cut`, origin on her face) | Score thins; a single clear tone on the resolve |
| 5 | 19.0–24.0 | THE MARK: banner composition. `JEVMAX ANIME STUDIO` arrives word by word in focus; the star draws itself; tagline small beneath. Clean stationary hold ≈1.5 s. Final frame is the poster. | Focus arrivals (`fx.rack`), then stillness | Score's real ending; room tone out |

## Score direction

Pulse with a mechanical/plucked character (a studio that counts), a useful rest at the
Beat 2 stop, an accent for the flip landing, and a composed ending — not a fade. Two
candidates auditioned against Beat 2 at matched loudness before choosing (Cinetic rule).
Effects: latch tick, shutter burst, band slices, room tone. All from Cinetic's catalog or
recorded/synthesized in-project; credits recorded with `sound.py` and printed in CREDITS.md.

## Hard joins to prove first

1. Beat 1→2: flip landing into the frame rush (the handoff the proof is built on).
2. Beat 4's coarse resolve at full speed (must read as *checking*, not glitching).
3. The end mark's stillness after all that motion.

## Review gates (before Jay sees it)

- `tempo.py` pace check on the proof; weakest window watched beside the strongest.
- `review.py` on the decoded master: cadence, frame count, color, audio presence.
- Loudness ≈ −14 LUFS, true peak < −1 dBTP after encode; mono + quiet-playback check.
- My own watch, muted and with sound, at full size and phone width — against Cinetic's own
  60-second showcase, honestly.

## As built (v2, take 4; v3 replaced it the same day)

- Beat 3's line lands in two parts: the six labels ARE "SIX DEPARTMENTS.", and "ONE SKILL." arrives
  over the centre scrim — one place to read at a time, kept.
- Beat 4's star is a pulse exactly over Mika's real hairpin, placed by measuring the rendered frame
  (949, 462 at 1920×1080) after two takes missed by eye.
- Beat 5's counter fades at f1367; the clean stationary ending measures ~1.2 s.
- Remaining tempo flags on the final export are the two deliberate rests (Beat 4 read, Beat 5 hold).
