"""Check minimal harmonic supports by grouping disjoint signed time sets."""
from collections import defaultdict
from itertools import product


def least(k, drift):
    groups = defaultdict(set)
    for signs in product((-1, 0, 1), repeat=9):
        if sum(signs) != k:
            continue
        size = sum(map(abs, signs))
        if size > 9 - 2 * k:
            continue
        h = sum(t * s for t, s in enumerate(signs)) if drift else 0
        mask = sum(1 << t for t, s in enumerate(signs) if s)
        groups[h].add(mask)
    best = 10
    for masks in groups.values():
        ordered = sorted(masks, key=int.bit_count)
        for i, a in enumerate(ordered):
            if 3 * a.bit_count() >= best:
                break
            for j in range(i + 1, len(ordered)):
                b = ordered[j]
                if a & b:
                    continue
                for c in ordered[j+1:]:
                    union_size = a.bit_count() + b.bit_count() + c.bit_count()
                    if union_size >= best:
                        break
                    if not ((a | b) & c):
                        best = union_size
                        break
    return best


def witness(groups, k, h):
    seen = set()
    for forward, reverse in groups:
        assert len(forward) - len(reverse) == k
        assert sum(forward) - sum(reverse) == h
        for t in forward + reverse:
            assert 0 <= t <= 8 and t not in seen
            seen.add(t)
    return len(seen)


assert least(1, False) == 3
assert [least(k, True) for k in (1, 2, 3)] == [7, 6, 9]
assert witness([((4,), ()), ((1, 3), (0,)), ((2, 7), (5,))], 1, 4) == 7
assert witness([((0, 5), ()), ((1, 4), ()), ((2, 3), ())], 2, 5) == 6
assert witness([((0, 4, 8), ()), ((1, 5, 6), ()), ((2, 3, 7), ())], 3, 12) == 9
assert witness([((3, 7), (0,)), ((5, 6), (1,)), ((4, 8), (2,))], 1, 10) == 9
print("Static first harmonic 3. Affine harmonics 1, 2, 3 need 7, 6, 9 slots.")
