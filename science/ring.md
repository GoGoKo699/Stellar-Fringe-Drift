# When ten photons need eleven slots

[Science guide](README.md) · [Triangle](circulation.md) · [Checks](../verification/README.md)

A square of telescopes already shows the distinction. Ten consecutive slots cannot distinguish a closure phase from its opposite, even if all ten contain photons. Add an eleventh slot and a suitable choice of **ten** occupied times works.

## The shortest window

Take m ≥ 3 sites on a ring, indexed modulo m. The [nearest-neighbor model](https://github.com/GoGoKo699/Stellar-Closure-Phase/blob/f1820b25243cfd419e6ab7d9d9398fea0e879f01/science/result.md) extends to a triangle here. Each photon has diagonal 1/m and forward entries ρ[j,j+1] = (v/m) exp(iθⱼ), with conjugate reverse entries and zeros elsewhere. Write Φ for the sum of θⱼ modulo 2π and v for the triangle visibility r. Fix 0 < v < 1/2. The phases are common to all windows.

Use the [affine atmosphere](circulation.md) in slots 0,…,L−1. Each site independently draws two uniform angles α and β per window and adds α + tβ to its path phase at time t. Each slot independently supplies one photon with probability 0 < ε ≤ 1 or vacuum otherwise. Occupations are classical and independent of the angles. Given the angles and occupations the photons are independent. The receiver has coherent access to the paths, knows the slot labels and has no atmospheric side information.

| Phase signal | Fewest occupied slots | Shortest consecutive window |
| --- | --- | --- |
| Twice the angle | 2m | 2m |
| Angle itself, including the choice between opposites | 3m−2 | 3m−1 if m is divisible by four, 3m−2 otherwise |

The minima concern **some** occupied set. Extra slots can be ignored. Below the second row's window threshold the states for Φ and Φ + π agree exactly, even across arbitrarily many independent windows.

## Why parity matters

In an entry of the conditional product state, a mismatch between row and column paths must follow an edge. Give it sign +1 along the ring or −1 against it. Each occupied time contributes at most one step. For each edge sum the signs and separately sum the signed times. At a vertex the outgoing minus incoming edge sums multiply its offset and slope respectively. Averaging their exponentials over the independent circles kills the entry unless **all edges have a common signed count k and a common signed time sum h**. The surviving entry for d steps in ℓ occupied slots is

```math
m^{-\ell} v^d e^{ik\Phi}.
```

Diagonal factors simply consume slots. Conversely, every such step assignment gives an entry by taking its tails as row letters and heads as column letters.

Each edge needs at least the absolute winding in steps, with the same parity. For k = 2 use the m disjoint forward pairs j and 2m−1−j, for j = 0,…,m−1. This attains 2m. Every odd winding of magnitude at least three needs at least 3m steps. For one turn, reverse all directions if necessary to get k = 1. A singleton edge must use time h. At most one can do so. All other edges need at least three steps, giving q = 1 + 3(m−1) = 3m−2.

At L = q all times must contribute. Signs disappear modulo two, so mh and L(L−1)/2 must have the same parity. If four divides m, L is two modulo four. The time sum is odd while mh is even. For the square the sum is 45. Even windings, including the eight-step signal, are unchanged by Φ ↦ Φ + π.

## Schedules attaining the bound

Put n = m−1. A Skolem pairing of order s partitions 1,…,2s into pairs (aᵢ,bᵢ) with bᵢ−aᵢ = i for i = 1,…,s. A hooked pairing uses 1,…,2s+1 except 2s. The [classical existence theorems](https://arxiv.org/pdf/1303.3421#page=3) give ordinary pairings for s congruent to 0 or 1 modulo four and hooked ones for 2 or 3. Use the standard difference triples

> i + (s + aᵢ) − (s + bᵢ) = 0.

Each triple gives one edge with two forward steps and one reverse step. The first positions cover 1,…,s, disjoint from all translated pairs. Add a singleton at zero. Choose the remaining times as follows.

| n modulo four | Assignment of the n triples | Physical slots |
| --- | --- | --- |
| 0 or 1 | Ordinary pairing of order n | Use 0,…,3n. |
| 2 | Ordinary pairing of order n−1 and the extra triple −1 + (3n−1) − (3n−2) | Shift **all** times up by one to use 0,…,3n. |
| 3 | Hooked pairing of order n | Use 0,…,3n+1 except 3n. |

In the middle row −1 is a temporary forward time. The ordinary triples cover 1,…,3n−3. Translation adds one to every signed sum, including the singleton, since every signed count equals one. Thus the triangle can use 1, 0 + 6 − 5 and 2 + 3 − 4 in just seven slots. For the square the four edges can use

> 0 &nbsp; | &nbsp; 3 + 4 − 7 &nbsp; | &nbsp; 1 + 5 − 6 &nbsp; | &nbsp; 2 + 8 − 10.

All sums vanish. Time nine is free. This proves both minima for every ring size.

## Exposure and readout

At fixed m and L, let x = εv² with known ε and v, and bound v above by a fixed v₀ < 1/2. Once the corresponding schedule fits, separating a given Φ from Φ + π/2 costs order $`x^{-2m}`$ in independent windows. Separating Φ from Φ + π costs order $`x^{-q}`$. Both use worst-case success at least 2/3.

The [triangle converse](precision.md) applies with minimum conditional eigenvalue at least $`((1-2v_0)/m)^L`$. For either test let d₀ be the corresponding minimum. Entries differing between the hypotheses require d₀ or more steps. Their squared differences are bounded by a constant times $`v^{2d_0}`$, and the probability of enough occupied slots is at most a constant times $`\varepsilon^{d_0}`$. The purification argument therefore bounds the overlap loss by a constant times $`x^{d_0}`$, even allowing collective readout.

The [individual photon receiver](https://github.com/GoGoKo699/Stellar-Closure-Phase/blob/main/science/affine.md) attains these orders. Randomly read one of two quadratures of each scheduled edge and multiply the complex scores within the window. Each score has conditional mean ε times the directed entry and expected squared magnitude 2ε/m. The atmospheric factors cancel in the product. After dividing by $`(\varepsilon v/m)^{d_0}`$ the mean is the desired unit phase and the variance is at most $`(2m/x)^{d_0}`$. No temporal quantum storage is needed. These constants allow no conclusion uniform in growing m.
