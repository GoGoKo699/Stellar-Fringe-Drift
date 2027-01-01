# Finite checks

[Scientific account](../science/README.md) · [Source](check.py)

Use Python 3.10 or newer and its standard library. From the repository root, run

> `python3 verification/check.py`

Expected output

> `Static first harmonic 3. Affine harmonics 1, 2, 3 need 7, 6, 9 slots.`

The program enumerates all signed subsets of nine times for one edge, groups them by signed sum, and finds disjoint triples. It checks all four examples and removes the slope as a control. The assertions cover the examples in the code. See the linked proofs for the general statements and limits.

## A separate count on rings

Run `python3 verification/check_ring.py` with assertions enabled. The [ring check](check_ring.py) enumerates a skip or a directed edge at each time. It matches partial words by opposite offset and slope coefficients at each site. Skips include unused times, without counting extra diagonal path choices. This tests the schedule claims directly from the site constraints.

Expected output

> `One-turn schedules: triangle L=7: 42; square L=10: 0, L=11: 5280.`

The square at length ten still has 216 positive two-turn schedules with eight steps. The [proof](../science/ring.md) covers arbitrary m and the distinction between occupied slots and available times.
