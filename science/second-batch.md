# What one temperature reading buys the next

[Overview](../README.md) · [Starting result](equilibrium.md) · [Finite check](../verification/check_second_batch.py)

Use two fresh batches at the same unknown log temperature x in [0,L]. After the first energy reading, choose the second set of gaps. Equilibration time, tuning precision and gap range are unrestricted. Each batch has n noninteracting two-level spins. No measurement can improve the information in the energy basis, even if a quantum memory bridges the batches, since one may generate the prepared diagonal states from that record. The choice of Hamiltonian is classical.

The minimax squared error has order

    1/n + L/n² + (L/n²)².

At L = n² the two readings attain bounded error. A single fixed Hamiltonian on 2n spins, even with interactions, has error of order n² by the [one-batch obstruction](proof.md).

## The first reading has limited reach

Condition on any independent random seed. Sort the first batch's eigenvectors by increasing energy. The probability of the jth is at most 1/j at every x. The sum of their individual peak probabilities is therefore at most 1+n ln 2. This argument works for arbitrary interactions.

Conditional scores have mean zero. The integrated Fisher information of the two readings is at most n ln 2 times (2+n ln 2), by applying the [entropy budget](equilibrium.md) separately to each possible second design and weighting by the first peak probabilities. The sine prior in the [score proof](proof.md) yields risk Ω(L/n²). Each independent spin also has bounded pointwise information, giving Ω(1/n). The latter argument makes no claim about interacting systems.

For the complete transcript the sum of peak probabilities is at most (1+n ln 2)² by multiplying the bounds down the tree. Under a uniform prior the chance of estimating x within distance u is at most 2u times this sum divided by L, by integrating about each possible answer. Taking u = L/[4(1+n ln 2)²] proves the squared-spacing term. All three bounds survive mixtures of designs.

## A bank that follows the first reading

Let q = max(1,L/n). Use the [geometric thermometer](design.md) for the first batch and call its estimate y. Its tails give Pr(|x−y| ≥ vq) ≤ C exp(−cv) for v ≥ 1. In the dense case this follows from the energy tail integral and in the sparse case from consecutive missed excitations below x and the summable superexponential excitation tails above x.

Split the second batch into a coarse locator and finer banks. Center cells of length q at y+jq for integers |j| ≤ J, with J = ceiling(A log(n+1)). At each center use ceiling(B log(n+1)) identical spins. For sufficiently large n these cost at most half the batch. Mark a center if its excited fraction exceeds the midpoint of the single-spin excitation probabilities at log gap offsets +1 and −1. Take the highest marked center, defaulting to the lowest center.

With probability at least 1−O(n⁻⁴), x is within Jq/2 of y and all centers farther than q from x are classified correctly. Choose A from the first tail and B by Hoeffding and a union bound. On that event the chosen center is within 2q of x. All choices below were prepared before observing the locator.

Allocate floor(c₀ n/(1+|j|)²) independent spins to the interval of width 6q about each center, with c₀ an absolute positive constant small enough for the budget. Use its one-batch geometric estimator, truncated to that interval. On the good event the selected interval contains x. Its conditional risk is bounded by a constant times

    q(1+|j|)²/n + q²(1+|j|)⁴/n².

The selected bank uses independent spins. The fourth moment of the good-event index is bounded by the first tail. Clip the final answer to [0,L]. Even a bad event contributes only O(L²/n⁴). This proves the upper bound, with bounded n covered by enlarging the constant and using the midpoint. All resource counts are per experiment.
