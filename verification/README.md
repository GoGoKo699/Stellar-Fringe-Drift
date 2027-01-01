# Finite checks

[Scientific account](../science/README.md) · [Source](check.py)

Use Python 3.10 or newer and its standard library. From the repository root, run

> `python3 verification/check.py`

Expected output

> `Static first harmonic 3. Affine harmonics 1, 2, 3 need 7, 6, 9 slots.`

The program enumerates all signed subsets of nine times for one edge, groups them by signed sum, and finds disjoint triples. It checks all four examples and removes the slope as a control. The assertions cover the examples in the code. See the linked proofs for the general statements and limits.
