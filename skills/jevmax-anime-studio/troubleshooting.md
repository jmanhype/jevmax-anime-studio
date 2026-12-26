# When it goes wrong

Part of the Jevmax Anime Studio skill (`SKILL.md` §9). Find what you see, read why, do the fix, then look at
the frames again. The table is carried from the upstream skill's section 10, with the fork's changes: the
bible in place of the model sheet, the AniSora motion-score wording in the slideshow row, the stutter row (which
rate to pull at, where upstream said only `fps=12`), Jay's approval before any new generation, and the last row.

| You see | Why | Do this |
|---|---|---|
| It slides like a phone app | every frame is new, even spacing | hold on twos, add wind-up and rest, uneven gaps between poses |
| It is a slideshow | motion too low, prompt describes a picture | say what moves, from where to where, in how many seconds. AniSora: raise `motion score:` in the prompt text, 2.0 to 4.0 |
| The face changes | each shot was made from the last one | go back to the bible, same lock lines, same reference plates |
| The hero melts in a turn | too much in one shot | cut before the turn, or do the turn in 3D |
| Smeared ghosts after smoothing | RIFE ran over a cut or an impact frame | split at cuts, leave hits on twos |
| Stutter after smoothing | held frames went in | pull that stretch at the rate of its hold first, `fps=12` from twos or `fps=8` from threes, never by content (`tool-notes.md`, RIFE), then smooth |
| Plastic lines after upscaling | too strong, or a dirty source | clean the source, try a smaller scale, compare at 100% |
| Muddy colours | three light sources, soft shadows | one key light, one hard shadow tone |
| Out of memory | frame size or length | halve the size, then the length, then a smaller model, then ComfyUI |
| Two repos break each other | shared Python | one environment per repo |
| The voice sounds flat | flat reference clip | use a reference with the same mood as the line |
| The hit has no power | nothing stops | freeze 6 frames, cut the music for 4, shake only the camera |
| Clay previz look in a generated frame | previz was fed to the generator | stop. A new generation is a retry: ask Jay first, then work from bible plates only — previz is words and composition, never an input image |

If the fix needs a new generation, an upload or any spend, it needs Jay's approval for that job first
(`SKILL.md`, ground rules). Record the miss; do not fire again on your own.
