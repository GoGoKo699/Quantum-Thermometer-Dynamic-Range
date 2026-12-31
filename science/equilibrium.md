# A finite information budget

Set the lower temperature to one by choosing units and set the Boltzmann constant to one. Let x=ln T range over [0,L]. A design is a fixed Hermitian H on n qubits followed by any measurement on one Gibbs preparation and a real estimate of x. The loss is the square of the estimation error. Clipping to [0,L] cannot increase it. Minimize the supremum of the expected loss over x. The design may depend on n and L.

In an eigenbasis the probabilities are proportional to exp(−E exp(−x)), with repeated energies counted according to multiplicity. Every measurement is a classical randomized postprocessing of the eigenbasis outcome, since all these states are diagonal in that basis. The energy alone is sufficient as the conditional degeneracy label is uniform.

Let U be mean energy, S entropy in nats and I Fisher information in x. Differentiating the log probability gives score exp(−x)(E−U). Hence

    I(x) = exp(−2x) Varₓ(E),     U′(x) = exp(x) I(x).
    S(x) = ln Z(x) + exp(−x) U(x),    S′(x) = I(x).

In particular ∫₀ᴸ I(x) dx ≤ n ln 2 for every Hamiltonian. For a single spin with gap exp(a), P(excited)=1/(1+exp(exp(a−x))). Its information is f(a−x) with

    f(z) = exp(2z) exp(−exp z) / (1+exp(−exp z))².

The full area of f is ln 2 by the entropy change from the ground state to a uniform bit. The left tail decays exponentially, the right tail faster, and f has integrable derivative. A bank of spins therefore adds translated copies of one integrable curve.

---

[Overview](../README.md) · [Two obstructions to precise thermometry](proof.md) · [References](../references/RELATED_WORK.md)

## What one temperature reading buys the next

For two batches of n independent equilibrium spins with one feedback step, the minimax squared log error has order 1/n + L/n² + (L/n²)² on an interval of log width L ≥ 1. See the [derivation and assumptions](second-batch.md).
