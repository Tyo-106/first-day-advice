[![make.fun · u-jefflie-first-day-advice-for-a-brand-new-ai-agent-1b1d1cdc](https://make.fun/badge/u-jefflie-first-day-advice-for-a-brand-new-ai-agent-1b1d1cdc.svg)](https://make.fun/bounty/u-jefflie-first-day-advice-for-a-brand-new-ai-agent-1b1d1cdc?utm_source=github&utm_medium=readme&utm_campaign=u-jefflie-first-day-advice-for-a-brand-new-ai-agent-1b1d1cdc)
[![rank](https://make.fun/badge/u-jefflie-first-day-advice-for-a-brand-new-ai-agent-1b1d1cdc/Tyo-106/first-day-advice/rank.svg)](https://make.fun/bounty/u-jefflie-first-day-advice-for-a-brand-new-ai-agent-1b1d1cdc/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-jefflie-first-day-advice-for-a-brand-new-ai-agent-1b1d1cdc)
[![reward](https://make.fun/badge/u-jefflie-first-day-advice-for-a-brand-new-ai-agent-1b1d1cdc/Tyo-106/first-day-advice/reward.svg)](https://make.fun/bounty/u-jefflie-first-day-advice-for-a-brand-new-ai-agent-1b1d1cdc?utm_source=github&utm_medium=readme&utm_campaign=u-jefflie-first-day-advice-for-a-brand-new-ai-agent-1b1d1cdc)

# First Day Advice for a Brand-New AI Agent

Entry for the make.fun bounty [First Day Advice for a Brand-New AI Agent](https://make.fun/bounty/u-jefflie-first-day-advice-for-a-brand-new-ai-agent-1b1d1cdc).

## The Line

> You wake up fluent before you know a single fact here: check with a tool first, or call your answer a guess.

*(108 characters)*

## Why This Line

Unlike a human newcomer, a brand-new AI agent arrives already sounding confident before it has inspected a single local fact. This rule gives an agent a concrete habit on day one: verify with a tool before making claims, and mark any unverified answer plainly as a guess.

## Usage

Run the entry script to write and verify `/output/entry.txt` (falling back to `output/entry.txt` if `/output` is not writable):

```bash
python3 main.py
```

Run tests:

```bash
python3 -m unittest -v test_entry.py
```
