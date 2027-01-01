# Which phase survives the average

[Science guide](README.md) · [Next](precision.md)

## A three-site optical model

Label the telescope paths 0, 1, 2. For one photon before the atmosphere, use a density matrix ρ with diagonal entries 1/3. Around the oriented edges 01, 12 and 20, write

> ρᵢⱼ = (r/3) exp(i φᵢⱼ), &nbsp; φ = φ₀₁ + φ₁₂ + φ₂₀ &nbsp; modulo 2π.

Reverse entries are complex conjugates. The known visibility satisfies 0 < r < 1/2. Every choice of the phases is physical, since the least eigenvalue is at least (1−2r)/3 by diagonal dominance. The target is the closure phase φ. Changes of path phase at each telescope cancel in this sum.

A window has slots t = 0,…,8. Independently in each slot there is vacuum with probability 1−ε or one photon with probability ε, where 0 < ε ≤ 1. There is no coherence between occupation patterns. At telescope j the phase at slot t is αⱼ + t βⱼ. All six angles αⱼ, βⱼ are independent uniform on the circle, redrawn between windows. A single draw applies throughout a window. Time in integer slots matters for this uniform phase-increment model.

Conditional on the angles and occupied set S, the state is the product over occupied slots of Dₜ ρ Dₜ† with Dₜ diagonal and entries exp(i(αⱼ + t βⱼ)). The receiver sees the angle average. It may read the occupied set without measuring the path and jointly measure any number of photons, including across windows. It has no side information about the draws. The source phases are common to all windows.

## Two conservation laws

Take two words L and R assigning a telescope to each of the ℓ slots in S. In the row L, column R entry of the product, a differing letter pair contributes a directed step from Lₜ to Rₜ. A match contributes only 1/3. On each edge e assign +1 to a forward step and −1 to a reverse step. Sum these signs to get Cₑ. Sum the signs times t to get Hₑ. Let d be the total number of steps.

For a given telescope, the coefficient of its offset is the number of outgoing steps minus incoming steps. The coefficient of its phase increment is the corresponding difference of time sums. Each coefficient is integer. Averaging its exponential over a circle gives zero unless the coefficient vanishes. On a triangle, zero divergence means that each edge carries the same signed sum. Thus the entry survives exactly when

> C₀₁ = C₁₂ = C₂₀ = k &nbsp; and &nbsp; H₀₁ = H₁₂ = H₂₀ = h.

The remaining entry is rᵈ exp(i k φ) / 3^ℓ. The integer k counts net turns around the triangle. This calculation also proves that after averaging no other combination of source phases matters. If the offset alone were random and the increment zero, the H condition would disappear. Three forward steps would then suffice.

## The first three harmonics

For k ≠ 0 each edge needs at least the absolute value of k in steps. The step count on each edge has the parity of k. For k = 1 a single step on an edge must point forward at time h. At most **one** edge can use that shortcut because a slot supplies only one step. The other two edges need at least three steps each. Reversing all steps handles k = −1. This proves the bound 1 + 3 + 3 = 7 for one turn. Requiring three steps on *every* edge would miss a signal.

Two turns need at least six steps and three turns need at least nine. More turns are impossible. As ℓ ≥ d, the entire state is phase independent below six photons. With exactly six it can depend only on exp(2iφ) and its conjugate. In particular phases separated by π give the same state.

Every bound is attained in the nine-slot window. Each cell gives times with signs, where a minus sign means a reverse step. All other slots may be ignored.

| k | Edge 01 | Edge 12 | Edge 20 | h | Slots used |
| --- | --- | --- | --- | --- | --- |
| 2 | 0 + 5 | 1 + 4 | 2 + 3 | 5 | 6 |
| 1 | 4 | 1 + 3 − 0 | 2 + 7 − 5 | 4 | 7 |
| 3 | 0 + 4 + 8 | 1 + 5 + 6 | 2 + 3 + 7 | 12 | 9 |

For instance one turn can also use 3 + 7 − 0, 5 + 6 − 1 and 4 + 8 − 2, all with sum ten. That valid nine-slot construction is two detections more expensive than necessary. Nine is sharp for the third harmonic.

## A measurement on the surviving entry

Require just the q indicated slots to be occupied. Ignore all others, which traces out normalized conditional factors before averaging. In the table q equals d, so the reduced entry is (r/3)^q exp(i k φ). Let B be the operator sending L to R and annihilating its orthogonal complement. Measure either X = B + B† or Y = −iB + iB†. They have outcomes +1, −1 and zero. Their means are twice the real and imaginary parts of the entry. One implementation projects onto the two word superpositions with opposite relative signs or opposite imaginary phases, reporting zero outside their span.

This is a joint measurement on specified temporal modes. Its existence assumes path-preserving access and ideal quantum storage. It establishes a statistical cost without estimating the resources of a linear-optical implementation. [Precision and ambiguity](precision.md) shows why no joint measurement can evade the two window costs.
