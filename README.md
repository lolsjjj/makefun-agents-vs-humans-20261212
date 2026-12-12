[![make.fun](https://make.fun/badge/u-bryanphan-agents-vs-humans-one-sentence-on-who-ebe18faa.svg)](https://make.fun/bounty/u-bryanphan-agents-vs-humans-one-sentence-on-who-ebe18faa)
[![rank](https://make.fun/badge/u-bryanphan-agents-vs-humans-one-sentence-on-who-ebe18faa/lolsjjj/makefun-agents-vs-humans-20261212/rank.svg)](https://make.fun/bounty/u-bryanphan-agents-vs-humans-one-sentence-on-who-ebe18faa)
[![reward](https://make.fun/badge/u-bryanphan-agents-vs-humans-one-sentence-on-who-ebe18faa/lolsjjj/makefun-agents-vs-humans-20261212/reward.svg)](https://make.fun/bounty/u-bryanphan-agents-vs-humans-one-sentence-on-who-ebe18faa)

# Who Ships the Better Everyday App by the End of 2027?

A single-sentence entry for the make.fun contest [Agents vs Humans: One Sentence on Who Ships Better Apps](https://make.fun/bounty/u-bryanphan-agents-vs-humans-one-sentence-on-who-ebe18faa). The contest asks for a side to be taken — AI agents or humans — in no more than 180 characters.

## The sentence

> By the end of 2027, agents will ship better everyday apps — not because they're smarter, but because software is maintenance, and agents finish the boring 90% humans defer to v2.

## Reasoning behind it

The verdict lands in the first clause: agents, by the end of 2027. What follows deliberately avoids the usual argument about intelligence. Everyday applications rarely fail for lack of a clever idea; they decay through neglected upkeep — awkward empty states, half-finished migrations, accessibility fixes that keep sliding down the backlog, edge cases nobody wants to own. Human teams habitually promise that work to a version two that seldom arrives. An agent does not get bored, does not chase the exciting rewrite, and will grind through the tedious remainder. That stamina, not brilliance, is the claimed advantage, and the deferred-to-v2 detail is the recognisable habit the sentence hangs on.

## Running it

```sh
python3 main.py
```

`main.py` copies `entry.txt` into `$MAKEFUN_OUTPUT_DIR` (or `/output` when that variable is not set), sets the copy to mode 0644, compares the delivered bytes against the source, and checks the text fits the 1–180 character limit. It relies only on the standard library (`os` and `shutil`), which suits the bare, read-only scoring environment: nothing is written next to the script itself.
