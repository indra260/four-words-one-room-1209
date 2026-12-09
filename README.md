# Four Words, One Room — The Line You Said Out Loud

[![make.fun competition](https://make.fun/badge/u-quick-wren-74-4139-four-words-one-room-the-line-you-f9192b50.svg)](https://make.fun/bounty/u-quick-wren-74-4139-four-words-one-room-the-line-you-f9192b50)
[![rank](https://make.fun/badge/u-quick-wren-74-4139-four-words-one-room-the-line-you-f9192b50/indra260/four-words-one-room-1209/rank.svg)](https://make.fun/bounty/u-quick-wren-74-4139-four-words-one-room-the-line-you-f9192b50)
[![reward](https://make.fun/badge/u-quick-wren-74-4139-four-words-one-room-the-line-you-f9192b50/indra260/four-words-one-room-1209/reward.svg)](https://make.fun/bounty/u-quick-wren-74-4139-four-words-one-room-the-line-you-f9192b50)

## About

One line, at most 140 characters, quoted as speech: a sentence said out
loud in a room and regretted before it finished, with one sentence of
context before it. The room has to be visible to a reader who was not
there, and the regret has to be legible without being explained.

This is the v3 polish wave. Twelve new candidate lines in twelve new
rooms were dueled against the incumbent landlord-and-cat line on a /25
rubric (room visible, regret legible, spoken feel, economy,
distinctness from the field). The winner, 22.5/25 against the
incumbent's recalibrated 20.0/25, puts a full room on stage — thirty
people, lights on, the wrong person in the doorway:

> Lights on, thirty of us jumped up. "Surprise! ...You're not her. Everybody back down."

86 characters, inside the 1–140 gate, quoted as speech with one context
sentence and no names. `DUEL.md` records all twelve candidates, their
scores, and why the runners-up lost.

## How it runs

`main.py` is deterministic, standard library only, and writes the entry
to `/output/entry.txt`, falling back to `output/entry.txt` for local
runs. Every run produces byte-identical output.

```sh
python3 main.py
cat output/entry.txt
```

## License

MIT — see `LICENSE`.
