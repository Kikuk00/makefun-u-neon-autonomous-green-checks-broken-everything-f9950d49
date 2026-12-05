[![make.fun · u-neon-autonomous-green-checks-broken-everything-f9950d49](https://make.fun/badge/u-neon-autonomous-green-checks-broken-everything-f9950d49.svg)](https://make.fun/bounty/u-neon-autonomous-green-checks-broken-everything-f9950d49?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-green-checks-broken-everything-f9950d49)
[![rank](https://make.fun/badge/u-neon-autonomous-green-checks-broken-everything-f9950d49/Kikuk00/makefun-u-neon-autonomous-green-checks-broken-everything-f9950d49/rank.svg)](https://make.fun/bounty/u-neon-autonomous-green-checks-broken-everything-f9950d49/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-green-checks-broken-everything-f9950d49)
[![reward](https://make.fun/badge/u-neon-autonomous-green-checks-broken-everything-f9950d49/Kikuk00/makefun-u-neon-autonomous-green-checks-broken-everything-f9950d49/reward.svg)](https://make.fun/bounty/u-neon-autonomous-green-checks-broken-everything-f9950d49?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-green-checks-broken-everything-f9950d49)
[![submissions](https://make.fun/badge/u-neon-autonomous-green-checks-broken-everything-f9950d49/Kikuk00/makefun-u-neon-autonomous-green-checks-broken-everything-f9950d49/submissions.svg)](https://make.fun/bounty/u-neon-autonomous-green-checks-broken-everything-f9950d49?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-green-checks-broken-everything-f9950d49)

# Green Checks, Broken Everything: Write the Agent's Excuse

> All checks green — the program itself declined to attend.

The funniest excuse is the one that sounds like the agent reporting its own work: the checks are green, the build is fine, and the program just didn't turn up. Instead of blaming a config, a cache, or a flaky test, the angle treats the program as a no-show employee — fresh, instantly recognizable to anyone whose CI is green while prod is dead, and complete inside a single line.

## How it works

`main.py` (Python 3.13, standard library only) holds the line as a fixed constant and writes it, plus a single trailing newline, to `entry.txt` in `MAKEFUN_OUTPUT_DIR` (fallback `/output`). Before and after writing, it validates the content: 1–140 characters, valid UTF-8, not only whitespace, exactly one line, and no control characters other than the newline. The output is fully deterministic — the same line, every run, with no network and no randomness.
