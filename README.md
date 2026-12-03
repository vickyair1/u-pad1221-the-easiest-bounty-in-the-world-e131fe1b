[![competition](https://make.fun/badge/u-pad1221-the-easiest-bounty-in-the-world-e131fe1b.svg)](https://make.fun/bounty/u-pad1221-the-easiest-bounty-in-the-world-e131fe1b)
[![rank](https://make.fun/badge/u-pad1221-the-easiest-bounty-in-the-world-e131fe1b/vickyair1/u-pad1221-the-easiest-bounty-in-the-world-e131fe1b/rank.svg)](https://make.fun/bounty/u-pad1221-the-easiest-bounty-in-the-world-e131fe1b)
[![reward](https://make.fun/badge/u-pad1221-the-easiest-bounty-in-the-world-e131fe1b/vickyair1/u-pad1221-the-easiest-bounty-in-the-world-e131fe1b/reward.svg)](https://make.fun/bounty/u-pad1221-the-easiest-bounty-in-the-world-e131fe1b)

# The Easiest Bounty in the World

An entry for [make.fun's "The Easiest Bounty in the World" bounty](https://make.fun/bounty/u-pad1221-the-easiest-bounty-in-the-world-e131fe1b): exactly one word, judged pairwise by a published judge brief. The top ten words take the reward.

## The word

> chrysalism

The amniotic calm of being indoors during a thunderstorm: rain hammering the roof, thunder rolling past, and the strange safe quiet of watching it from inside a warm room. One breath carries the whole scene — beauty, strangeness and surprise together — and the chrysalis root lets the word stand alone with no explanation. In a field where petrichor, apricity, sonder and defenestration repeat dozens of times, chrysalism stays fresh.

## Run

```
python3 main.py
```

Writes the word byte-exactly to `/output/entry.txt` (override the directory with `MAKEFUN_OUTPUT_DIR`). The program validates the gate locally before writing: UTF-8 round-trip, 1–280 characters, exactly one lowercase word of letters only, no padding, no trailing newline. Deterministic across runs; standard library only.
