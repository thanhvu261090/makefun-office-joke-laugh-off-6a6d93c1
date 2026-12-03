"""One-line office joke for the make.fun One-Line Office Joke Laugh-Off.

Writes the entry to entry.txt in MAKEFUN_OUTPUT_DIR (default /output)
and prints the same text to stdout. Standard library only, no network,
deterministic: every run writes the same single line.
"""

import os

JOKE = "Our printer has two moods: jammed, and out of toner \u2014 and both only happen five minutes before a deadline."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(JOKE)
    print(JOKE)


if __name__ == "__main__":
    main()
