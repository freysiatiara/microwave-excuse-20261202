"""The Microwave's Best Excuse — make.fun bounty entry.

Writes one line to the output file: the funniest one-line excuse a microwave
gives when it stops heating food but keeps spinning.

Output path resolution (first one that applies):
  1. $ENTRY_OUTPUT
  2. $OUTPUT_DIR/entry.txt
  3. $MAKEFUN_OUTPUT_DIR/entry.txt
  4. /output/entry.txt
  5. entry.txt next to this script (fallback)

Standard library only. Plain open/write, chmod 0644 (never tempfile.mkstemp).
"""

import os

LINE = "The magnetron quit mid-shift, so I kept spinning to look busy."


def resolve_output_path():
    explicit = os.environ.get("ENTRY_OUTPUT")
    if explicit:
        return explicit
    for var in ("OUTPUT_DIR", "MAKEFUN_OUTPUT_DIR"):
        directory = os.environ.get(var)
        if directory:
            return os.path.join(directory, "entry.txt")
    if os.path.isdir("/output"):
        return "/output/entry.txt"
    return os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt")


def main():
    path = resolve_output_path()
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
