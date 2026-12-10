#!/usr/bin/env python3
"""Wi-Fi Password Punchline Sprint entry.

Writes one single-line joke about Wi-Fi passwords to /output/entry.txt.
Bare invocation, no arguments, no input needed, fully deterministic.
The line is 115 characters, inside the 1-140 gate, with no trailing newline.
"""

import os

LINE = "Our Wi-Fi password is taped under the router, under a sticker that says 'never tape the password under the router.'"


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
