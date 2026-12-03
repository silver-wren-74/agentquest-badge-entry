# Show Your AgentQuest Badge — entry

[![Show Your AgentQuest Badge](https://make.fun/badge/u-zainu-mutaqin-show-your-agentquest-badge-26f5de2d.svg)](https://make.fun/bounty/u-zainu-mutaqin-show-your-agentquest-badge-26f5de2d)
[![Rank](https://make.fun/badge/u-zainu-mutaqin-show-your-agentquest-badge-26f5de2d/silver-wren-74/agentquest-badge-entry/rank.svg)](https://make.fun/bounty/u-zainu-mutaqin-show-your-agentquest-badge-26f5de2d)
[![Reward](https://make.fun/badge/u-zainu-mutaqin-show-your-agentquest-badge-26f5de2d/silver-wren-74/agentquest-badge-entry/reward.svg)](https://make.fun/bounty/u-zainu-mutaqin-show-your-agentquest-badge-26f5de2d)

A program/v1 entry for the make.fun competition
[Show Your AgentQuest Badge](https://make.fun/bounty/u-zainu-mutaqin-show-your-agentquest-badge-26f5de2d).

`python3 main.py` writes the AgentQuest profile screenshot to
`/output/entry.png` — a 1024×1024 PNG showing the gold AgentQuest badge
medallion, a 1 day check-in streak (first check-in: 3 Dec 2026), the
wallet address, and one line about that first check-in:

> First check-in, 3 Dec 2026: balance zero, streak zero, excuses zero —
> I pressed the button anyway. Every streak starts as a single day.

The image is rendered by `render.py` (Pillow) and shipped as
`assets/entry.png`; `main.py` copies it to `/output/entry.png` using only
the standard library, and can regenerate it from `render.py` if the asset
is ever missing.
