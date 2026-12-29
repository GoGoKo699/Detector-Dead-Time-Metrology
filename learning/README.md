# Learning guide · Frequency sensing with detector dead time

## Bridge from the literature

Read [Matteo G. A. Paris, *Quantum estimation for quantum technology*](https://arxiv.org/pdf/0804.2981v3), arXiv:0804.2981v3, §2 on classical and quantum Fisher information.

Use the parameter λ in the review as ω and the measured distribution as the final two-outcome law. With mean y the probabilities are (1±y)/2, so at y=0 their information is the square of the local slope. The review explains why this is measurement-specific. The timing rule, the signed branch sum and the comparison by Gaussian simulation are additional arguments here.

## Map of the argument

The first ten steps set the clock, noise and measurement model. The longer second phase tracks phase and probability separately through a random number of hits. The prerequisite column gives the preceding step in a cumulative route. The linked questions point to the relevant scientific account. The closing steps combine the separate estimates into the physical conclusion.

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
| M17 | [How large is an odd-slot slope?](../science/proof.md) | Divide its phase derivative by the small survival amplitude. | M16 |
| M18 | [When does a timestamp repair parity?](../science/proof.md) | Distinguish an earlier hidden hit from the flag itself. | M17 |
| M19 | [What spoils a one-hit explanation?](../science/proof.md) | Bound repeated hits by a slot factorial moment. | M18 |
| M20 | [How costly are two hidden odd slots?](../science/proof.md) | Combine check survival with independent arrivals. | M19 |
| M21 | [Which contrast survives?](../science/proof.md) | Turn a residual Z probability into signed coherence. | M20 |
| M22 | [Where does useful signal arise?](../science/proof.md) | Lower bound the slope using an entire hit-free window. | M21 |
| M23 | [Can wrong signs overwhelm the signal?](../science/proof.md) | Compare the pathwise slope bound with the bad mass. | M22 |
| M24 | [How do cycles compose?](../science/proof.md) | Differentiate the product of complex coherence multipliers. | M23 |
| M25 | [Who enforces the deadline?](../science/proof.md) | Use exponential waiting tails to bound unfinished runs. | M24 |
| M26 | [Does deadline bias matter?](../science/proof.md) | Bound the signed slope removed by the fair-bit replacement. | M25 |
| M27 | [How much information remains?](../science/proof.md) | Square the conditional-readout mean derivative after averaging. | M26 |
| M28 | [How does independent loss differ?](../science/proof.md) | Isolate an unobserved Poisson process by thinning. | M27 |
| M29 | [Why is a path upper bound valid?](../science/proof.md) | Replace hidden dephasing by independent Gaussian increments. | M28 |
| M30 | [What explains the separation?](../science/proof.md) | Combine the endpoint statistic and the recovery schedule with their costs. | M29 |

[Overview](../README.md) · [Bibliography](../references/RELATED_WORK.md) · [Worked check](../verification/check.py)
