# From the background to the result

[Milestones](README.md) · [Scientific account](../science/README.md)

## Starting point

Stephen D. Bartlett, Terry Rudolph and Robert W. Spekkens, [Reference frames, superselection rules, and quantum information](https://arxiv.org/pdf/quant-ph/0610030). The review, arXiv version 3, sections II.B–C and Eq. (2.14), explains how averaging over an unavailable phase reference removes coherences. Here each telescope has two unknown angles and the time labels determine which coherences remain.

## Reading a phase average

For an integer u, the average of exp(iuα) over one turn of α equals one at u = 0 and zero otherwise. In the review this group average is called a twirl. For a static triangle the product of entries 01, 12 and 20 has zero coefficient at every offset. At slots 0, 1 and 2 their coefficient of the phase increment at telescope 0 is 0−2. The same product vanishes once that increment is unknown.

## A seven-photon example

Take the slots 0, 1, 2, 3, 4, 5, 7 in order. Use the row word 2121002 and the column word 1202120. To check these words, list the letters by slot.

| Slot | Row | Column |
| --- | --- | --- |
| 0 | 2 | 1 |
| 1 | 1 | 2 |
| 2 | 2 | 0 |
| 3 | 1 | 2 |
| 4 | 0 | 1 |
| 5 | 0 | 2 |
| 7 | 2 | 0 |

At telescope 0 the row and column each have two visits with time sum nine. At telescope 1 each has two visits with time sum four. Telescope 2 then balances automatically. After averaging, the entry is (r/3)⁷ exp(iφ). Both quadratures are measurable because the paths can be kept coherent. The [proof](../science/circulation.md) shows why no smaller example can carry this first harmonic.

## From a triangle to a square

In Eq. (2.14) take the group to be two circles per telescope. Its operator on an occupied word is the product of all its slot phase plates. One draw governs that entire word. Averaging each photon separately would erase even the balanced products.

For four sites try one forward step at time zero and three triples with two forward steps and one reverse step each. With ten consecutive slots the sum of times is 45. Changing a sign changes this sum by an even number. The four signed sums can never be equal because their total would then be even. Allow slot ten and skip nine instead. The triples 3 + 4 − 7, 1 + 5 − 6 and 2 + 8 − 10 now all match the singleton. The [ring proof](../science/ring.md) explains why other odd windings cannot bypass the obstruction and when it recurs.
