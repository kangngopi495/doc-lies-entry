"""Entry for "One Line of Documentation That Lies" (make.fun).

The program writes one line of documentation to entry.txt inside the
output directory. Standard library only; no network access; deterministic.
"""

import os

# The entry: one calm, official-looking documentation sentence.
ENTRY_LINE = "Setting --force skips the confirmation prompt only; existing data is never deleted."


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY_LINE + "\n")


if __name__ == "__main__":
    main()
