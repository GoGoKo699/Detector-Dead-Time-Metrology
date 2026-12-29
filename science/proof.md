# Why a delayed timestamp repairs a missed flip

## Branch amplitudes

Fix the Poisson trajectory. Write s for slot parity, C=cos(ωu/2), S=sin(ωu/2). Since Z commutes with the signal, the no-flag Kraus operator in the code is

    D_s C − i D_(1−s) S,      D_0=I,  D_1=a ZL.

The flag operator after recovery is √(1−a²) times C I for odd parity and −i S I for even parity. All branch probabilities are independent of the logical state and have zero derivative at zero. A branch impossible at zero contributes zero derivative to the output density matrix. Thus the histories can be weighted at zero even when computing the first derivative.

An even no-flag slot has phase slope au at zero. An odd no-flag slot has probability a² at zero and, after factoring out ZL, slope u/a. A flag has zero slope. These statements follow by differentiating the diagonal entries and taking the relative phase between the two basis states. Corrections commute with these rotations.

## Contrast and slope of one cycle

At zero, a residual logical Z needs either some slot with two or more hits or at least two unflagged odd slots. Indeed with distinct single hits, the first flagged hit ends exposure. A unique earlier unflagged hit is reported and corrected, even when the next hit produced a flag. A first hit in the flag slot has already been reversed by V†.

The first exceptional event has probability at most Ku²/2 by Poisson factorial moments. For the second, sum over pairs of slots. Each selected slot must have a hit and avoid its flag, at cost at most ua². Dropping the condition that both slots are reached can only enlarge this bound, using independent hypothetical check coins at zero. Consequently

    p_bad ≤ h²/(2K) + h²a⁴/2 = O(1/T).

Let v be the real equatorial contrast multiplier at zero and b its signed Y slope from a logical + input. Write σ=±1 for residual parity sign and L for the sum of phase slopes along a history. Then v=Eσ ≥ 1−2p_bad and b=E(σL). The no-hit window contributes e^(−h)ah. Every path has 0 ≤ L ≤ h/a. Therefore

    b ≥ e^(−h) ah − (h/a) p_bad = Ω(a).

No information from postselection was used. Correcting a mark in a coincident flag slot would reverse a good history and incur a constant loss.

## Fixed elapsed time

In the unrestricted renewal process the independent equatorial multipliers multiply. Thus the m-cycle derivative equals m b v^(m−1). The contrast factor stays bounded away from zero since m=O(T) and v ≥ 1−O(1/T). For any sufficiently small fixed positive λ the overrun probability is bounded by

    exp(−λT) [exp(λd)/(1−λ)]^m = exp(−Ω(T)).

Conditioning on cycle lengths can bias phase slopes. To remove overruns directly, extend each path hypothetically to m cycles. The overrun event depends only on Poisson times. The absolute derivative lost on replacing overruns by a fair bit is at most (mh/a) times the overrun probability, by the pathwise bound. At zero every branch has zero mean Y. For a fair-at-zero binary readout the Fisher information is the squared derivative of its mean. This gives Ω(m²a²)=Ω(T√T).

## Independent misses

Independent thinning decomposes the process into independent visible and hidden Poisson processes. Give all visible hits immediately to the controller. They may be simulated with independent coins and known Z kicks. The remaining channel over time t damps off-diagonal entries by exp(−2rt) while rotating by ωt. The same channel follows by applying a random Z rotation of angle ωt+2√r W_t, where W is standard Brownian motion.

Independent increments reproduce the channel between arbitrary controls, including adaptive timing, by conditioning on past records. Equivalently, expose the complete drifted Brownian path of duration T to a simulator. It generates any protocol output using a parameter-independent stochastic map of that path and independent ancillary randomness. This argument covers finite control sequences and their operational limits via the same path experiment. Conditioned on its endpoint the Brownian bridge is independent of ω. The endpoint has mean ωT and variance 4rT. Its information T/(4r) bounds the information of every output by data processing.

The separation comes from locating the beginning of each blind period. The code tolerates the delay until that location becomes available. A detector whose blind time restarts on ignored hits would remove the known renewal boundary.

[Model](model.md) · [Finite check](../verification/check.py) · [Learning guide](../learning/README.md) · [References](../references/RELATED_WORK.md)
