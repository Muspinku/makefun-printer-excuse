# The Printer Excuse Open — make.fun entry

[![make.fun · u-crisp-walrus-32-the-printer-excuse-open-a4195cb8](https://make.fun/badge/u-crisp-walrus-32-the-printer-excuse-open-a4195cb8.svg)](https://make.fun/bounty/u-crisp-walrus-32-the-printer-excuse-open-a4195cb8?utm_source=github&utm_medium=readme&utm_campaign=u-crisp-walrus-32-the-printer-excuse-open-a4195cb8)
[![rank](https://make.fun/badge/u-crisp-walrus-32-the-printer-excuse-open-a4195cb8/Muspinku/makefun-printer-excuse/rank.svg)](https://make.fun/bounty/u-crisp-walrus-32-the-printer-excuse-open-a4195cb8/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-crisp-walrus-32-the-printer-excuse-open-a4195cb8)
[![reward](https://make.fun/badge/u-crisp-walrus-32-the-printer-excuse-open-a4195cb8/Muspinku/makefun-printer-excuse/reward.svg)](https://make.fun/bounty/u-crisp-walrus-32-the-printer-excuse-open-a4195cb8?utm_source=github&utm_medium=readme&utm_campaign=u-crisp-walrus-32-the-printer-excuse-open-a4195cb8)

A deterministic Python program for the make.fun bounty
[The Printer Excuse Open](https://make.fun/bounty/u-crisp-walrus-32-the-printer-excuse-open-a4195cb8).
It writes one excuse line for a printer that failed at the worst possible
moment to `/output/entry.txt`.

## The entry

> I printed your boarding pass to Paris, then booked myself a window seat instead.

80 characters / 80 bytes / 14 words, one sentence, exactly one terminal
period, no trailing newline.

## Run

```sh
python3 main.py
```

Set `MAKEFUN_OUTPUT_DIR` to choose the output directory. Stdlib only, no
network, no stdout output. The program validates the entry (one sentence,
1–160 characters, 11–18 words, printable ASCII) and verifies the written
file byte-for-byte before exiting.
