# How wide a range can a quantum thermometer cover?

Build an n-spin thermometer before learning the temperature. Prepare it in equilibrium once. If the allowed interval for ln T has width L ≥ 1, the smallest possible worst-case mean squared log error is **Θ(L/n + (L/n)²)**, even allowing interactions and joint measurements.

| Range | Design | Error |
|---|---|---|
| 1 ≤ L ≤ n | Independent spins with padded geometric gaps, invert the mean energy | O(L/n) |
| L tends to infinity with L/n tending to zero | Same design | (1+o(1)) L/(n ln 2), optimal including the constant |
| L ≥ n | Read the largest excited gap on an unpadded geometric grid | O((L/n)²) |

For one equilibrium spin, shifting its gap just shifts a sensitivity curve of area ln 2. A geometric progression spreads the available sensitivity across the log interval. Once the gaps become too sparse, resolving the empty space between them is the limiting problem.

This counts spins, with no bound on the gap ratio, energy resolution or equilibration time. The measurement uses no adaptive redesign.


**[A cap on total energy width](science/width.md)** — In units of the hottest temperature, the spectral width must grow at least as fast as n/L to keep the dense-grid order of accuracy.

## Read the argument

1. [A finite information budget](science/equilibrium.md)
2. [Two obstructions to precise thermometry](science/proof.md)
3. [Two geometric thermometers](science/design.md)

[Learning route and 30 milestones](learning/README.md) · [Sources and scope](references/RELATED_WORK.md) · [Reading guide](llms.txt)

## Reproduce the checks

Run [the test program](verification/check.py) from the repository root with Python 3.10 or later and the standard library.

~~~sh
python3 -B verification/check.py
~~~

The check sums exact outcome probabilities on a six-spin grid and compares log-information at both boundaries of a dense padded grid with its information area. It is a finite diagnostic of the inverse and guard intervals.

## What one temperature reading buys the next

For two batches of n independent equilibrium spins with one feedback step, the minimax squared log error has order 1/n + L/n² + (L/n²)² on an interval of log width L ≥ 1.

[Proof and scope](science/second-batch.md) · [Reproduce the calculation](verification/README.md#second-batch)

## Purpose and contact

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
