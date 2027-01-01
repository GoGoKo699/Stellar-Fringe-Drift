# Precision and ambiguity

[Science guide](README.md) · [Checks](../verification/README.md)

## The window costs

Write x = ε r². Fix any r₀ < 1/2 and allow 0 < r ≤ r₀. Constants below can depend on r₀. The visibility and occupation probability are known. Take W independent windows as in the [model](circulation.md). Errors refer to the shorter arc on the circle, in radians.

| Task at worst-case success at least 2/3 | Necessary and sufficient order of W |
| --- | --- |
| Separate a given φ from φ + π/2 | x⁻⁶ |
| Separate a given φ from φ + π | x⁻⁷ |
| Estimate exp(2iφ) to angular error δ | x⁻⁶ δ⁻² |
| Estimate φ on the whole circle to error δ | x⁻⁷ + x⁻⁶ δ⁻² |

Use 0 < δ ≤ 1/8. These are costs in independent windows. For fixed r and small ε, the first two orders differ by one inverse power of ε. The global cost switches from resolving the branch to refining the angle at δ of order √x.

## An explicit estimator

Divide the windows as evenly as possible among real and imaginary readouts for k = 1 and 2. A missing required slot gives the recorded outcome zero. With q = 7 for k = 1 or q = 6 for k = 2, a component has mean equal to the corresponding component of exp(i k φ) times

> a = 2 ε^q (r/3)^q.

Its variance is at most ε^q because the outcome is bounded by one and requires all q slots. Divide the sample mean by a. The complex estimate from two components has mean squared error at most C/(W x^q) for W ≥ 8. Project to the nearest point on the unit circle, using any fixed tie rule at zero. This can at most double the distance to the true point. Arc length is at most π/2 times chord length. Thus the same order bounds the mean squared angular error.

For the two tests use the harmonic whose possible answers are opposite and choose the nearer answer. For global estimation, take both square roots of the estimated second harmonic. Choose the one closer to the estimated first harmonic. If the first angular error is at most π/8 and the second at most 2δ, the correct root is selected with error at most δ. Applying Markov’s inequality to the two squared errors and adding the failure probabilities proves the upper bounds. Coarse knowledge of the first harmonic suffices even for very fine precision.

## A bound for arbitrary measurements

Here is a direct argument controlling coherent measurements on all W windows. Condition on the occupied set S and let P and Q be the two normalized, angle-averaged density matrices for a phase difference Δ. Their least eigenvalues are at least b = ((1−2r₀)/3)^9 by the tensor-product bound and averaging. The empty block is scalar. For a general Δ all differing entries have at least six steps. For Δ = π only odd turns differ, requiring at least seven. By the entry formula and the inequality that a chord is at most its arc,

- for general Δ the squared Frobenius norm of P−Q is at most C r¹² Δ², and is zero below six photons,
- for Δ = π it is at most C r¹⁴, and is zero below seven photons.

Indeed the dimension is at most 3⁹ and the absolute winding is at most three. These bounds require no derivative of an optimal measurement.

Vectorize √P and √Q to purify the states. The squared distance between these unit vectors is at most the squared Frobenius norm of P−Q divided by 4b. To see this, set D = √P−√Q. Then P−Q = √P D + D √Q. In the left eigenbasis of P and right eigenbasis of Q each entry of D is multiplied by a sum of square roots at least 2√b.

The occupation probabilities agree under both hypotheses. Use orthogonal copies of the occupation flag in the purifying register, with amplitudes equal to square roots of those probabilities. The resulting overlap A is the average of the real nonnegative traces Tr(√P √Q). The probability of at least q occupied slots is bounded by the number of q-subsets times ε^q. Since one minus the overlap is half the squared distance, we obtain

> 1−A ≤ C x⁶ Δ² &nbsp; in general, &nbsp; 1−A ≤ C x⁷ &nbsp; at Δ = π.

For W windows take product purifications. Even with access to these purifications, the total variation distance of the two possible measurement laws is at most √(1−A^(2W)), by the trace distance of pure states. This follows directly by diagonalizing the difference of their projectors on the two-dimensional span. The bound is at most √(2W(1−A)). A test with error at most 1/3 on each hypothesis needs distance at least 1/3. This proves the two testing lower bounds.

An estimator valid at both φ and φ + 3δ would give such a test by comparing to the two possible answers. For the second harmonic alone these answers are 6δ apart. For the global error use also the opposite pair. The resulting maximum of two lower bounds agrees with their sum up to a factor of two.

## What changes for mean squared error

Let R be the minimax expected squared circular error for estimating φ. There are positive constants c and C, possibly different at each occurrence, for which

> c min(1, 1/(W x⁶)) + c exp(−C W x⁷) ≤ R
>
> R ≤ C min(1, 1/(W x⁶)) + C exp(−c W x⁷).

For the first lower term take Δ a small constant times min(1, 1/√(W x⁶)). The preceding distance bound keeps binary error bounded below. A wrong nearest-angle decision implies estimation error at least Δ/2. For the opposite pair the equal-prior test error is at least A^(2W)/4 by the same pure-state bound. Each conditional trace Tr(√P √Q) is at least b by positivity, so −log A ≤ (1−A)/b. This yields the exponential term. Taking the maximum supplies half the sum.

For the upper bound the second angular error contributes at most its second moment times a constant. A wrong branch costs at most π². It can occur only if the second error exceeds π/2 or the first exceeds π/8. The first of these probabilities is bounded by the second harmonic’s mean squared error times a constant. For the second event a component average must differ from its mean by at least c a. Bernstein’s inequality for independent bounded variables, with variance at most ε⁷ and a ≤ 2 ε⁷, bounds this probability by C exp(−c W x⁷). For fewer than eight windows a trivial estimate suffices after increasing the constants.

Thus a small mean squared error demands additional confidence in the branch. Counting a fixed success probability and controlling the full quadratic risk are different questions.
