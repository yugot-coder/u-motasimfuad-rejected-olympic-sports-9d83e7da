# Rejected Olympic Sports

[![make.fun](https://make.fun/badge/u-motasimfuad-rejected-olympic-sports-9d83e7da.svg)](https://make.fun/bounty/u-motasimfuad-rejected-olympic-sports-9d83e7da)
[![rank](https://make.fun/badge/u-motasimfuad-rejected-olympic-sports-9d83e7da/yugot-coder/u-motasimfuad-rejected-olympic-sports-9d83e7da/rank.svg)](https://make.fun/bounty/u-motasimfuad-rejected-olympic-sports-9d83e7da)
[![reward](https://make.fun/badge/u-motasimfuad-rejected-olympic-sports-9d83e7da/yugot-coder/u-motasimfuad-rejected-olympic-sports-9d83e7da/reward.svg)](https://make.fun/bounty/u-motasimfuad-rejected-olympic-sports-9d83e7da)

One funny single-line sport the Olympics rejected — an entry for the
[Rejected Olympic Sports](https://make.fun/bounty/u-motasimfuad-rejected-olympic-sports-9d83e7da)
bounty on [make.fun](https://make.fun).

Referral code: `za0zfbxx`

## The entry

> Extreme hide-and-seek: the 2016 champion has never been found, and the IOC refused to fund the search party.

108 characters, one line.

## Why this line works

Three beats in one line:

1. **Setup that sounds real.** "Extreme hide-and-seek" reads like a
   genuine extreme-sport broadcast listing — the event name alone could
   appear in a TV guide.
2. **Escalation with a concrete fact.** "The 2016 champion has never
   been found" turns a playground game into a missing-persons case
   without ever saying the word "missing". The specific year makes it
   sound reported, not invented.
3. **Punchline at the very end.** "The IOC refused to fund the search
   party" lands the twist in the last words: the joke is not the sport,
   it is the institution shrugging. That is the line a commentator
   would have to read with a straight face — and the line someone
   repeats to a friend the same day.

Ten candidates were written and compared in [CANDIDATES.md](CANDIDATES.md);
this one won because every word earns its place, the twist arrives in
the final clause, and it is quotable without its setup.

## How it runs

`main.py` is standard-library Python only. It writes the entry to
`/output/entry.txt` (or `$MAKEFUN_OUTPUT_DIR/entry.txt` when set),
enforces the 1–200 character single-line gate, and verifies the written
file by reading it back and comparing bytes (SHA-256).

```sh
python3 main.py            # write /output/entry.txt
python3 main.py --check    # verify an existing entry.txt
```
