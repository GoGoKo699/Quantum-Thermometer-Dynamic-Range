# Two geometric thermometers

## Closely spaced gaps

For 1 ≤ L ≤ n put a_i at the n midpoints of equal bins of width h=(L+2√L)/n on [−√L,L+√L]. Prepare independent equilibrium spins with gaps exp(a_i) and read all excitation bits. Compute the total observed energy E. Estimate x by the unique solution of U(x)=E, clipping to 0 or L for energies outside the achievable mean interval. Monotonicity is strict by positive variance.

Uniformly in x, I(x)=Σ f(a_i−x) ≥ c n/L. Indeed h ≤ 3. For h ≤ 1 the interval [x−1,x+1] contains at least floor(2/h) midpoints and f is positive on [−1,1]. For h > 1 a nearest midpoint lies within 3/2 and n/L ≤ 3. In the growing dense regime

    I(x) = (1+o(1)) n ln 2 / L

uniformly. The midpoint approximation to hI costs at most h ∫|f′| by summing the variation on each bin. The missing tails are bounded by the area outside [−√L,√L]. Both errors vanish, and h is asymptotic to L/n. The end guards matter because even the coldest and hottest temperatures must see the full curve.

For y > x, an estimate at or above y requires E ≥ U(y). For y < x use the opposite inequality. Exponential tilting from Pₓ to Pᵧ gives a Chernoff bound exp(−D(Pᵧ ∥ Pₓ)) for either event. The log likelihood ratio is affine in E with the correct slope and equals D at U(y). Differentiating in y gives

    D(Pᵧ ∥ Pₓ) = ∫ from x to y of I(s)(exp(s−x)−1) ds
                ≥ c′ (n/L) min(|y−x|², |y−x|).

For negative displacements both the orientation and the integrand reverse sign. The scalar integral at displacement z is exp(z)−1−z. Integrating the two tail bounds against 2u du proves risk O(L/n) since n/L ≥ 1.

For the sharp constant set δ=(L/n)^(1/4). At |estimate−x| ≤ δ, the derivative U′ along the segment is uniformly (1+o(1)) exp(x) I(x). Clipping implies the change in U is at most |E−U(x)|. Hence the contribution on this event is bounded by (1+o(1)) Varₓ(E)/(exp(2x)I(x)²) = (1+o(1))/I(x). The complement costs o(L/n) by the same tail integral from δ, including δ² times the tail probability. Together with the lower bound this proves optimality.

## Widely spaced gaps

When h=L/n ≥ 1 use log gaps jh for 1 ≤ j ≤ n. Return h times the highest excited index, default zero. Let m=floor(x/h). Every j ≤ m excites independently with probability at least 1/(1+e). If the reported index is at least r steps below m, at least r such spins are silent. This probability decays geometrically in r. For overshoot by r ≥ 1, the union bound gives at most Σ_{s≥r} exp(−exp(s−1)), since x < (m+1)h. Both index errors have bounded second moments. The extra rounding displacement is at most h, so risk is O(h²), including at the endpoints.

As an example, at x=2h on a grid of three spins, the second spin fires with probability 1/(1+e). Failure to see that spin can move the reading by a whole grid interval. The sparse guarantee controls the number of such intervals missed.

---

[Two obstructions to precise thermometry](proof.md) · [Learning route](../learning/README.md) · [References](../references/RELATED_WORK.md)
