# A renewable sensing window

A sensor has Hamiltonian ωZ/2. Work in units of the inverse flip rate. Flips form a unit-rate Poisson process, independent of ω and the control sequence, including during idle periods. The logical state can move to a noiseless memory while the sensor continues to experience jumps. Time T counts all such periods. Fast controls and auxiliaries are independent of ω.

The detector starts live. A hit at time s while live is timestamped and reported at s+ℓ. The detector is blind on the following time interval of length d, where 0 < ℓ ≤ d are fixed constants. Ignored hits leave the recovery time unchanged. Reports and local syndrome outcomes are different records. Only the former come from the detector.

A cycle runs from one live start to the next. Its duration is X+d for X exponentially distributed with mean one. The reported fraction converges to 1/(1+d) by the renewal law and the Poisson strong law. The detector therefore loses a positive fraction even for arbitrarily long T.

## Two access costs

For d=ℓ=1, the [SWAP construction](swap.md) uses a fresh storage qubit per slot. Together with the [adaptive upper bound](https://github.com/GoGoKo699/Finite-Cadence-Quantum-Metrology/blob/bf415b5775bc2e0597960728e21dda19dbd02f7c/science/detector_bound.md), it gives optimal local information of order min{M,T²} with a hard cap M on interventions. The binary projection construction below uses a different memory layout and allows general fixed d and ℓ.

## Binary projection result

For all sufficiently large T there is a hard-deadline protocol with O(T²) binary syndrome checks and ordinary classical Fisher information at ω=0 at least c(d,ℓ) T^(3/2), with c positive. The comparator independently reports each hit with probability 1/(1+d). For that detector every adaptive strategy has local information at most T/(4r), where r=d/(1+d) is the missed rate. Even immediate reports obey this upper bound.

The first statement is an existence result for one operating point. The second allows the full outcome record. Neither result converts a local error into a global frequency guarantee.

## Code and timing

Take a=T^(−1/4). Attach two orthogonal memory labels to two pure sensor states with Z means a and −a, respectively. For example their probabilities of sensor zero are (1+a)/2 and (1−a)/2. The labels make the encoded basis orthogonal. With P the code projector and ZL the logical Pauli,

    P Z P = a ZL,        (I−P) Z P = √(1−a²) V.

Here V is an isometry on the code because the squared residual is (1−a²)P. A flag projects onto its range and is reversed by V† there. The code subspace and the flag subspace exhaust the four dimensions.

Choose a fixed h strictly between 0 and ℓ. At each live start expose the code for at most h, divided into K=⌈T⌉ slots of length u=h/K. At the end of each exposed slot check P versus its complement. After a flag restore and park immediately. Otherwise park after slot K. Wait for the first registered hit and the resulting recovery, even if the hit comes after h.

**Correction rule.** Apply ZL once if the first registered hit lies in an exposed slot strictly before a flag, or in an exposed slot when there was no flag. If the hit and flag share a slot do nothing. Ignore registered hits after the exposure. This rule is causal because recovery occurs no earlier than the report. There cannot be a second registered hit during the window.

Initialize logical + and run m=⌊T/[2(1+d)]⌋ cycles. If the deadline prevents completion, return a fair independent bit. Otherwise measure logical Y. Every full cycle uses at most K checks, and even the interrupted cycle is included in mK.

[Continue to the proof](proof.md) · [Related work](../references/RELATED_WORK.md) · [Overview](../README.md)
