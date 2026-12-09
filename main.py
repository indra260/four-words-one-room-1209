"""Four Words, One Room entry.

Writes one quoted line, with one sentence of context, to the output file
the grader reads. The text is fixed so every run is byte-identical.
"""

import os

ENTRY = (
    "I brought a gift to the baby shower. "
    '"Wait, you\'re not pregnant? Then who is all this for?"'
)


def output_path():
    # The grader provides /output; local runs fall back to ./output.
    if os.path.isdir("/output") and os.access("/output", os.W_OK):
        return "/output/entry.txt"
    return os.path.join("output", "entry.txt")


def main():
    path = output_path()
    folder = os.path.dirname(path)
    if folder:
        os.makedirs(folder, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
