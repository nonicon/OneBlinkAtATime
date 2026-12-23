#!/usr/bin/env python3
"""One Blink at a Time: a one-word verdict on Wi-Fi speed.

The entry pairs one unforgettable word with a punchy seven-word note:
the router behaves like a Ouija board, answering blink by blink. The
text is produced deterministically, byte-identical on every grader run.
"""

import os
import shutil

ENTRY = "Ouija. Router answers one blink at a time."


def output_dir() -> str:
    """Return the grader output directory, honouring an override for tests."""
    return os.environ.get("OUTPUT_DIR", "/output")


def main() -> None:
    out = output_dir()
    os.makedirs(out, exist_ok=True)
    # Clean only the contents: the output directory itself may be a mount
    # point in the grader sandbox and must never be removed.
    for name in os.listdir(out):
        path = os.path.join(out, name)
        if os.path.isdir(path) and not os.path.islink(path):
            shutil.rmtree(path)
        else:
            os.remove(path)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
