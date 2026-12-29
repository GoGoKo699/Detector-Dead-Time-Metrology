# Frequency sensing with detector dead time

**Does the fraction of recorded phase flips determine the scaling of a frequency measurement?** A counter that goes blind after each registered flip permits at least order T√T local Fisher information in elapsed time T. Independent misses at the same long-run efficiency allow only order T.

A sensor accumulates Z phase and suffers unit-rate Poisson Z flips. Each registered flip carries an exact timestamp delivered after a fixed positive delay. A registered flip starts a known, nonextending blind interval at least as long as the delay. Fast code checks can interrupt an exposure before the report arrives. A noiseless qubit stores the result until the detector recovers.

| Resource | Use |
|---|---|
| Time | T including waits and storage |
| Check count | O(T²), with instantaneous ideal control |
| Readout | A single binary measurement at zero frequency |

The lower bound does not settle the best exponent. Unknown recovery times, finite-speed controls and uniform estimation over a frequency interval remain outside the guarantee.

## Read the argument

- [A renewable sensing window](science/model.md)
- [Why a delayed timestamp repairs a missed flip](science/proof.md)
- [Learning guide and 30 milestones](learning/README.md)
- [Related work and bibliography](references/RELATED_WORK.md)
- [Reading routes for language models](llms.txt)

## Reproduce the example

Use Python 3.10 or later with NumPy. From the repository root run

~~~sh
python3 verification/check.py
~~~

For h=½ and T=10⁶ the one-cycle scaled contrast loss is about 0.377 and slope divided by a is about 0.394. Double correction reduces contrast to about 0.214. The finite transfer checks the correction rule, leaving the deadline and converse to the proof.

## Purpose and contact

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
