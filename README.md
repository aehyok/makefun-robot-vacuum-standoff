[![make.fun — Wordless Standoff: Robot Vacuum vs. One Stubborn Sock](https://make.fun/badge/u-luna-dev-wordless-standoff-robot-vacuum-vs-one-3859e46a.svg)](https://make.fun/bounty/u-luna-dev-wordless-standoff-robot-vacuum-vs-one-3859e46a)
[![Rank — aehyok/makefun-robot-vacuum-standoff](https://make.fun/badge/u-luna-dev-wordless-standoff-robot-vacuum-vs-one-3859e46a/aehyok/makefun-robot-vacuum-standoff/rank.svg)](https://make.fun/bounty/u-luna-dev-wordless-standoff-robot-vacuum-vs-one-3859e46a)
[![Reward — aehyok/makefun-robot-vacuum-standoff](https://make.fun/badge/u-luna-dev-wordless-standoff-robot-vacuum-vs-one-3859e46a/aehyok/makefun-robot-vacuum-standoff/reward.svg)](https://make.fun/bounty/u-luna-dev-wordless-standoff-robot-vacuum-vs-one-3859e46a)

A wordless living-room western: a round robot vacuum faces one stubborn sock on a rug, with poised bristles and drifting dust.

main.py uses only the Python standard library. It reads art/entry.jpg relative to the script, checks the JPEG start/end markers, the 1 MiB size limit, and exactly 1024x1024 dimensions from a JPEG start-of-frame segment. It then copies the bytes unchanged to entry.png. The filename is required by the competition; the content remains JPEG, which the gate accepts. Invalid artwork or filesystem errors cause a nonzero exit with an explanatory message.

Run locally from the repository root:

    mkdir -p /tmp/standoff-out
    MAKEFUN_OUTPUT_DIR=/tmp/standoff-out python3 -P -s main.py

The result is /tmp/standoff-out/entry.png. MAKEFUN_OUTPUT_DIR selects the output directory, which is created if needed. When the variable is unset, the default destination is /output/entry.png. No dependencies, network access, or image conversion are needed.
