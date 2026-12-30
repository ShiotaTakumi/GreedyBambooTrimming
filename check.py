#!/usr/bin/env python3
"""Check the counterexamples of README.md exactly (Python 3.8 or later, standard library only).

Every day all stalks grow by their rates, and then Reduce-Max cuts a tallest stalk to height 0.
Heights are measured just after the stalks grow. The simulation uses integers only.

For each counterexample the program checks that
  1. a stalk reaches height 2, for the first time on the day given in README.md, when the slowest of
     the tallest stalks is cut;
  2. 2 divided by the sum of the rates is the fraction given in README.md;
  3. after the rates are increased very slightly, stalks with different rates never tie for the
     tallest before that day, and the ratio is still above the value given in README.md, whether the
     slowest or the fastest of the tallest stalks is cut.

For the 457 stalks that bound the approximation ratio, it checks that Reduce-Max reaches height 2, in the
same way, and that the schedule given in README.md never lets a stalk grow above height 1.

Usage: python3 check.py
The exit status is 0 when every check passes.
"""

import sys
from collections import deque
from fractions import Fraction as F
from math import gcd

FIVE = [F(2, 5), F(8, 55), F(16, 231), F(320, 4851), F(3200, 53361)]
SIX = [F(n, 10**9) for n in (400000000, 88888893, 83950623, 64870936, 61922258, 58973580)]
SIX_B = [F(n, 10**10) for n in (4000000000, 1066666667, 995561113, 633538893, 604743847, 294996999)]
SIX_C = [F(n, 10**10) for n in (4000000000, 1066666667, 995555556, 633535355, 604738451, 294994530)]
SIX_D = [F(n, 10**10) for n in (4000000000, 1066666668, 711111113, 677267145, 645026251, 490237144)]
SIX_E = [F(n, 10**10) for n in (4000000000, 1066666678, 711114119, 677252407, 645002699, 490213089)]

# Fast stalks, rate and number of the mob stalks, day on which height 2 is reached,
# 2 / (sum of the rates), and a lower bound on this ratio.
COUNTEREXAMPLES = [
    ([F(1, 2), F(3, 20), F(27, 200), F(1, 9)], F(1, 88), 8, 96, F(39600, 19543), F(2026, 1000)),
    (FIVE, F(1, 6178), 1072, 7454, F(7849149, 3587737), F(2187, 1000)),
    (FIVE, F(1, 20007), 3421, 24047, F(33891858, 15448645), F(2193, 1000)),
    (FIVE, F(1, 1000000), 170245, 1200111, F(1016400000, 462918509), F(2195, 1000)),
    (SIX, F(1, 1000000), 150959, 1179481, F(200000000, 90956529), F(2198, 1000)),
    (SIX_B, F(1, 1000000), 149936, 1180171, F(20000000000, 9094867519), F(2199, 1000)),
    (SIX_C, F(1, 10000000), 1498742, 11799998, F(20000000000, 9094232559), F(21991, 10000)),
    (SIX_D, F(1, 1000000), 149333, 1176676, F(20000000000, 9083638321), F(22017, 10000)),
    (SIX_E, F(1, 10000000), 1492778, 11765221, F(1250000000, 567689187), F(22019, 10000)),
]

SHIFT = F(1, 10**14)

# The 457 stalks for the approximation ratio: fast stalks, rate and number of the mob stalks, and day on
# which height 2 is reached. In the schedule, stalk 1 is cut on odd days, and EVEN_DAYS is repeated on even
# days: a digit is a fast stalk, and a dot is the mob stalk that has not been cut for the longest time.
SIX_F = [F(n, 10**8) for n in (50000000, 7500000, 5937500, 5690105, 4636382, 4482540)]
APPROXIMATION = (SIX_F, F(1, 3000), 451, 3456)
EVEN_DAYS = "4235...2463.52..4.326.5.423..6524.3..2654.32..65423...62453..2.64532...6"


def reduce_max(groups, days, cut_slowest):
    """Run Reduce-Max and return the largest height, the first day it occurs, and whether two stalks
    with different rates tied for the tallest before that day.

    groups is a list of (rate, number of stalks with this rate), from the fastest to the slowest.
    """
    scale = 1
    for rate, _ in groups:
        scale = scale * rate.denominator // gcd(scale, rate.denominator)
    rates = [int(rate * scale) for rate, _ in groups]
    # For each group, the days on which its stalks were last cut, from the tallest stalk on.
    last_cut = [deque([0] * number) for _, number in groups]
    order = list(range(len(groups)))
    if not cut_slowest:
        order.reverse()
    largest, largest_day, tied, tied_before = 0, 0, False, False
    for day in range(1, days + 1):
        top, chosen, tie = -1, None, False
        for g in order:
            height = (day - last_cut[g][0]) * rates[g]
            if height > top:
                top, chosen, tie = height, g, False
            elif height == top:
                chosen, tie = g, True
        if top > largest:
            largest, largest_day, tied_before = top, day, tied
        tied = tied or tie
        last_cut[chosen].popleft()
        last_cut[chosen].append(day)
    return F(largest, scale), largest_day, tied_before


def schedule_height(fast, mob_rate, mobs):
    """Return the largest height under the schedule, and whether the schedule repeats itself exactly."""
    rates = fast + [mob_rate] * mobs
    period = 2 * len(EVEN_DAYS) * mobs  # a multiple of the period of the schedule
    last_cut = [0] * len(rates)
    gaps = [0] * len(rates)
    next_mob, ages = 0, []
    for day in range(1, 2 * period + 1):
        symbol = "1" if day % 2 else EVEN_DAYS[(day // 2 - 1) % len(EVEN_DAYS)]
        if symbol == ".":
            stalk = len(fast) + next_mob
            next_mob = (next_mob + 1) % mobs
        else:
            stalk = int(symbol) - 1
        gaps[stalk] = max(gaps[stalk], day - last_cut[stalk])
        last_cut[stalk] = day
        if day % period == 0:
            ages.append((next_mob, [day - last for last in last_cut]))
    return max(gap * rate for gap, rate in zip(gaps, rates)), ages[0] == ages[1]


def main():
    ok = True
    for fast, mob_rate, mobs, day, ratio, bound in COUNTEREXAMPLES:
        print(f"{len(fast) + mobs} stalks")

        groups = [(rate, 1) for rate in fast] + [(mob_rate, mobs)]
        total = sum(rate * number for rate, number in groups)
        height, height_day, _ = reduce_max(groups, day, True)
        passed = height == 2 and height_day == day and 2 / total == ratio and ratio > bound
        ok = ok and passed
        print(f"  {'PASS' if passed else 'FAIL'}  height {height} on day {height_day}; "
              f"2 / ({total}) = {2 / total} = {float(2 / total):.6f}")

        shifted = [(rate + (SHIFT if i else 0), 1) for i, rate in enumerate(fast)]
        shifted.append((mob_rate + SHIFT / 10, mobs))
        total = sum(rate * number for rate, number in shifted)
        for cut_slowest in (True, False):
            height, height_day, tied = reduce_max(shifted, day, cut_slowest)
            passed = height_day == day and not tied and height / total > bound
            ok = ok and passed
            print(f"  {'PASS' if passed else 'FAIL'}  rates increased slightly, "
                  f"{'slowest' if cut_slowest else 'fastest'} first: no ties before day {height_day}, "
                  f"ratio {float(height / total):.6f}")
    fast, mob_rate, mobs, day = APPROXIMATION
    print(f"{len(fast) + mobs} stalks (approximation ratio)")
    height, height_day, _ = reduce_max([(rate, 1) for rate in fast] + [(mob_rate, mobs)], day, True)
    passed = height == 2 and height_day == day
    ok = ok and passed
    print(f"  {'PASS' if passed else 'FAIL'}  Reduce-Max: height {height} on day {height_day}")
    shifted = [(rate + (SHIFT if i else 0), 1) for i, rate in enumerate(fast)]
    shifted.append((mob_rate + SHIFT / 10, mobs))
    for cut_slowest in (True, False):
        height, height_day, tied = reduce_max(shifted, day, cut_slowest)
        passed = height == 2 and height_day == day and not tied
        ok = ok and passed
        print(f"  {'PASS' if passed else 'FAIL'}  rates increased slightly, "
              f"{'slowest' if cut_slowest else 'fastest'} first: no ties before day {height_day}, height {height}")
    height, repeats = schedule_height(fast, mob_rate, mobs)
    passed = height == 1 and repeats
    ok = ok and passed
    print(f"  {'PASS' if passed else 'FAIL'}  the schedule in README.md: height {height}")
    print("RESULT  " + ("every check passed" if ok else "some check failed"))
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
