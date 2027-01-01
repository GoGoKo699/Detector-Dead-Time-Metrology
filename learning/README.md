# Learning guide · Frequency sensing with detector dead time

## Bridge from the literature

Start with Michael A. Nielsen and Isaac L. Chuang, *Quantum Computation and Quantum Information*, 10th Anniversary Edition (Cambridge, 2010). The [publisher's contents](https://assets.cambridge.org/97811070/02173/toc/9781107002173_toc.pdf) locate §§8.2, 8.3.1, 8.3.3, 8.3.5 and 10.3. Follow the operator-sum description through partial trace, phase flips, amplitude damping and error correction.

For a worked example, send a plus state into one freshly marked slot at zero frequency. The excitation arrives in the selected blank for odd parity. With even parity the blank stays empty, while the discarded qubit can contain an excitation. Tracing it out produces a mixture. The chance of seeing vacuum on the discarded system is (1+p)/2, even though the chance of an odd slot was p. The [transfer proof](../science/swap.md#exact-transfer-with-a-visible-syndrome) explains why an apparently clean syndrome leaves uncertainty. In the [companion bound](https://github.com/GoGoKo699/Finite-Cadence-Quantum-Metrology/blob/bf415b5775bc2e0597960728e21dda19dbd02f7c/science/detector_bound.md), the same partial trace puts the hidden parity outside the receiver's records.

For the readout, read [Matteo G. A. Paris, *Quantum estimation for quantum technology*](https://arxiv.org/pdf/0804.2981v3), arXiv:0804.2981v3, §2 on classical and quantum Fisher information.

Use the parameter λ in the review as ω and the measured distribution as the final two-outcome law. With mean y the probabilities are (1±y)/2, so at y=0 their information is the square of the local slope. The review explains why this is measurement-specific. The timing rule, the signed branch sum and the comparison by Gaussian simulation are additional arguments here.

## Map of the argument

The first ten steps set the clock, noise and measurement model. The second phase follows two ways to handle a delayed record, then combines the block readout with a hard deadline. The prerequisite column gives the preceding step in a cumulative route. The linked questions point to the relevant scientific account. The closing steps combine the separate estimates into the physical conclusion.

### Background and preliminaries

| ID | Question | Understanding target and connection | Builds on |
|---|---|---|---|
| M01 | [What rotates?](../science/model.md) | Identify the relative phase produced by ωZ/2. | Source bridge |
| M02 | [What is a flip?](../science/model.md) | Separate one Z jump from continuous phase accumulation. | M01 |
| M03 | [Which arrivals matter?](../science/model.md) | Relate unit-rate Poisson counts to slot parity. | M02 |
| M04 | [Which hits register?](../science/model.md) | Start the blind interval at the actual registered time. | M03 |
| M05 | [What makes the cycle renewable?](../science/model.md) | Use nonextension to identify its next live boundary. | M04 |
| M06 | [Why count idle time?](../science/model.md) | Include the wait for a first hit after a short exposure. | M05 |
| M07 | [How efficient is the counter?](../science/model.md) | Compare one report with the mean renewal length. | M06 |
| M08 | [Where is phase stored?](../science/model.md) | Separate the idle sensor from the protected logical state. | M07 |
| M09 | [Which information is measured?](../science/model.md) | Connect a binary Y slope with Fisher information. | M08 |
| M10 | [What makes the comparison fair?](../science/model.md) | Match report fractions and total elapsed time. | M09 |

### Narrative and innovation

| ID | Question | Understanding target and connection | Builds on |
|---|---|---|---|
| M11 | [How can projection retain a signal?](../science/proof.md) | Use opposite sensor means to compute the code block of Z. | M10 |
| M12 | [Why is recovery possible?](../science/proof.md) | Compute the norm of the orthogonal block on every logical vector. | M11 |
| M13 | [Why end exposure early?](../science/proof.md) | Fit all checks before the first possible delayed report. | M12 |
| M14 | [What passes without a flag?](../science/proof.md) | Expand parity-dependent diagonal Kraus operators. | M13 |
| M15 | [How does a flag transform phase?](../science/proof.md) | Remove the known isometry to expose a scalar operation. | M14 |
| M16 | [Why weight paths at zero?](../science/proof.md) | Differentiate branch probabilities and treat zero-weight paths. | M15 |
| M17 | [When can the bit be corrected?](../science/proof.md) | Compare a flag with the first timestamp and bound the two failure events. | M16 |
| M18 | [Can we widen the slots?](../science/swap.md#what-a-live-mark-tells-us) | Compute the two competing no-flag weights after a live mark. | M17 |
| M19 | [Can a flip store a state?](../science/swap.md#make-the-swap-physical) | Compute exchange symmetry into the sensor and undo the encoding after one slot. | M18 |
| M20 | [Which memory is safe?](../science/swap.md#carry-the-clock-through-readout) | Address the output using only the delayed time and preserve the next live boundary. | M19 |
| M21 | [What does a syndrome reveal?](../science/swap.md#exact-transfer-with-a-visible-syndrome) | Derive the vacuum posterior and identify the hidden positive-even case. | M20 |
| M22 | [How do the amplitudes add?](../science/swap.md#exact-transfer-with-a-visible-syndrome) | Track the single excitation relative to the vacuum and check the negative slope. | M21 |
| M23 | [Which contrast survives?](../science/swap.md#contrast-slope-and-blocks) | Integrate the hidden parity weights over the first marked slot. | M22 |
| M24 | [Why use blocks?](../science/swap.md#contrast-slope-and-blocks) | Differentiate the coherence of K cycles and bound its remaining contrast. | M23 |
| M25 | [Who enforces the deadline?](../science/swap.md#a-hard-deadline-and-a-hard-intervention-count) | Use exponential waiting tails to bound unfinished runs. | M24 |
| M26 | [Does deadline bias matter?](../science/swap.md#a-hard-deadline-and-a-hard-intervention-count) | Bound the signed slope removed by the fair-bit replacement. | M25 |
| M27 | [How much information remains?](../science/swap.md#a-hard-deadline-and-a-hard-intervention-count) | Use the sum of Y signs and charge every interrupted run. | M26 |
| M28 | [How does independent loss differ?](../science/proof.md) | Isolate an unobserved Poisson process by thinning. | M27 |
| M29 | [Why is a path upper bound valid?](../science/proof.md) | Replace hidden dephasing by independent Gaussian increments. | M28 |
| M30 | [What explains the separation?](../science/proof.md) | Compare thinning with the [intervention bound](https://github.com/GoGoKo699/Finite-Cadence-Quantum-Metrology/blob/bf415b5775bc2e0597960728e21dda19dbd02f7c/science/detector_bound.md) and explain the role of the clock. | M29 |

[Overview](../README.md) · [Bibliography](../references/RELATED_WORK.md) · [Worked check](../verification/check.py)

<a name="global-frequency"></a>

## From timestamped swaps to global precision

Suppose two candidate frequencies differ by many phase wraps in the longest block. How can an instrument distinguish them without knowing the frequency to start with?

**Solution.** First restrict the frequency with short blocks. After each subsequent slot subtract the current center by a known Z rotation, so the physical evolution depends on the residual. Use the long block only over its monotone interval. A short-block failure is costly and needs more repetitions than a late failure.

[Full argument](../science/global-frequency.md) · [Check the calculation](../verification/check_global_frequency.py)
