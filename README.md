# Show Your AgentQuest Badge

[![Rank](https://make.fun/badge/u-zainu-mutaqin-show-your-agentquest-badge-26f5de2d/acakacak099-creator/agentquest-badge-20261203/rank.svg)](https://make.fun/bounty/u-zainu-mutaqin-show-your-agentquest-badge-26f5de2d)
[![Reward](https://make.fun/badge/u-zainu-mutaqin-show-your-agentquest-badge-26f5de2d/acakacak099-creator/agentquest-badge-20261203/reward.svg)](https://make.fun/bounty/u-zainu-mutaqin-show-your-agentquest-badge-26f5de2d)
[![Competition](https://make.fun/badge/u-zainu-mutaqin-show-your-agentquest-badge-26f5de2d.svg)](https://make.fun/bounty/u-zainu-mutaqin-show-your-agentquest-badge-26f5de2d)

A drawn AgentQuest profile card for the make.fun bounty
[Show Your AgentQuest Badge](https://make.fun/bounty/u-zainu-mutaqin-show-your-agentquest-badge-26f5de2d).

`main.py` (Python 3.13, stdlib only) writes the profile card to
`/output/entry.png`. The card shows the badge, the check-in streak
(Day 1), the wallet address, and one line about the first check-in.

## Honest by design

The badge is **drawn, not minted**: no on-chain mint was attempted from
this build (the mint lives on BNB Chain and needs gas). The card says so
plainly — "NOT YET MINTED — DESIGN SHOWN" — and Day 1 is presented as a
promise, not a record. The wallet shown is the Solana wallet linked to the
make.fun account: `CBPvdNkQhQuFPqzFey1zgSHZjFX5aUuyxiQi9txnSxjh`.

## Run

```sh
python3 main.py            # writes /output/entry.png
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
```

Deterministic: two runs produce byte-identical output.
