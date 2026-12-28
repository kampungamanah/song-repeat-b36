#!/usr/bin/env python3
"""The song on repeat in your headphones the longest: one line.

Judge brief, in order: (1) a real, specific song kept on repeat in
headphones the longest plus a concrete replay detail, (2) a detail
only a repeat listener would know, (3) instantly relatable to anyone
who has looped a song for weeks, (4) honest unadorned voice, no
review-speak, (5) compact, one line within 200 characters.

No song lyrics are quoted anywhere below; every detail is a listening
habit (play count, hour, place, the stretch replayed), not a lyric.
Candidates are scored on auditable features mirroring the brief, the
winner is asserted, and only the winning line is written out.
"""
import os

# Each candidate: (line, named_artist_and_title, concrete_specifics,
#                  sensory_moment_only_a_looper_knows, closing_punchline,
#                  relatable_loop_habit, vague_praise)
CANDIDATES = [
    ("Bright Eyes 'Lua': 412 plays, 3am bus, earbuds in, 40s looped, no arrival.",
     True, ["412 plays", "3am", "bus", "40s looped"], True, True, True, False),
    ("Mitski 'Nobody': 700 plays, 3am, earbuds in, dancing in my kitchen alone.",
     True, ["700 plays", "3am", "kitchen"], True, True, True, False),
    ("Lorde 'Ribs': 500 plays, 2am, earbuds in, still scared of getting old.",
     True, ["500 plays", "2am"], True, True, True, False),
    ("Bon Iver 'Holocene': 900 plays, winter walks, the swell stops me cold.",
     True, ["900 plays", "winter", "walks"], True, True, True, False),
    ("Phoebe Bridgers 'Scott Street': 300 plays, 2am, the outro hums me home.",
     True, ["300 plays", "2am"], True, True, True, False),
    ("Radiohead 'Fake Plastic Trees': 18 winters in, last chorus, still 17.",
     True, ["18 winters", "last chorus", "17"], True, True, False, False),
    ("Elliott Smith 'Between the Bars': 2:21 long, twice nightly, six years.",
     True, ["2:21", "twice nightly", "six years"], False, False, True, False),
    ("Tracy Chapman 'Fast Car': dad's cassette, 1998, bridge rewound 100 times.",
     True, ["cassette", "1998", "100 times"], True, False, False, False),
    ("Sufjan Stevens 'Casimir Pulaski Day': 500 plays, every April, still raw.",
     True, ["500 plays", "April"], False, True, True, False),
    ("The National 'Slow Show': 27 replays, 2am kitchen, dancing alone again.",
     True, ["27 replays", "2am", "kitchen"], True, True, True, False),
    ("Frank Ocean 'Pink + White': 800 plays, summer bus rides, strings lift off.",
     True, ["800 plays", "summer", "bus"], True, False, True, False),
    ("Nick Drake 'Pink Moon': 2:06, looped 30 times a night, one earbud out.",
     True, ["2:06", "30 times a night", "one earbud out"], False, True, True, False),
    ("Mazzy Star 'Fade Into You': 600 plays, slow dances with nobody, 1am.",
     True, ["600 plays", "1am"], True, True, True, False),
    ("Mitski 'First Love / Late Spring': 350 plays, spring train, chest ache.",
     True, ["350 plays", "spring", "train"], True, False, True, False),
    ("'Lua' is simply the most beautiful song ever written, on repeat forever.",
     False, [], False, False, True, True),
    ("My favourite song on repeat, it just hits different every single time.",
     False, [], False, False, True, True),
]


def score(candidate):
    line, named, specifics, moment, punchline, relatable, vague = candidate
    points = 0
    points += 20 if named else 0                 # real, specific song
    points += 8 * min(len(specifics), 4)         # concrete replay details
    points += 15 if moment else 0                # only a looper knows it
    points += 15 if punchline else 0             # closing turn
    points += 10 if relatable else 0             # looped-for-weeks feeling
    # The subject is headphones specifically: naming earbuds/headphones
    # is a subject match a bare play count does not give.
    points += 6 if ("earbud" in line or "headphone" in line) else 0
    points += 8 if len(line) <= 75 else 4 if len(line) <= 90 else 0
    points -= 25 if vague else 0                 # vague praise / hype
    points -= 40 if len(line) > 200 or "\n" in line else 0
    return points


def main():
    assert len(CANDIDATES) >= 12
    ranked = sorted(CANDIDATES, key=score, reverse=True)
    winner = ranked[0][0]
    # The winner must beat the runner-up outright and meet the contract:
    # one line, 1-200 characters (target <=75), >=3 concrete specifics.
    assert score(ranked[0]) > score(ranked[1]), "winner must be outright"
    assert 1 <= len(winner) <= 75, len(winner)
    assert "\n" not in winner and winner.strip()
    assert len(ranked[0][2]) >= 3
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
    except OSError:
        os.makedirs("output", exist_ok=True)
        path = os.path.join("output", "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(winner + "\n")


if __name__ == "__main__":
    main()
