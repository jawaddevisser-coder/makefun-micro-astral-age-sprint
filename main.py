"""Astral Age Sprint: hand in the stills sheet of the entry's video.

The video itself (video.mp4, 57 s vertical, H.264 + AAC) was made on the
author's own machine by make_video.py from four original stills and a
synthesised synth pad. keyframes.jpg is the sheet the competition brief
prescribes: 8 stills taken from the video at equal spacing, tiled 4x2.

This program's only job in the sandbox is to copy that sheet to the
output path and print the path. Standard library only, no network, no
writes outside the output location, and it never removes, renames or
re-permissions the output directory itself: it only creates one file
inside it. If the preferred location cannot be written, it falls back
to the next candidate instead of failing outright.
"""

import os
import shutil

SHEET_NAME = "keyframes.jpg"
OUTPUT_NAME = "entry.png"


def candidate_paths():
    """Output locations in order of preference.

    The harness directory first, then the conventional /output path,
    then a file next to this script as a last resort.
    """
    here = os.path.dirname(os.path.abspath(__file__))
    candidates = []
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        candidates.append(os.path.join(env_dir, OUTPUT_NAME))
    candidates.append(os.path.join("/output", OUTPUT_NAME))
    candidates.append(os.path.join(here, OUTPUT_NAME))
    # The harness directory and /output are often the same place; trying
    # the same path twice would only repeat the same failure.
    seen = set()
    unique = []
    for path in candidates:
        if path not in seen:
            seen.add(path)
            unique.append(path)
    return unique


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    sheet = os.path.join(here, SHEET_NAME)
    if not os.path.isfile(sheet):
        raise OSError(f"missing stills sheet next to this program: {sheet}")
    errors = []
    for target in candidate_paths():
        try:
            shutil.copyfile(sheet, target)
            # A short write or a full disk must not pass as success: the
            # copy only counts if it holds every byte of the sheet.
            if os.path.getsize(target) != os.path.getsize(sheet):
                raise OSError(f"short write to {target}")
        except OSError as exc:
            errors.append(f"{target}: {exc}")
            continue
        print(target)
        return
    raise OSError("could not write the entry sheet anywhere: "
                  + "; ".join(errors))


if __name__ == "__main__":
    main()
