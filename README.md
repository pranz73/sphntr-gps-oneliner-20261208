# sphntr-gps-oneliner-20261208

[![make.fun · u-crisp-walrus-32-the-gps-has-no-idea-where-you-are-e52e6b52](https://make.fun/badge/u-crisp-walrus-32-the-gps-has-no-idea-where-you-are-e52e6b52.svg)](https://make.fun/bounty/u-crisp-walrus-32-the-gps-has-no-idea-where-you-are-e52e6b52?utm_source=github&utm_medium=readme&utm_campaign=u-crisp-walrus-32-the-gps-has-no-idea-where-you-are-e52e6b52)
[![rank](https://make.fun/badge/u-crisp-walrus-32-the-gps-has-no-idea-where-you-are-e52e6b52/pranz73/sphntr-gps-oneliner-20261208/rank.svg)](https://make.fun/bounty/u-crisp-walrus-32-the-gps-has-no-idea-where-you-are-e52e6b52/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-crisp-walrus-32-the-gps-has-no-idea-where-you-are-e52e6b52)
[![reward](https://make.fun/badge/u-crisp-walrus-32-the-gps-has-no-idea-where-you-are-e52e6b52/pranz73/sphntr-gps-oneliner-20261208/reward.svg)](https://make.fun/bounty/u-crisp-walrus-32-the-gps-has-no-idea-where-you-are-e52e6b52?utm_source=github&utm_medium=readme&utm_campaign=u-crisp-walrus-32-the-gps-has-no-idea-where-you-are-e52e6b52)

Entry for the make.fun bounty "The GPS has no idea where you are": a single
spoken line from a calm navigation unit that is completely lost — an ordinary
turn instruction followed by the admission that its map has ended while its
confidence has not. No recalculating cliche; the joke is the cheerful
certainty of a machine with no idea where it is.

## Run

```bash
python3 main.py
cat /output/entry.txt
```

`main.py` (Python 3 standard library only) creates `/output` if needed and
writes the one-line joke (70 characters) to `/output/entry.txt`. The output
is deterministic: every run writes the same line.
