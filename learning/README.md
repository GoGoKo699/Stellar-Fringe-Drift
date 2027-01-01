# Thirty milestones

[Overview](../README.md) · [Source and bridge](bridge.md) · [Scientific account](../science/README.md)

The first 8 questions build the model needed to understand the result. The remaining 22 follow its proof and implications, from the two balance conditions at each telescope to the different costs of precision and resolving the opposite phase on triangles and rings. Each step uses the preceding one unless a different dependency is listed.

## Background · [Source and worked example](bridge.md)

| ID | Uses | Question | Understanding target and connection |
| --- | --- | --- | --- |
| M01 | Start | What does one occupied slot supply? | A single photon in three paths, with no additional timing coherence. |
| M02 | M01 | Where is the astronomical phase stored? | The three off-diagonal phases add to φ around an oriented triangle. |
| M03 | M02 | Why restrict the visibility? | A uniform lower bound on all eigenvalues makes the precision bound stable. |
| M04 | M03 | Which atmospheric variables are shared? | Six angles are fixed for nine slots and renewed next window. |
| M05 | M04 | How does the review represent an unavailable reference? | A group average removes matrix elements with a nonzero phase coefficient. |
| M06 | M05 | How does an integer slot affect a slope? | Each appearance at time t contributes t copies of its signed phase increment. |
| M07 | M06 | Why can the receiver know the occupied slots? | The mixture has orthogonal blocks and no inter-block coherence. |
| M08 | M07 | Which observations count toward exposure? | Empty and unsuccessful windows count too. |

## Results · [Which phase survives the average](../science/circulation.md)

| ID | Uses | Question | Understanding target and connection |
| --- | --- | --- | --- |
| M09 | M08 | How is a matrix entry represented? | Pair a row and column word and orient each mismatch. |
| M10 | M09 | How does averaging the offsets constrain that pair? | The row and column visits agree at every telescope. |
| M11 | M10 | How does averaging increments constrain the pair? | Their time sums agree at every telescope. |
| M12 | M11 | Why is one signed count enough? | Zero divergence equates the counts on every edge of a [single ring](../science/ring.md), including a triangle. |
| M13 | M12 | How does the phase simplify? | The remaining exponential has angle kφ for common count k. |
| M14 | M13 | Why does the number of steps on each edge have fixed parity? | Each reverse step adds two to the unsigned count at fixed winding. |
| M15 | M14 | Can two edges each use a singleton? | They would require the same slot h, which cannot be used twice. |
| M16 | M15 | What is the cheapest one-turn configuration? | Use one step and two triples on a triangle. On a [square](bridge.md) the fourth edge needs another triple, but ten consecutive slots fail the parity test. |
| M17 | M16 | What is the cheapest double turn? | Three disjoint forward pairs with common sum five need six slots. |
| M18 | M17 | When does a third turn occur? | Three triples summing to twelve require all nine slots. |
| M19 | M18 | What would remove the signed-time test? | A static atmosphere permits one directed triangle at three distinct times. |

## Results · [Precision and ambiguity](../science/precision.md)

| ID | Uses | Question | Understanding target and connection |
| --- | --- | --- | --- |
| M20 | M19 | How is a word coherence measured? | Two superposition measurements recover its real and imaginary parts. A [product of individual scores](../science/ring.md) also recovers the phase. |
| M21 | M20 | Why is the missing-slot score zero? | A prescribed q-slot subset exists with probability ε to power q. |
| M22 | M21 | How large is the resulting sampling variance? | After normalization each component costs order one over W times x to power q. |
| M23 | M22 | How is the correct root selected? | A coarse first harmonic resolves the two roots of the second harmonic. |
| M24 | M23 | How can a lower bound allow joint measurements? | Give the receiver purifications of the occupation blocks. |
| M25 | M24 | What controls the square-root difference? | Diagonal dominance and a mixed eigenbasis bound it by the matrix difference. |
| M26 | M25 | How much overlap can one window lose? | The earliest allowed harmonic fixes the power of x. |
| M27 | M26 | What happens as independent windows accumulate? | Purification overlaps multiply, constraining every binary decision. |
| M28 | M27 | Which two tests constrain global precision? | Close phases force accuracy and opposite phases require a branch decision. |
| M29 | M28 | Why does mean squared error charge extra confidence? | A rare wrong branch carries a macroscopic loss. |
| M30 | M29 | Which costs survive on a larger ring? | The [ring schedules](../science/ring.md) give powers 2m and 3m−2 for fixed m and enough slots, with ideal path access and no atmospheric side information. |
