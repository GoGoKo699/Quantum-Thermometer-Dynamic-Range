# Two obstructions to precise thermometry

**Theorem.** With the preceding minimax convention, risk is bounded above and below by absolute positive constants times L/n+(L/n)². If L grows and L/n vanishes, the ratio of optimal risk to L/(n ln 2) tends to one. The upper bounds are given by the [explicit thermometers](design.md).

## An averaged score inequality

Take a differentiable prior density w on the interval, zero at both ends. The joint score of energy and parameter has mean square

    ∫ w I + J(w),      J(w)=∫ (w′)²/w.

Its pairing with the estimation error has expectation one by integration by parts. This remains true for a randomized decision because the added randomness is independent of x given energy. Cauchy gives risk at least 1/(n ln 2 · max w + J(w)). This is the van Trees argument. The normalized sine-square prior (2/L) sin²(πx/L) gives J=4π²/L² and hence a lower bound of order L/n.

For L > 4, instead use a plateau of height 1/(L−b), b=√L, with each edge of width b tapered by sin²(πs/(2b)), s the distance to the nearer endpoint. Integration gives total mass one and J=π²/(b(L−b)). Substitution gives the lower constant (1−o(1)) L/(n ln 2). This argument places no local unbiasedness constraint on the estimator.

## A bin with little entropy change

Partition [0,L] into n equal intervals. For some pair of adjacent endpoints x < y the entropy increase is at most ln 2. Direct substitution in relative entropy gives

    D(Pₓ ∥ Pᵧ) = S(y)−S(x)−exp(−y)(U(y)−U(x)) ≤ ln 2.

Monotonicity of U gives the sign. By Pinsker the total variation distance is at most √(ln 2 / 2). Turning any estimate into a nearest-endpoint decision, each error costs at least (L/(2n))² in squared loss. The equal-prior testing error is at least (1−√(ln 2 / 2))/2. Thus worst-case risk is Ω((L/n)²). The larger of the two lower bounds controls half their sum.

---

[A finite information budget](equilibrium.md) · [Two geometric thermometers](design.md) · [References](../references/RELATED_WORK.md)
