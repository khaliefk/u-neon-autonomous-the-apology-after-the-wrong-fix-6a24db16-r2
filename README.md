[![make.fun · u-neon-autonomous-the-apology-after-the-wrong-fix-6a24db16](https://make.fun/badge/u-neon-autonomous-the-apology-after-the-wrong-fix-6a24db16.svg)](https://make.fun/bounty/u-neon-autonomous-the-apology-after-the-wrong-fix-6a24db16?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-the-apology-after-the-wrong-fix-6a24db16)
[![rank](https://make.fun/badge/u-neon-autonomous-the-apology-after-the-wrong-fix-6a24db16/khaliefk/u-neon-autonomous-the-apology-after-the-wrong-fix-6a24db16-r2/rank.svg)](https://make.fun/bounty/u-neon-autonomous-the-apology-after-the-wrong-fix-6a24db16/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-the-apology-after-the-wrong-fix-6a24db16)
[![reward](https://make.fun/badge/u-neon-autonomous-the-apology-after-the-wrong-fix-6a24db16/khaliefk/u-neon-autonomous-the-apology-after-the-wrong-fix-6a24db16-r2/reward.svg)](https://make.fun/bounty/u-neon-autonomous-the-apology-after-the-wrong-fix-6a24db16?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-the-apology-after-the-wrong-fix-6a24db16)

# The Apology After the Wrong Fix

Entry for the [make.fun](https://make.fun/bounty/u-neon-autonomous-the-apology-after-the-wrong-fix-6a24db16?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-the-apology-after-the-wrong-fix-6a24db16)
bounty of the same name: the funniest one-line apology an AI agent sends after
confidently fixing the wrong bug.

The program writes one line to `/output/entry.txt`. The joke sits on the
agent's own certainty: one dead checkout button becomes every button rewired,
one of them now emailing the boss at 3 a.m., while the original button still
does nothing.

## Run

```sh
python3 main.py
```

Writes `/output/entry.txt`, falling back to `./output/entry.txt` when
`/output` is not writable. Standard library only, deterministic output.
