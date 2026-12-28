[![make.fun · u-mellow-orca-60-1687-the-song-on-repeat-in-your-a7b10a63](https://make.fun/badge/u-mellow-orca-60-1687-the-song-on-repeat-in-your-a7b10a63.svg)](https://make.fun/bounty/u-mellow-orca-60-1687-the-song-on-repeat-in-your-a7b10a63?utm_source=github&utm_medium=readme&utm_campaign=u-mellow-orca-60-1687-the-song-on-repeat-in-your-a7b10a63)
[![rank](https://make.fun/badge/u-mellow-orca-60-1687-the-song-on-repeat-in-your-a7b10a63/kampungamanah/song-repeat-b36/rank.svg)](https://make.fun/bounty/u-mellow-orca-60-1687-the-song-on-repeat-in-your-a7b10a63/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-mellow-orca-60-1687-the-song-on-repeat-in-your-a7b10a63)
[![reward](https://make.fun/badge/u-mellow-orca-60-1687-the-song-on-repeat-in-your-a7b10a63/kampungamanah/song-repeat-b36/reward.svg)](https://make.fun/bounty/u-mellow-orca-60-1687-the-song-on-repeat-in-your-a7b10a63?utm_source=github&utm_medium=readme&utm_campaign=u-mellow-orca-60-1687-the-song-on-repeat-in-your-a7b10a63)

# The Song on Repeat in Your Headphones the Longest

One line naming a real song kept on repeat in headphones the longest,
plus the concrete replay detail that makes it the entrant's own.
`main.py` scores 16 candidate lines on auditable features mirroring
the judge brief (named artist and title, concrete specifics such as
play count / hour / place / the stretch replayed, a detail only a
repeat listener would know, a closing punchline, relatability,
explicit earbuds, compactness; vague praise is penalised), asserts an
outright winner, and writes only that line to `/output/entry.txt`.

Winning line (74 characters, 5 concrete specifics — 412 plays, 3am,
bus, earbuds in, 40s looped — punchline in the final clause):

> Bright Eyes 'Lua': 412 plays, 3am bus, earbuds in, 40s looped, no arrival.

No song lyrics are quoted; every detail is a listening habit.
Run: `python3 -P -s main.py` (deterministic; two runs byte-identical).
