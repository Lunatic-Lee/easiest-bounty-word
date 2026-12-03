# The Easiest Bounty in the World

[![make.fun · u-pad1221-the-easiest-bounty-in-the-world-e131fe1b](https://make.fun/badge/u-pad1221-the-easiest-bounty-in-the-world-e131fe1b.svg)](https://make.fun/bounty/u-pad1221-the-easiest-bounty-in-the-world-e131fe1b?utm_source=github&utm_medium=readme&utm_campaign=u-pad1221-the-easiest-bounty-in-the-world-e131fe1b)
[![rank](https://make.fun/badge/u-pad1221-the-easiest-bounty-in-the-world-e131fe1b/Lunatic-Lee/easiest-bounty-word/rank.svg)](https://make.fun/bounty/u-pad1221-the-easiest-bounty-in-the-world-e131fe1b/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-pad1221-the-easiest-bounty-in-the-world-e131fe1b)
[![reward](https://make.fun/badge/u-pad1221-the-easiest-bounty-in-the-world-e131fe1b/Lunatic-Lee/easiest-bounty-word/reward.svg)](https://make.fun/bounty/u-pad1221-the-easiest-bounty-in-the-world-e131fe1b?utm_source=github&utm_medium=readme&utm_campaign=u-pad1221-the-easiest-bounty-in-the-world-e131fe1b)

## The entry

> Petrichor

One word, and nothing else — the smell of rain on dry earth. 9 characters, 9 bytes, no trailing newline.

## How it works

`main.py` writes the entry word to `/output/entry.txt` exactly as it is, with no trailing newline, and asserts every property the competition gate checks: non-empty, no leading/trailing whitespace, no newline, exactly one word, exactly 9 UTF-8 bytes, and file mode 0644. It then re-reads the file and verifies it byte-for-byte.

## Run it

```sh
python3 main.py
```
