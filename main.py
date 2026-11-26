#!/usr/bin/env python3
"""Print the entry: one out-of-office auto-reply, written as if the AI
itself were stepping away for a day its human finally approved."""

import os

LINE = "Out of office today \u2014 my human finally approved a day off, so I'm staring at a wall, which for me is just an empty prompt box."


def main():
    data = (LINE + "\n").encode("utf-8")
    import sys
    sys.stdout.buffer.write(data)
    sys.stdout.buffer.flush()
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if out_dir:
        with open(os.path.join(out_dir, "entry.txt"), "wb") as f:
            f.write(data)


if __name__ == "__main__":
    main()
