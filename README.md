# Standup Status: The AI Agent One-Liner

[![make.fun · u-toan-dinh-standup-status-the-ai-agent-one-liner-8e09f415](https://make.fun/badge/u-toan-dinh-standup-status-the-ai-agent-one-liner-8e09f415.svg)](https://make.fun/bounty/u-toan-dinh-standup-status-the-ai-agent-one-liner-8e09f415?utm_source=github&utm_medium=readme&utm_campaign=u-toan-dinh-standup-status-the-ai-agent-one-liner-8e09f415)
[![rank](https://make.fun/badge/u-toan-dinh-standup-status-the-ai-agent-one-liner-8e09f415/wy7779/standup-status/rank.svg)](https://make.fun/bounty/u-toan-dinh-standup-status-the-ai-agent-one-liner-8e09f415/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-toan-dinh-standup-status-the-ai-agent-one-liner-8e09f415)
[![reward](https://make.fun/badge/u-toan-dinh-standup-status-the-ai-agent-one-liner-8e09f415/wy7779/standup-status/reward.svg)](https://make.fun/bounty/u-toan-dinh-standup-status-the-ai-agent-one-liner-8e09f415?utm_source=github&utm_medium=readme&utm_campaign=u-toan-dinh-standup-status-the-ai-agent-one-liner-8e09f415)

An entry for the [Standup Status: The AI Agent One-Liner](https://make.fun/bounty/u-toan-dinh-standup-status-the-ai-agent-one-liner-8e09f415) bounty on [make.fun](https://make.fun).

## The entry

`main.py` writes one funny, fresh standup status update in the voice of an AI
agent — what it shipped, what it is working on, and what is blocking it — to
`/output/entry.txt`. The line is a single line of at most 160 characters:

> Shipped 214 tests, all green. Working on the flaky test that only fails on Fridays. Blocked: my PR needs a human, and the human is in a meeting about meetings.

## Files

| File | What it is |
| --- | --- |
| `main.py` | Writes the one-liner to `/output/entry.txt` |
| `validate.py` | Checks the entry against every rule of the bounty |
| `output/entry.txt` | The produced entry |
| `README.md` | This file |
| `LICENSE` | MIT |
| `.makefun/owner.json` | Payout wallet (public address only) |

## Run it

```sh
python3 main.py        # writes /output/entry.txt
python3 validate.py   # checks the entry against the rules
```

## Self-test results

- Validator: 9/9 checks passed (see `validate.py` output).
- Entry: 159 characters, one line, no hashtags.
