"""Four Words, One Room entry, polish wave v3.

Writes one quoted line, preceded by one sentence of context, to the
output file the grader reads. The text is fixed, so every run produces
byte-identical output. Chosen by the twelve-candidate duel in DUEL.md:
thirty people, lights on, the wrong person in the doorway, and the
speaker ordering everyone back down before the regret finishes landing.
"""

import os

ENTRY = (
    "Lights on, thirty of us jumped up. "
    "\"Surprise! ...You're not her. Everybody back down.\""
)


def output_path():
    # The grader provides /output; a local run falls back to ./output.
    if os.path.isdir("/output") and os.access("/output", os.W_OK):
        return "/output/entry.txt"
    return os.path.join("output", "entry.txt")


def main():
    # Gate guard: the sealed scorer accepts 1-140 characters of UTF-8.
    assert 1 <= len(ENTRY) <= 140, len(ENTRY)
    path = output_path()
    folder = os.path.dirname(path)
    if folder:
        os.makedirs(folder, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
