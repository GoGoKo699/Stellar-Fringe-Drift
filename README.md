# Closure phase under fringe drift

Can an interferometer recover the phase around a triangle if each telescope has an unknown offset and fringe rate?

**Six photons can reveal twice the closure phase. Seven can tell the phase from its opposite. At fixed visibility this changes the number of faint windows needed for a decision from order ε⁻⁶ to order ε⁻⁷.**

| Regime | Result |
| --- | --- |
| Distinguish φ from φ + π/2 | Six occupied slots suffice. No five-photon state contains any closure phase. |
| Distinguish φ from φ + π | Seven suffice. Every six-photon state is identical for these two phases. |
| Estimate a completely unknown φ to error δ | At fixed success probability the window cost has order ε⁻⁷ + ε⁻⁶ δ⁻² for fixed visibility. |

Each independent window has nine distinguishable slots. A slot holds one photon with probability ε and otherwise vacuum. Each telescope draws an independent uniform phase and an independent uniform phase increment per slot. The result allows ideal joint measurements and assumes fixed visibility between zero and one half. It counts windows including empty ones.

## Reading routes

- [Scientific account](science/README.md) · [Which phase survives the average](science/circulation.md) · [Precision and ambiguity](science/precision.md)
- [Thirty milestones](learning/README.md) · [Background and worked example](learning/bridge.md)
- [Related work](references/README.md) · [Structured bibliography](references/works.json)
- [Verification](verification/README.md) · [Reader guide](llms.txt)

## Reproduce the finite checks

Run `python3 verification/check.py` from the repository root. Python 3.10 or newer and its standard library are sufficient. The program enumerates all signed subsets of nine times for one edge, groups them by signed sum, and finds disjoint triples. It checks all four examples and removes the slope as a control.

## Purpose and contact

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
