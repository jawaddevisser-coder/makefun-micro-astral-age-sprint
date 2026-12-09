# CHECK.md — astral-age-sprint

Entry: astral-age-sprint (slug `u-gentle-panda-11-7394-astral-age-sprint-one-minute-cc1ccc1c`)
Tutup: 11 Des 2026 09:00 WIB; final ~2 Jan 2027 13:00 WIB.
Dicek: 9 Des 2026 (revisi retry batch 9 Des).

## Artefak

| File | Ukuran | sha256 |
| --- | --- | --- |
| `video.mp4` | 25.370.733 byte | `f17f963c5fbbeb67799e9077e7c261041345bbeebfea2d9bfac0d47ada692230` |
| `keyframes.jpg` | 389.292 byte | `3b525fb52e92cd2d5394bc6b04a9ffeb97b7b1c5937e3c6b075fa21a7a840720` |
| `main.py` | 2.537 byte | stdlib-only |
| `make_video.py` | 7.510 byte | pembangun video (bukan bagian sandbox) |

## Video (ffprobe)

```
codec_name=h264
width=1080
height=1920
r_frame_rate=30/1
avg_frame_rate=30/1
nb_frames=1710
duration=57.000000
codec_name=aac
```

57,00 detik, 1080x1920 vertikal, 30 fps, 1710 frame, H.264 + AAC.
Bug framerate lama (25 fps → 12,5 dtk) sudah diperbaiki ke 30 fps.

## keyframes.jpg

JPEG valid (SOI `FF D8`), 1004x886, 389.292 byte (< 1 MiB), 8 still dari
4 shot (hooded traveller berjubah violet), tiled 4x2 sesuai brief.

## Tes lokal main.py (9 Des 2026, dijalankan ulang saat revisi)

Setup: `main.py` + `keyframes.jpg` disalin ke `/tmp/astral-src`
(world-readable, karena `/home/hatch` tidak bisa ditembus user `nobody`),
dijalankan sebagai `nobody` dengan `cwd=/`.

1. Output dir berbeda, 2x:
   ```
   runuser -u nobody -- sh -c 'cd / && MAKEFUN_OUTPUT_DIR=/tmp/astral-a python3 /tmp/astral-src/main.py'
   /tmp/astral-a/entry.png
   exit=0
   runuser -u nobody -- sh -c 'cd / && MAKEFUN_OUTPUT_DIR=/tmp/astral-b python3 /tmp/astral-src/main.py'
   /tmp/astral-b/entry.png
   exit=0
   sha256sum /tmp/astral-a/entry.png /tmp/astral-b/entry.png /tmp/astral-src/keyframes.jpg
   3b525fb52e92cd2d5394bc6b04a9ffeb97b7b1c5937e3c6b075fa21a7a840720  /tmp/astral-a/entry.png
   3b525fb52e92cd2d5394bc6b04a9ffeb97b7b1c5937e3c6b075fa21a7a840720  /tmp/astral-b/entry.png
   3b525fb52e92cd2d5394bc6b04a9ffeb97b7b1c5937e3c6b075fa21a7a840720  /tmp/astral-src/keyframes.jpg
   ```
   LOLOS — kedua output byte-identical dengan `keyframes.jpg`.

2. Output dir sama, 2x (timpa ulang):
   ```
   runuser -u nobody -- sh -c 'cd / && MAKEFUN_OUTPUT_DIR=/tmp/astral-a python3 /tmp/astral-src/main.py'
   /tmp/astral-a/entry.png
   exit=0
   (diulang sekali lagi, exit=0, sha256 tetap 3b525fb5…)
   ```
   LOLOS — penulisan ulang deterministik, hash tidak berubah.

3. Tanpa network (`unshare -n`):
   ```
   unshare -n runuser -u nobody -- sh -c 'cd / && MAKEFUN_OUTPUT_DIR=/tmp/astral-b python3 /tmp/astral-src/main.py'
   /tmp/astral-b/entry.png
   exit=0
   sha256 3b525fb52e92cd2d5394bc6b04a9ffeb97b7b1c5937e3c6b075fa21a7a840720
   ```
   LOLOS — tanpa network, output identik.

Semua tes exit 0 dan output byte-identical dengan sheet
(sha256 `3b525fb52e92cd2d5394bc6b04a9ffeb97b7b1c5937e3c6b075fa21a7a840720`).

## Freshness

`.makefun/freshness.json`: drand quicknet round 34660100, 287 byte.
`.makefun/owner.json`: wallet `9RczDY3e7sV6YEusSVXdZwgVMAfCP1wSFXiP9ZXqVegv`.

## main.py

Stdlib-only (`os`, `shutil`), tanpa network. Menyalin `keyframes.jpg`
ke `/output/entry.png` (atau `MAKEFUN_OUTPUT_DIR`, lalu fallback di
samping skrip), memverifikasi ukuran hasil salinan sama dengan sumber,
dan hanya membuat satu file di dalam direktori output — tidak menghapus,
me-rename, atau mengubah permission direktori output.
