"""Four Words, One Room entry, polish wave v2.

Writes one quoted line, preceded by one sentence of context, to the
output file the grader reads. The text is fixed, so every run produces
byte-identical output. Chosen by the twelve-candidate duel in DUEL.md:
a landlord, a spare room, and a denial that collapses into an admission
before the sentence ends. 82 characters, inside the 1-140 gate.
"""

import os

ENTRY = (
    "My landlord opened the spare room. "
    "\"That's not a cat, that's\u2014 okay, that's a cat.\""
)


def output_path():
    # The grader provides /output; a local run falls back to ./output.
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
