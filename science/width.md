# A cap on total energy width

In units of the hottest temperature, the spectral width must grow at least as fast as n/L to keep the dense-grid order of accuracy.

Keep the [single-preparation experiment](equilibrium.md) with L ≥ 1 and impose max E − min E ≤ W. Translate the ground to zero. Write w = W exp(−L) and h = L/n. Up to universal multiplicative constants the minimax squared log error is

    h + h² + B(w),
    B(w) = 1/w                              for w ≥ 1,
           min{L, 1 + log(1/w)}²             for 0 < w < 1.

Set B(0) = L². Interactions are allowed. Independent spins attain the orders. Width counts the sum of the gaps in this construction.

## The hot end

Retain both [unrestricted bounds](proof.md). Integrating U′(x) = exp(x) I(x) over the last log unit bounds the information area there by e w. The sine-square prior on this unit in the score inequality gives risk at least 1/(2 e w + 4π²). This covers w ≥ exp(−2).

For smaller w compare L with L−a for a = min{L, log(1/w)/2}. The log likelihood ratio has oscillation at most √w and straddles zero. Total variation is at most exp(√w)−1 < 1/2. Testing gives risk at least a²/16. Zero width gives no information.

## A grid that fits

For w ≥ 16 use m = min{n, floor(Lw/8)} spins with log gaps jL/m for j = 1,…,m. The remaining spins have zero gap. The width divided by exp(L) is at most 1/(1−exp(−L/m)) ≤ 1 + m/L ≤ w. For mesh q = L/m ≥ 1 use the [largest excited index](design.md). For q ≤ 1 use the clipped energy inverse. Every x sees at least floor(1/q) gaps within log distance one. Thus I ≥ c/q by positivity on that compact interval. The same exponential-tilt integral gives risk O(q). Since q ≤ max{h,16/w}, both bounds suffice.

For 0 < w < 16 put A = max{0, L−log(32/w)}. If A ≥ 1 use m = min{n, floor A} gaps with log mesh A/m ending at A. Their sum is below 2 exp(A) ≤ W. On [0,A] risk is O(1+h²). Above A the reading increases stochastically with x and never exceeds A, so its mean square shortfall from A is largest at A. The extra squared bias costs at most 2(L−A)² after doubling that risk. If A < 1 a fixed midpoint suffices since L < 1 + log(32/w). These costs are O(1+h²+B(w)), and B is bounded below throughout this last regime.

[Overview](../README.md) · [Study route](../learning/README.md) · [Finite check](../verification/check_width.py)

Run `python3 -B verification/check_width.py` from the root.
