# Learning route · How wide a range can a quantum thermometer cover?

## From the source to the problem

Mohammad Mehboudi, Anna Sanpera and Luis A. Correa, [*Thermometry in the quantum regime. Recent theoretical progress*](https://arxiv.org/pdf/1811.03988v3), arXiv version 3, 2019.

Sections 2.1–2.2 and 3.1–3.2 introduce temperature estimation and equilibrium information. Replace T with x=ln T. The score acquires a factor T and Fisher information a factor T², so heat capacity in natural units equals I(x). At gap equal to T a spin has excitation chance 1/(1+e). Moving the gap translates this observation along x. The added problem is to spend the total information area across a whole range and control large errors of a single estimate.

## Thirty milestones

Local sensitivity explains the available budget. A global lower bound and two actual decision rules are required to turn it into a risk theorem. The first 11 build the background. The remaining 19 develop the argument. Read each step after the one above it. The links give the derivations and any additional dependencies.

### Background and preliminaries

**M01 · What is one observation?** Fix a single equilibrium preparation. [A finite information budget](../science/equilibrium.md)

**M02 · Why take logarithms?** Express multiplicative errors in additive units. [A finite information budget](../science/equilibrium.md)

**M03 · Which range matters?** Set the lower endpoint by the energy unit. [A finite information budget](../science/equilibrium.md)

**M04 · What does a level contribute?** Write its Boltzmann probability. [A finite information budget](../science/equilibrium.md)

**M05 · Can a collective measurement reveal more?** Condition on an energy eigenvector. [A finite information budget](../science/equilibrium.md)

**M06 · How do degeneracies enter?** Remove the temperature-independent label. [A finite information budget](../science/equilibrium.md)

**M07 · What is the score?** Center the energy and divide by temperature. [A finite information budget](../science/equilibrium.md)

**M08 · Why is energy monotone?** Differentiate the mean using the score. [A finite information budget](../science/equilibrium.md)

**M09 · What controls the area under information?** Express its integral as entropy change. [A finite information budget](../science/equilibrium.md)

**M10 · How does a spin shift sensitivity?** Substitute the log gap in its excitation law. [A finite information budget](../science/equilibrium.md)

**M11 · What must a design accomplish?** Distribute finite area across an unknown temperature scale. [A finite information budget](../science/equilibrium.md)

### Narrative and innovation

**M12 · Can bias evade the lower bound?** Pair a joint score with the estimation error. [Two obstructions to precise thermometry](../science/proof.md)

**M13 · Why taper the endpoints?** Cancel the boundary term by a smooth prior. [Two obstructions to precise thermometry](../science/proof.md)

**M14 · How is the constant recovered?** Reduce the excess prior height without large derivative cost. [Two obstructions to precise thermometry](../science/proof.md)

**M15 · What does a sparse interval imply?** Pigeonhole the entropy increments. [Two obstructions to precise thermometry](../science/proof.md)

**M16 · Why does small entropy gain limit a decision?** Bound the relative entropy between its endpoints. [Two obstructions to precise thermometry](../science/proof.md)

**M17 · What is a missed interval worth?** Translate two-point error into squared log loss. [Two obstructions to precise thermometry](../science/proof.md)

**M18 · How should gaps be spaced?** Place a uniform grid in log energy. [Two geometric thermometers](../science/design.md)

**M19 · Why extend beyond the range?** Protect both endpoints against a missing half curve. [Two geometric thermometers](../science/design.md)

**M20 · How many nearby gaps suffice?** Bound information below at finite mesh. [Two geometric thermometers](../science/design.md)

**M21 · Why is the dense constant uniform?** Control both quadrature and missing tails. [Two geometric thermometers](../science/design.md)

**M22 · Which scalar can be inverted?** Use strictly increasing mean energy. [Two geometric thermometers](../science/design.md)

**M23 · How does clipping help?** Relate estimates crossing a point to energy tails. [Two geometric thermometers](../science/design.md)

**M24 · How does a Gibbs tilt work?** Evaluate the likelihood at the crossing energy. [Two geometric thermometers](../science/design.md)

**M25 · Why is the tail asymmetric?** Integrate the exponential displacement in both directions. [Two geometric thermometers](../science/design.md)

**M26 · Where is linearization accurate?** Compare derivatives on a shrinking interval. [Two geometric thermometers](../science/design.md)

**M27 · Which identity sets the sharp risk?** Substitute the exact energy variance. [Two geometric thermometers](../science/design.md)

**M28 · What if the mesh is wide?** Use the largest excited index instead of inverse interpolation. [Two geometric thermometers](../science/design.md)

**M29 · Why is its index error bounded?** Contrast missed hot spins with excited cold spins. [Two geometric thermometers](../science/design.md)

**M30 · Where does the crossover occur?** Combine both obstructions with the two covered regimes. [Two geometric thermometers](../science/design.md)

[Overview](../README.md) · [Research sources](../references/RELATED_WORK.md) · [Finite checks](../verification/check.py)


**Apply the final milestone.** Compare a bound on the largest gap with a bound on the sum of gaps. [Check the argument](../science/width.md).

## What one temperature reading buys the next

Can feedback square the usable temperature range? Condition on the entire first transcript. Compare the peak mass of each second-stage likelihood with that of the first.

[Starting result](../science/equilibrium.md) · [Solution](../science/second-batch.md) · [Finite example](../verification/check_second_batch.py)
