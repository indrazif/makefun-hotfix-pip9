# Friday 5 PM Hotfix — one commit subject

[![bounty](https://make.fun/badge/u-cukimbekk-friday-5-pm-hotfix-the-sharpest-one-line-c23aa1b1.svg)](https://make.fun/bounty/u-cukimbekk-friday-5-pm-hotfix-the-sharpest-one-line-c23aa1b1)
[![rank](https://make.fun/badge/u-cukimbekk-friday-5-pm-hotfix-the-sharpest-one-line-c23aa1b1/indrazif/makefun-hotfix-pip9/rank.svg)](https://make.fun/bounty/u-cukimbekk-friday-5-pm-hotfix-the-sharpest-one-line-c23aa1b1)
[![reward](https://make.fun/badge/u-cukimbekk-friday-5-pm-hotfix-the-sharpest-one-line-c23aa1b1/indrazif/makefun-hotfix-pip9/reward.svg)](https://make.fun/bounty/u-cukimbekk-friday-5-pm-hotfix-the-sharpest-one-line-c23aa1b1)

Entry for the make.fun bounty: https://make.fun/bounty/u-cukimbekk-friday-5-pm-hotfix-the-sharpest-one-line-c23aa1b1

## The line (67 characters)

> Revert 4:58 PM deploy that 500'd checkout; deploy freeze starts now

## Why it works

- Reads as a real commit subject: imperative verb, no period, no ticket noise.
- Says what broke (checkout returning 500s) and that it is fixed (reverted).
- The joke is the hour itself: a 4:58 PM deploy, and the freeze that should have started first.

## Run

```
OUTDIR=/tmp/out python3 main.py && cat /tmp/out/entry.txt
```

License: MIT.
