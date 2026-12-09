# Strategy — Astral Age Sprint: One Minute of Star Magic

## What the judge actually sees

The judge never watches the video. It sees one image: a sheet of 8 stills
taken from the video at equal spacing, 4 across and 2 down. Everything in
this entry is designed for that sheet, in the judge's own order of criteria:

1. **Mood first.** Every still is soaked in the 80s New Age space magic
   palette: pink/teal nebulae, gold sigils, chrome, crystals, airbrush
   light. There is no frame in the video that is not on-theme, so no still
   can land off-mood.
2. **Characters and visuals.** One original character carries the whole
   pilot: a hooded traveller in a violet cloak with silver trim, face
   hidden, holding a crystal orb. The same cloak, the same orb, the same
   silhouette in shots 1, 2, 3 and 4 — the judge can tell it is one
   designed character, not four unrelated pictures. Nothing is borrowed:
   no real person, no existing character, logo or artwork.
3. **The opening grabs.** Still 1 (3.6 s in) is the traveller on a chrome
   cliff under a nebula sky with a ringed planet — the strongest image in
   the set, up front, no title card, no fade-in, no blank frame.
4. **The runtime is used.** Four genuinely different shots, each 15 s
   with a slow Ken Burns push/pull so the frame is always moving: the
   cliff, the rune portal, the chrome corridor, the orb raised at the
   dawn of stars. The traveller leaves the cliff, opens a portal, walks
   the corridor, and returns to the cliff holding the orb high — a small
   arc with a beginning, a middle and a return, and the character is
   remembered by the last still.
5. **Clean and postable.** All four source stills are 1152x2048 vertical
   art, scaled to 1080x1920, no text anywhere on screen, no watermark,
   no placeholder, no debug overlay. The sheet is built with exactly the
   brief's ffmpeg commands, so it is a true sample of the video.

## How the video is made

- Four original stills (`assets/shot-1.webp` … `shot-4.webp`), generated
  for this entry, one consistent character across all four.
- `make_video.py` (run on the author's own machine) turns them into a
  57 s vertical video: slow zoom in/out per shot, 1 s crossfades, H.264
  at 1080x1920, 30 fps. Audio is an original synth pad synthesised from
  five sine voices (A-major wash, tremolo, echo, fades) — no samples, no
  borrowed music.
- `keyframes.jpg` is produced by the brief's exact ffprobe/ffmpeg/awk
  commands, then `main.py` copies it to `/output/entry.png` in the
  sandbox (standard library only, no network).

## Why 57 seconds, not 90

The brief allows 30–90 s. Four 15 s shots with 1 s crossfades give 57 s:
long enough for four distinct shots and a visible arc, short enough that
no shot overstays and the sheet's 8 stills never repeat the same framing.
A longer video would only dilute the stills with more of the same shots.

## Risks and mitigations

- **Sheet over the 1 MiB gate:** checked — keyframes.jpg is well under
  1 MiB at `-q:v 3`; if it ever crossed, the brief's own `-q:v 8` fallback
  applies.
- **Stills that are not real frames:** every still is a frame of a shot
  that plays for 15 s, sampled mid-shot by the brief's formula; nothing
  is placed at a sampling time to game the judge.
- **House videos:** four fixed house sheets anchor the field weak to
  strong; this entry competes on mood density and character consistency,
  the two criteria the judge weighs most.
