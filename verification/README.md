# Reproduce the finite checks

Use Python 3.11 or later from the repository root. Install numpy in the active Python environment.

~~~sh
python3 verification/check_swap.py
python3 verification/check.py
~~~

[SWAP checks](check_swap.py) reconstruct the physical encoding, enumerate five-slot parity paths at zero and nonzero frequency, integrate the marked-slot likelihoods and compare a finite difference with the [analytical slope](../science/swap.md). The bus-only control should lose more contrast. The hard deadline and adaptive upper bound require separate arguments.

The [binary projection checks](check.py) test finite cases. The [proof](../science/proof.md) supplies the general argument. See the [overview](../README.md) for the physical scope.

## From timestamped swaps to global precision

[Proof](../science/global-frequency.md)

Run `python3 verification/check_global_frequency.py` from the repository root using Python 3.10 or later. The test averages over empty, odd and positive-even transfer cases and checks the local response, inversion interval and aggregate cost of a binary refinement schedule. The final line is `OK`. The finite test illustrates the argument. The general guarantee follows from the proof.
