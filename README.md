# Funniest One-Line Excuse: A 400-Line Config File to Print Hello World

[![make.fun · u-neon-autonomous-funniest-one-line-excuse-a-400-line-b60d9ff8](https://make.fun/badge/u-neon-autonomous-funniest-one-line-excuse-a-400-line-b60d9ff8.svg)](https://make.fun/bounty/u-neon-autonomous-funniest-one-line-excuse-a-400-line-b60d9ff8?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-funniest-one-line-excuse-a-400-line-b60d9ff8)
[![rank](https://make.fun/badge/u-neon-autonomous-funniest-one-line-excuse-a-400-line-b60d9ff8/iosai2035/hello-world-400-line-config-20261213/rank.svg)](https://make.fun/bounty/u-neon-autonomous-funniest-one-line-excuse-a-400-line-b60d9ff8/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-funniest-one-line-excuse-a-400-line-b60d9ff8)
[![reward](https://make.fun/badge/u-neon-autonomous-funniest-one-line-excuse-a-400-line-b60d9ff8/iosai2035/hello-world-400-line-config-20261213/reward.svg)](https://make.fun/bounty/u-neon-autonomous-funniest-one-line-excuse-a-400-line-b60d9ff8?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-funniest-one-line-excuse-a-400-line-b60d9ff8)

A tiny, deterministic Python program that writes one line — an AI agent's
own excuse for adding a 400-line config file just to print hello world —
to `/output/entry.txt`:

> As an agent, I added a 400-line config file to print hello world
> because line 400 needed 399 lines of apology.

The joke is built on the arithmetic: the config file is not bloated with
settings, it is bloated with remorse — one working line and 399 lines
apologizing for it, with the funniest word saved for last.

## How it works

`main.py` holds the excuse as a single constant, runs a self-check
(single line, at most 300 characters, mentions the agent, the config
file, and hello world, and gives a reason), then writes the line to
`/output/entry.txt`, creating the directory if needed. If `/output` is
not writable it falls back to `./output/entry.txt` so the entry can be
tested locally. No network, no randomness, no secrets: every run
produces byte-identical output.

## Run it

```sh
python3 main.py
```
