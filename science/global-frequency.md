# From timestamped swaps to global precision

Keep the [unit-delay SWAP model](swap.md) and restrict frequency to a known band [−W,W] with fixed W > 0. For T and M both sufficiently large, the optimal worst-case mean squared error has order

```math
\max\{1/M,1/T^2\}.
```

Controls may depend on prior outcomes. Time includes idling. The memory is noiseless and operations instantaneous. The proof estimates frequency itself over the band using a chronologically adaptive sequence of tests, unlike a slope measurement at one operating point.

## A monotone block

Choose h positive at most 1/2 with hW ≤ 1/16. Use L independent renewal cycles on one logical qubit, each window divided into L slots of duration h/L. Recover the logical qubit from the reported slot or the bus for an empty window. At the end of each slot, before decoding, insert a Z rotation that subtracts a known center w from the frequency. It commutes with every flip. Hence the [transfer formulas](swap.md#exact-transfer-with-a-visible-syndrome) hold at x = ω−w. The construction and formulas hold for every such h, including windows shorter than 1/4.

Let f(x) be the mean Y sign after the L cycles from a plus input in an unrestricted schedule. It is the imaginary part of the Lth power of the one-cycle coherence g. Write v = g(0) and b = Im g′(0). The [cycle weights](swap.md#contrast-slope-and-blocks) give 1−v ≤ h/(2L) and 2b ≥ h exp(−h), since each marked contribution to the slope is nonnegative. Thus the slope at zero equals Lb times v raised to L−1, and f′(0) ≥ Lh/5.

For a fixed trajectory each transfer factor in a slot is a linear combination of one and exp(ixh/L) whose absolute coefficients sum to one. Equivalently for the empty or odd branch use products of (1+exp(ixh/L))/2, and for the even branch include one difference in place of a sum. Therefore each whole-block trigonometric polynomial has absolute coefficient sum at most one and frequencies between zero and Lh. This bounds |f″| by (Lh)². On |x| ≤ W/L, f′(x) ≥ Lh/10. In particular an empirical sign mean can be inverted by clipping to the endpoint responses.

## Refine under hard resource caps

Start with the full band. At level j use L = 2 to power j and a current nested interval of radius W/L or less, centered at w. Estimate f by averaging A(J−j+1) independent repetitions, rounding up. Invert on the current interval and retain an interval inside it of length at most W/L that contains all points within W/(2L) of the estimate in the original interval. The true point remains if the empirical error is at most hW/20. Conditional on all earlier successes, Hoeffding's bound makes the failure probability at most 8 to power −(J−j+1) for a sufficiently large fixed A. This uses a fresh plus state per repetition.

A first failure at j costs at most (2W/L)² since all future estimates remain in the parent interval. Summing and including final success gives O(4 to power −J) risk. The planned cycle count is O(2 to power J), and the number of slot interventions including preparations, routing, corrections and final readout is O(4 to power J). Peak blank storage is O(2 to power J).

Choose the largest dyadic final length below a sufficiently small constant times min(T,√M). This fixes a deterministic intervention budget including abortion, and at most T/4 cycles. In the hypothetical full schedule durations are independent copies of one plus a unit exponential even though the centers are chosen adaptively. The [renewal tail bound](swap.md#a-hard-deadline-and-a-hard-intervention-count) makes overrun exponentially unlikely in T. Stop at T and output zero on that event. Bounding its contribution by W² times its probability avoids conditioning the observations on completion.

## Converse

The [adaptive information bound](https://github.com/GoGoKo699/Finite-Cadence-Quantum-Metrology/blob/bf415b5775bc2e0597960728e21dda19dbd02f7c/science/detector_bound.md) applies uniformly at every chosen frequency. To translate an experiment to zero, append the known operating-point phase at each controlled interval boundary, conditional on the elapsed time. The noise commutes and the timestamp law is unchanged. This uses at most a constant factor more controls. The total information is O(min(M,T²)). Integrating the square root of the Fisher information divided by two bounds the distance between square-root likelihoods and hence total variation. Alternatively apply the Bayesian Cramér–Rao inequality with a smooth fixed prior vanishing quadratically at the band endpoints. The prior information is finite and integration by parts gives mean squared error at least the reciprocal of the sum of prior and expected measurement information. The finite-slot channels are smooth in frequency with path derivatives bounded by total elapsed time, so the score identity follows by domination or first by finite outcome partitions. This proves the worst-case lower bound.

## Check the example

Run `python3 verification/check_global_frequency.py` from the repository root using Python 3.10 or later. The test averages over empty, odd and positive-even transfer cases and checks the local response, inversion interval and aggregate cost of a binary refinement schedule. The final line is `OK`. The finite test illustrates the argument. The general guarantee follows from the proof.

[Overview](../README.md) · [Worked example](../learning/README.md#global-frequency) · [Code](../verification/check_global_frequency.py)
