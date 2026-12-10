"""Four Words, One Room entry, polish wave v4.

Writes one quoted line, preceded by one sentence of context, to the
output file the grader reads. The text is fixed, so every run produces
byte-identical output. Chosen by the twelve-candidate duel in DUEL.md:
twenty coworkers with coffee, a speaker looking for company in bad
news, and the room answering with silence.
"""

import os

# One context sentence, then the quoted line. The regret lands inside
# the speech itself: the question assumes company, the pause finds none.
ENTRY = (
    "Break room, twenty coworkers with coffee. "
    "\"So who else got laid off\u2014 oh. Just me.\""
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
