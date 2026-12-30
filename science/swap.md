# Recovering the qubit at the first reported slot

A recorded flip can put the quantum state somewhere safe before the controller even learns that it happened. Give each slot its own blank memory qubit. Encode the **exchange symmetry** of that qubit and the current logical qubit into the sensor. A phase flip then acts as a SWAP. The detector supplies an address after a delay.

## Result and resources

Use the [renewal model](model.md) with unit rate, unit delay and unit nonextending dead time. One sensor has Hamiltonian ωZ/2. All other qubits are noiseless. Between instantaneous, parameter-independent interventions there is no control. The detector runs continuously, including through storage. Classical timing choices can depend on available records. All time and intervention limits hold on every run.

Let F*(T,M) be the supremum of classical Fisher information at zero over these protocols in elapsed time T with at most M interventions. For large T and M, uniformly in their relative size,

```math
F^*(T,M)=\Theta\!\left(\min\{M,T^2\}\right).
```

This page proves achievability. The [adaptive converse](https://github.com/GoGoKo699/Finite-Cadence-Quantum-Metrology/blob/bf415b5775bc2e0597960728e21dda19dbd02f7c/science/detector_bound.md) bounds information even if the controller uses every available record. Its proof retains the residual detector clock. The construction here improves the [binary projection protocol](proof.md) in the unit case by using more storage. It makes no claim about global estimation or a fixed memory cap.

## What a live mark tells us

Start a slot of width u at a live boundary. If the first mark occurs at offset t, let r=u−t. The registered flip contributes one. Further flips during r are hidden and Poisson, so for u at most one the probability of **odd total parity** is

```math
p(t)=\frac{1+e^{-2r}}2.
```

In the earlier [projective code](model.md#code-and-timing), at zero a flag certifies odd parity. With no flag the unnormalized weights of a logical Z and identity are respectively p(t)a² and 1−p(t). For a²=u and r between u/2 and u these are both of order u. Even the better sign guess has conditional error bounded away from zero on that branch. Across a fixed window its contribution has order u, too large to assume constant contrast over order T cycles at u=T^(−1/2). This diagnostic concerns that local decision rule.

## Make the swap physical

Write B for the logical qubit and A for the next fresh qubit in state zero. Let W exchange B and A, with projectors P±=(I±W)/2. The sensor starts in zero. Apply the same unitary before and after the slot, with sensor first,

```math
C=I\otimes P_+ + X\otimes P_- .
```

Here X denotes Pauli X. The antisymmetric component sets the sensor bit to one. With θ=ωu/2 and total slot parity s, applying C after the physical evolution returns the sensor to zero. On B and A the net operator is

```math
e^{-i\theta}P_+ + (-1)^s e^{i\theta}P_-
= W^s(\cos\theta\,I-i\sin\theta\,W).
```

The exchange bit stays coherent and is uncomputed. No measurement of s is available. This realizes the signal and noise with the same physical sensor. A constant number of fixed-size gates per slot suffices.

## Carry the clock through readout

At a live start expose K slots of width u with h=Ku between 1/4 and 1/2. Use a separate blank for each slot and keep them. Store all outputs after h. If X is the first hit time measured from this live start, its report arrives at X+1, exactly the next live boundary. Wait even when the whole window was empty. The idle sensor in zero only picks up an irrelevant phase. Its jumps still operate the detector.

* If X is in slot j, keep the jth blank as the new logical qubit.
* If X exceeds h, keep B.

Trace out all other qubits. Reuse the storage at the next live boundary. Slot endpoints can use any consistent convention since a Poisson arrival there has probability zero. No further registered event is possible within the window. Later **hidden** flips still act during any remaining exposures. The detector is never reset by a gate, a discard or a fresh logical preparation.

## Exact transfer with a visible syndrome

Work relative to the all-zero state. An initial logical one is a single excitation, conserved by every slot. For a fixed path write G for its amplitude in the selected output relative to the phase of the vacuum. Then the output matrix element ρ₁₀ is multiplied by G, and the excited population by |G|². Before the first hit the bus amplitude picks up a factor exp(iθ) cos θ per slot. No later slot touches the jth blank, even before the controller learns the timestamp. Their vacuum phases cancel. With c=cos θ the result is

```math
\begin{aligned}
G_{\rm empty}&=e^{iK\theta}c^K,\\
G_{j,\rm odd}&=e^{ij\theta}c^j,\\
G_{j,\rm even}&=-i e^{ij\theta}c^{j-1}\sin\theta .
\end{aligned}
```

The even line requires a **positive even** count in the marked slot. It has zero value and a negative imaginary slope at zero. Replacing a timestamp by a known odd parity misses both effects.

For an explicit syndrome, measure whether all discarded qubits are zero after routing. For vacuum the fixed-path Kraus matrix is diag(1,G). The other outcome transfers leaked population to logical zero. Given the timestamp, let bars denote averaging over the two hidden cases with probabilities p(t) and 1−p(t). The vacuum probability and conditional coherence are

```math
P_0=\rho_{00}+\rho_{11}\,\overline{|G|^2},
\qquad
(\rho_{10})_{0}=\rho_{10}\,\overline G/P_0
```

whenever P₀ is positive. For a plus input at zero the posterior odd probability given vacuum is 2p/(1+p), generally below one. The protocol keeps both outcomes and can omit this measurement entirely. The unconditional multiplier is the average of G, even when previous cycles changed the populations.

## Contrast, slope and blocks

Put q=exp(−u). Integrate the first-hit density exp(−t) against p(t) and 1−p(t) on the slot. This gives odd weight wₒ=(1−q²)/2 and positive-even weight wₑ=(1−q)²/2. Multiply both by q^(j−1) to reach slot j. The empty window has probability exp(−h). For the cycle multiplier g=E G, write v=g(0) and b=Im g′(0). Thus

```math
\begin{aligned}
v &= 1-(1-e^{-h})(1-q)/2,\\
2b &= h e^{-h}+ u\sum_{j=1}^{K}q^{j-1}(j w_o-w_e).
\end{aligned}
```

Every summand is nonnegative, so b is bounded below by a positive constant. Also 1−v ≤ h/(2K). Thus v^(K−1) stays bounded below. For example, K=5 and h=1/2 give v≈0.981278 and b≈0.203177. Always keeping B instead gives contrast about 0.621859.

Start a block in plus, pass the state through K complete cycles and measure logical Y. Successive complete cycles are independent by Poisson renewal at X+1. In an unrestricted run the Y sign is fair at zero and its mean has slope K b v^(K−1). A single long interrogation would accumulate loss. Reinitializing after K cycles lets each block contribute order K² information.

## A hard deadline and a hard intervention count

Plan L blocks with m=LK ≤ T/4. Stop at T and replace **all** answers by fresh fair signs on overrun. This includes any incomplete block. For the hypothetical complete schedule, durations are independent copies of 1+Exp(1). Markov's inequality for the exponential moment at 1/2 gives

```math
\Pr(\mathrm{overrun})\le e^{-T/2}(2e^{1/2})^m.
```

Conditioning on completion can bias slopes. Instead, for every fixed trajectory each cycle satisfies |G(0)| ≤ 1 and |G′(0)| ≤ h/2 by the three transfer formulas. The derivative of the sum of block means changes by at most mh/2 times the overrun probability. At zero even a fixed path gives independent fair signs, including the replacement rule. For their sum S the score inequality gives

```math
F(0)\ge \frac{(\partial_\omega\mathbb E S\vert_0)^2}
{\mathrm{Var}_0(S)}
\ge c_0 m^2/L = c_0 mK
```

for some constant c₀ positive and all large T. The statistic uses no hidden paths. The argument never treats an aborted shot as free.

At most a fixed constant times mK interventions occur on **every** run, including preparations, encoding, decoding, selection, discards, interrupted work and readout. Storage is K fresh qubits per cycle plus B and the sensor. Only one cycle's storage is needed at once.

* For the live-slot test take u=T^(−1/2), K=⌊√T/2⌋ and L=⌊T/(4K)⌋. Then h lies in the required interval for large T, and mK has order T^(3/2).
* For arbitrary hard caps take h=1/2. Let C₀ bound the cost per slot including overhead. Set N=min{⌊T/4⌋,⌊M/C₀⌋}, K=min{N,⌊M/(C₀N)⌋} and L=⌊N/K⌋. Then N/2 ≤ m ≤ N and C₀mK ≤ M. If the time cap binds, mK has order min{M,T²}. If the operation cap binds, K is at least one and m already has order M. This covers the quadratic endpoint with a single long block when K=N.

[Finite check](../verification/check_swap.py) · [Learning guide](../learning/README.md) · [Scientific comparisons](../references/RELATED_WORK.md) · [Overview](../README.md)
