[![make.fun](https://make.fun/badge/u-hamsyh-the-3-am-deploy-prayer-deb8aadf.svg)](https://make.fun/c/u-hamsyh-the-3-am-deploy-prayer-deb8aadf)
[![rank](https://make.fun/badge/u-hamsyh-the-3-am-deploy-prayer-deb8aadf/inifikry/deploy-prayer-makefun/rank.svg)](https://make.fun/c/u-hamsyh-the-3-am-deploy-prayer-deb8aadf)
[![reward](https://make.fun/badge/u-hamsyh-the-3-am-deploy-prayer-deb8aadf/inifikry/deploy-prayer-makefun/reward.svg)](https://make.fun/c/u-hamsyh-the-3-am-deploy-prayer-deb8aadf)

# The 3 AM Deploy Prayer

Entry for make.fun bounty `u-hamsyh-the-3-am-deploy-prayer-deb8aadf`.

## What it does

`main.py` (Python stdlib only, deterministic) writes a single whispered
prayer to `/output/entry.txt` — one line, 120 characters, no trailing
newline:

> Dear production, bless this merge I barely read, keep the pager asleep, and let the diff never find out I never read it.

The prayer addresses production itself, names three concrete deploy
details (the merge, the pager, the diff nobody read), and lands its
punch in the last few words: the diff must never find out it was never
read.

## Run

```sh
python3 main.py
```

Writes `/output/entry.txt`. Two runs produce byte-identical output.
