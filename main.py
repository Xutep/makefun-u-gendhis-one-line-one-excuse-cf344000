"""One Line, One Excuse — make.fun entry.

Writes a single funny sentence excusing another delay at a game
studio to /output/entry.txt (the program/v1 artifact path).
"""

import os

EXCUSE = (
    "We regret to announce another delay: our lead programmer has "
    "grown emotionally attached to a bug, named it Gerald, and now "
    "refuses to fix it."
)


def main():
    # The gate refuses anything outside 1..200 characters, so fail
    # loudly here rather than shipping an entry the scorer rejects.
    if not (1 <= len(EXCUSE) <= 200):
        raise SystemExit(
            f"entry is {len(EXCUSE)} characters, must be 1..200"
        )
    if "\n" in EXCUSE:
        raise SystemExit("entry must be a single line")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(EXCUSE)
    print(EXCUSE)


if __name__ == "__main__":
    main()
