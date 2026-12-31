# Reproduce the finite checks

Use Python 3.11 or later from the repository root. The script uses the standard library.

~~~sh
python3 verification/check.py
~~~

The [executable checks](check.py) test finite cases. The [proof](../science/proof.md) supplies the general argument. See the [overview](../README.md) for the physical scope.


Run [the a cap on total energy width check](../verification/check_width.py) with `python3 -B verification/check_width.py` from the root. The example tests the formulas in [the derivation](../science/width.md).

## second-batch

[Proof](../science/second-batch.md) · [Script](check_second_batch.py)

Two independent Gibbs spin batches. The second gap bank is indexed by the observed first bit string. Differentiate all 64 path probabilities at x=1.2 using a centered step 1e-5. Compare to conditional Fisher addition. The 1e-8 absolute threshold allows truncation of order step squared and rounding of order machine epsilon divided by step. Also sum transcript peaks over 401 temperatures.

Run with Python 3.11 or later at the repository root, keeping assertions enabled.

```bash
python3 verification/check_second_batch.py
```

Expected output follows.

```text
Fisher information 0.792122492 grid peak sum 2.127077335
```

Finite adaptive calculation checks information accounting. It does not certify the optimal design or the n-asymptotics by itself. The pointwise 1/n argument uses independent spins.
