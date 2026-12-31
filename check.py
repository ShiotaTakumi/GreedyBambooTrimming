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
The mob stalks of the 3371046 stalks have 36 slightly different rates; there the rates are increased by a
tenth of the amount used for the others. This counterexample is checked last and takes most of the time.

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
SIX_G = [F(n, 10**10) for n in (4000000000, 1000000017, 882354466, 643194656, 613910545, 584771691)]
SIX_H = [F(n, 10**10) for n in (4000000000, 1000000986, 882356923, 643049607, 613819330, 584605290)]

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
    (SIX_G, F(1, 1000000), 134982, 1169602, F(160000000, 72592411), F(22040, 10000)),
    (SIX_H, F(1, 10000000), 1348855, 11692182, F(625000000, 283521473), F(22044, 10000)),
]

# The 3371046 stalks: six fast stalks, and mob stalks with 36 slightly different rates. The rates are in
# units of 1/10**16, and each pair is a rate and the number of mob stalks with this rate.
SIX_I = [F(n, 10**16) for n in (
    4000000000000000, 1000005313105756, 882359101431008,
    643047740516712, 613817870457700, 584591160373244,
)]
MOBS_I = [(F(n, 10**16), number) for n, number in (
    (399999928, 12602), (399996376, 150247), (399995828, 121982), (399995808, 18408),
    (399995104, 9191), (399991684, 32), (399991660, 28), (399990168, 122834),
    (399989576, 126200), (399989504, 161609), (399987516, 123727), (399986292, 39402),
    (399985468, 134134), (399985312, 2023), (399985056, 158871), (399982348, 116205),
    (399980904, 291069), (399980028, 95985), (399979556, 99208), (399979368, 58),
    (399977076, 51237), (399975632, 38), (399971544, 49), (399970288, 435575),
    (399970252, 58955), (399969872, 313071), (399969588, 62572), (399966652, 45032),
    (399960344, 242), (399954836, 58), (399954016, 53394), (399953784, 351946),
    (399951396, 99691), (399945456, 85935), (399945268, 29079), (399941288, 351),
)]
# Fast stalks, mob stalks, day on which height 2 is reached, 2 / (sum of the rates), and a lower bound on
# this ratio.
MANY_RATES = (SIX_I, MOBS_I, 29233899, F(1250000000000000, 567009700533167), F(22045, 10000))

SHIFT = F(1, 10**14)

# The 457 stalks for the approximation ratio: fast stalks, rate and number of the mob stalks, and day on
# which height 2 is reached.
SIX_F = [F(n, 10**8) for n in (50000000, 7500000, 5937500, 5690105, 4636382, 4482540)]
APPROXIMATION = (SIX_F, F(1, 3000), 451, 3456)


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


def scheduled(day):
    """Return the fast stalk that the schedule of README.md cuts on this day, or None for a mob stalk."""
    if day % 2 == 1:
        return 0
    if day % 4 == 2:
        return 1 if (day // 4) % 3 == 0 else None
    return 2 + (day // 4 - 1) % 4


def schedule_height(fast, mob_rate, mobs):
    """Return the largest height under the schedule, and whether the schedule repeats itself exactly."""
    rates = fast + [mob_rate] * mobs
    period = 48 * mobs  # a multiple of the period of the schedule
    last_cut = [0] * len(rates)
    gaps = [0] * len(rates)
    next_mob, ages = 0, []
    for day in range(1, 2 * period + 1):
        stalk = scheduled(day)
        if stalk is None:
            stalk = len(fast) + next_mob
            next_mob = (next_mob + 1) % mobs
        gaps[stalk] = max(gaps[stalk], day - last_cut[stalk])
        last_cut[stalk] = day
        if day % period == 0:
            ages.append((next_mob, [day - last for last in last_cut]))
    return max(gap * rate for gap, rate in zip(gaps, rates)), ages[0] == ages[1]


def check_counterexample(fast, mob_groups, day, ratio, bound, shift):
    """Run the three checks for one counterexample and return whether all of them pass.

    mob_groups is a list of (rate, number of mob stalks with this rate), from the fastest to the slowest.
    """
    ok = True
    print(f"{len(fast) + sum(number for _, number in mob_groups)} stalks", flush=True)

    groups = [(rate, 1) for rate in fast] + mob_groups
    total = sum(rate * number for rate, number in groups)
    height, height_day, _ = reduce_max(groups, day, True)
    passed = height == 2 and height_day == day and 2 / total == ratio and ratio > bound
    ok = ok and passed
    print(f"  {'PASS' if passed else 'FAIL'}  height {height} on day {height_day}; "
          f"2 / ({total}) = {2 / total} = {float(2 / total):.6f}", flush=True)

    shifted = [(rate + (shift if i else 0), 1) for i, rate in enumerate(fast)]
    shifted += [(rate + shift / 10, number) for rate, number in mob_groups]
    total = sum(rate * number for rate, number in shifted)
    for cut_slowest in (True, False):
        height, height_day, tied = reduce_max(shifted, day, cut_slowest)
        passed = height_day == day and not tied and height / total > bound
        ok = ok and passed
        print(f"  {'PASS' if passed else 'FAIL'}  rates increased slightly, "
              f"{'slowest' if cut_slowest else 'fastest'} first: no ties before day {height_day}, "
              f"ratio {float(height / total):.6f}", flush=True)
    return ok


def main():
    ok = True
    for fast, mob_rate, mobs, day, ratio, bound in COUNTEREXAMPLES:
        ok = check_counterexample(fast, [(mob_rate, mobs)], day, ratio, bound, SHIFT) and ok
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
    print(f"  {'PASS' if passed else 'FAIL'}  the schedule in README.md: height {height}", flush=True)
    fast, mob_groups, day, ratio, bound = MANY_RATES
    ok = check_counterexample(fast, mob_groups, day, ratio, bound, SHIFT / 10) and ok
    print("RESULT  " + ("every check passed" if ok else "some check failed"))
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
