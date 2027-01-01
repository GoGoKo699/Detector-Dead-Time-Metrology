# Frequency sensing with detector dead time

**How much information can a delayed timestamp recover?** One noisy qubit can attain order T² Fisher information at zero frequency even though its detector misses half the flips in the long run. The price is order T² interventions and noiseless storage. With a smaller intervention budget M the optimal information has order min{M,T²}.

The sensor accumulates Z phase and suffers unit-rate Poisson Z flips. A registered flip gives an exact timestamp one time unit later. The detector is blind during that unit. Missed flips leave its recovery time unchanged. The elapsed budget T includes every wait.

## Let the flip store the qubit

Each slot couples the sensor to the exchange symmetry of the current logical qubit and a fresh blank. At zero frequency a flip swaps the logical state into that blank. Once the timestamp arrives, retrieve the corresponding slot. A second flip in the same slot can undo the transfer. The [channel calculation](science/swap.md) averages over this hidden possibility and keeps every readout.

| Goal at zero frequency | Interventions on every run | Storage used by this construction |
|---|---|---|
| Order T√T information | O(T√T) | O(√T) qubits |
| Order T² information | O(T²) | O(T) qubits |

[Finite-Cadence Quantum Metrology](https://github.com/GoGoKo699/Finite-Cadence-Quantum-Metrology/blob/bf415b5775bc2e0597960728e21dda19dbd02f7c/science/detector_bound.md) proves the matching intervention bound for adaptive strategies by keeping the detector clock and tracing out hidden parity. The [independent-miss comparison](science/proof.md#independent-misses) explains why independent losses at the same efficiency allow only order T information.

These statements assume ideal instantaneous controls. The storage figures are sufficient amounts. The theorem concerns local information and leaves global frequency estimation, noisy storage and finite gate speeds open.

## Read the argument

- [Delayed SWAP retrieval, exact slope and hard deadline](science/swap.md)
- [Renewal model and the earlier binary check for general fixed delays](science/model.md)
- [Projection proof and independent thinning](science/proof.md)
- [Learning guide and 30 milestones](learning/README.md)
- [Related work and bibliography](references/RELATED_WORK.md)
- [Reading routes for language models](llms.txt)

## Reproduce the examples

Use Python 3.11 or later with NumPy. From the repository root run

~~~sh
python3 verification/check_swap.py
python3 verification/check.py
~~~

For five slots of width 0.1 the first check gives contrast 0.981278 and Y slope 0.203177. Always keeping the original qubit gives contrast 0.621859. The second check covers the binary projection code.

## From timestamped swaps to global precision

Timestamp feedback and progressively longer coherent blocks attain the optimal worst-case squared frequency error of order max(1/M,1/T²) on any fixed bounded band with hard time and intervention caps.

[Derivation and scope](science/global-frequency.md) · [Worked example](learning/README.md#global-frequency) · [Finite check](verification/check_global_frequency.py)

## Purpose and contact

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
