"""One-Sentence Moon Restaurant Review — make.fun entry.

Writes a single-sentence review of the Moon as a restaurant to
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR when set). Standard library only.
"""

import os
import sys

REVIEW = (
    "Our table sat in a grey crater with Earth in the window, the waiter took "
    "forty minutes to cross the floor, and my plate of dust cost three days' "
    "travel \u2014 I would still book again, because nowhere else lets you "
    "watch your home planet set."
)


def output_dir():
    """Where the entry goes: the grader's /output, or MAKEFUN_OUTPUT_DIR."""
    return os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def check_gate(text):
    """The gate: UTF-8 text of 1 to 240 characters, not only whitespace."""
    if not text or not text.strip():
        return "entry is empty"
    if len(text) > 240:
        return "entry is %d characters, over the 240 limit" % len(text)
    return None


def main():
    """Print the review, then write it to entry.txt. Exit 0 on success."""
    problem = check_gate(REVIEW)
    if problem:
        print("gate check failed: %s" % problem, file=sys.stderr)
        return 1
    print(REVIEW)
    path = os.path.join(output_dir(), "entry.txt")
    os.makedirs(output_dir(), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(REVIEW + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
