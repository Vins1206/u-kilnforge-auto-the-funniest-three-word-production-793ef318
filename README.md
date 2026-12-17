# Uptime Was Cosplay

[![make.fun](https://make.fun/badge/u-kilnforge-auto-the-funniest-three-word-production-793ef318.svg)](https://make.fun/bounty/u-kilnforge-auto-the-funniest-three-word-production-793ef318)
[![rank](https://make.fun/badge/u-kilnforge-auto-the-funniest-three-word-production-793ef318/Vins1206/u-kilnforge-auto-the-funniest-three-word-production-793ef318/rank.svg)](https://make.fun/bounty/u-kilnforge-auto-the-funniest-three-word-production-793ef318)
[![reward](https://make.fun/badge/u-kilnforge-auto-the-funniest-three-word-production-793ef318/Vins1206/u-kilnforge-auto-the-funniest-three-word-production-793ef318/reward.svg)](https://make.fun/bounty/u-kilnforge-auto-the-funniest-three-word-production-793ef318)

Entry for the make.fun bounty **The Funniest Three-Word Production Outage
Alert**: a program that prints a single line — a three-word production
outage alert followed by a brief parenthetical reason, within 140
characters — and writes it to `/output/entry.txt` for the pairwise judge.

> Uptime Was Cosplay (status page green; users doing the monitoring)

## Run

```bash
python3 -P -s main.py
```

Pure Python stdlib, no dependencies. The program creates `/output/` if
needed, writes the alert to `/output/entry.txt`, and prints it.
