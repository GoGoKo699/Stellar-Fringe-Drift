"""Count mismatch schedules by matching site charges across two time blocks."""
from collections import Counter, defaultdict
from itertools import product


def blocks(m, times):
    # At each time either skip or choose any directed nearest-neighbor step.
    steps = [(a, (a + delta) % m) for a in range(m) for delta in (-1, 1)]
    counts = Counter()
    for word in product([None] + steps, repeat=len(times)):
        offsets = [0] * m
        slopes = [0] * m
        size = winding = 0
        for t, step in zip(times, word):
            if step is None:
                continue
            a, b = step
            offsets[a] += 1
            offsets[b] -= 1
            slopes[a] += t
            slopes[b] -= t
            size += 1
            winding += (step == (0, 1)) - (step == (1, 0))
        counts[tuple(offsets + slopes), size, winding] += 1
    return counts


def histogram(m, length):
    left = defaultdict(list)
    for (charges, size, k), count in blocks(m, range(length // 2)).items():
        left[tuple(-x for x in charges)].append((size, k, count))
    total = Counter()
    for (charges, size, k), count in blocks(m, range(length // 2, length)).items():
        for other, j, weight in left.get(charges, ()):
            if k + j > 0:
                total[size + other, k + j] += count * weight
    return total


def check_examples():
    # Each pair lists the times in forward and reverse directions on one edge.
    cases = (
        (7, 1, [([1], []), ([0, 6], [5]), ([2, 3], [4])]),
        (11, 0, [([0], []), ([3, 4], [7]), ([1, 5], [6]), ([2, 8], [10])]),
    )
    for length, h, edges in cases:
        times = []
        for fwd, rev in edges:
            assert len(fwd) - len(rev) == 1
            assert sum(fwd) - sum(rev) == h
            times.extend(fwd + rev)
        assert len(times) == len(set(times)) == 3 * len(edges) - 2
        assert set(times) <= set(range(length))


if __name__ == "__main__":
    check_examples()
    assert histogram(3, 7) == {(6, 2): 18, (7, 1): 42}
    assert histogram(4, 10) == {(8, 2): 216}
    assert histogram(4, 11) == {(8, 2): 456, (10, 2): 528, (10, 1): 5280}
    print("One-turn schedules: triangle L=7: 42; square L=10: 0, L=11: 5280.")
