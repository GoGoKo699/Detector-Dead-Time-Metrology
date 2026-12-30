# Related work · Frequency sensing with detector dead time

## Starting point

[Matteo G. A. Paris, *Quantum estimation for quantum technology*](https://arxiv.org/pdf/0804.2981v3), arXiv:0804.2981v3, §2 on classical and quantum Fisher information. [Source bridge](../learning/README.md).

## What the clock adds

The [SWAP protocol](../science/swap.md) uses ordinary operator sums and partial trace as developed in Nielsen and Chuang, *Quantum Computation and Quantum Information*, 10th Anniversary Edition, §§8.2–8.3 and 10.3. The delayed choice of the retained memory, the positive-even branch slope and the paid block construction use the renewal model here.

[Finite-Cadence Quantum Metrology](https://github.com/GoGoKo699/Finite-Cadence-Quantum-Metrology/blob/bf415b5775bc2e0597960728e21dda19dbd02f7c/science/detector_bound.md) supplies the adaptive upper bound. Its [unmonitored analysis](https://github.com/GoGoKo699/Finite-Cadence-Quantum-Metrology/blob/6ac4a8cc8df74a1185dc39778e2f10229766dece/science/cadence_budget_converse.md) illustrates how an environment rotation bounds cumulative information. With a detector one has to leave the timestamp accessible, preserve the next recovery time and bound even a wait that ends in response to earlier reports.

## Scientific references and distinctions

- F. Albarelli et al., [Restoring Heisenberg scaling in noisy quantum metrology by monitoring the environment](https://arxiv.org/abs/1803.05891). Environmental monitoring and imperfect detection motivate the efficiency comparison. Here the lost fraction arises from a renewal process.
- P. Warszawski and H. M. Wiseman, [Quantum Trajectories for Realistic Photodetection I](https://arxiv.org/abs/quant-ph/0206125). Detector dynamics can change the conditional record. The nonextending counter here is an idealized classical instrument.
- K. Wan and R. Lasenby, [New bounds on adaptive quantum metrology under Markovian noise](https://arxiv.org/abs/2108.11390). Independent residual dephasing belongs to the parallel-noise regime. The Brownian path argument gives a direct bound in this commuting case.

[Structured bibliography](sources.json) · [Statement](../science/model.md) · [Proof](../science/proof.md)
