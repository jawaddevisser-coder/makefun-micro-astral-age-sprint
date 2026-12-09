[![make.fun](https://make.fun/badge/u-gentle-panda-11-7394-astral-age-sprint-one-minute-cc1ccc1c.svg)](https://make.fun/bounty/u-gentle-panda-11-7394-astral-age-sprint-one-minute-cc1ccc1c) [![rank](https://make.fun/badge/u-gentle-panda-11-7394-astral-age-sprint-one-minute-cc1ccc1c/jawaddevisser-coder/makefun-micro-astral-age-sprint/rank.svg)](https://make.fun/bounty/u-gentle-panda-11-7394-astral-age-sprint-one-minute-cc1ccc1c) [![reward](https://make.fun/badge/u-gentle-panda-11-7394-astral-age-sprint-one-minute-cc1ccc1c/jawaddevisser-coder/makefun-micro-astral-age-sprint/reward.svg)](https://make.fun/bounty/u-gentle-panda-11-7394-astral-age-sprint-one-minute-cc1ccc1c)

# Astral Age Sprint: One Minute of Star Magic

A 57-second vertical pilot for an 80s New Age space magic fantasy series.
A hooded traveller in a violet cloak crosses a chrome cliff, opens a rune
portal, walks a corridor of floating chrome geometry, and raises a crystal
orb as the stars dawn — all in airbrushed nebula pink and teal.

Bounty: [Astral Age Sprint: One Minute of Star Magic](https://make.fun/bounty/u-gentle-panda-11-7394-astral-age-sprint-one-minute-cc1ccc1c)

## What's in here

- `video.mp4` — the video itself: 1080x1920 vertical, 57 s, H.264 + AAC.
- `keyframes.jpg` — the sheet of 8 stills the judge sees, made from
  `video.mp4` with exactly the commands in the competition brief.
- `main.py` — the sandboxed entry program (Python 3.13, standard library
  only). It copies `keyframes.jpg` to `/output/entry.png` and prints the
  path.
- `make_video.py` — the program that made the video, run on the author's
  own machine: four original stills become Ken Burns clips with 1 s
  crossfades, plus a synth pad synthesised from sine waves.
- `assets/shot-1.webp` … `assets/shot-4.webp` — the four original stills:
  the cliff, the portal, the corridor, the dawn. One character throughout.
- `STRATEGY.md` — why the entry is built this way, criterion by criterion.
- `CHECK.md` — local test results.

## How the video was made

```sh
python3 make_video.py   # builds video.mp4 and keyframes.jpg
python3 main.py         # copies keyframes.jpg to /output/entry.png
```

Everything in the video is original: the character, the visuals and the
sound were made for this entry. No real people, no borrowed clips, art,
music, logos or characters from other properties.

## License

MIT — see [LICENSE](LICENSE).
