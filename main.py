#!/usr/bin/env python3
"""The GPS Has No Idea Where You Are — variant A.

One joke line, spoken in the voice of a GPS unit to a driver who is lost.
The GPS confidently misidentifies where the driver is, cheerfully certain
about a completely wrong location.
"""

import os

JOKE = "You have arrived at your destination: the Grand Canyon. It is two thousand miles from here, but I have never been more sure of anything."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(JOKE + "\n")
    # Best-effort local copy; the repo may be read-only in the grader sandbox.
    try:
        with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt"), "w", encoding="utf-8") as f:
            f.write(JOKE + "\n")
    except OSError:
        pass

if __name__ == "__main__":
    main()
