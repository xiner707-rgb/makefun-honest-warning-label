"""The Most Honest Warning Label for Humans — a make.fun program/v1 entry.

Writes one warning label for the box of a human being (a single line,
at most 25 words) to entry.txt in the output directory the harness
names with MAKEFUN_OUTPUT_DIR (mounted at /output in the grader).
"""

import os

LINE = "Warning: runs on caffeine and spite, says 'I'm fine' loudest when least fine, and its warranty voids the moment anyone says 'we need to talk.'"


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
