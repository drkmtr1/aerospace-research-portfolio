# AHRS — TRIAD measurement provenance

[Baseline CSV](ahrs-baseline.csv) · [Revised CSV](ahrs-revised.csv) · [Case study](../case-studies/ahrs.md) · [Example](../examples/reproduce_ahrs.py) · [Plot](../examples/plot_ahrs.py)

These paired measurements come from separate wheel installations built from the public revisions below. Independent source distribution installations produced identical CSVs for each revision. Both versions identify themselves as AHRS 0.4.0.

| Revision | Public source |
|---|---|
| Baseline | [`f462829fec845d3bd32f296bdae773e2f6acd98a`](https://github.com/Mayitzin/ahrs/commit/f462829fec845d3bd32f296bdae773e2f6acd98a) |
| Tested PR head | [`0ae66be1a0631a0d711708903f620e948a28ec14`](https://github.com/drkmtr1/ahrs/commit/0ae66be1a0631a0d711708903f620e948a28ec14) · [PR #157](https://github.com/Mayitzin/ahrs/pull/157) |

The [public head](https://github.com/Mayitzin/ahrs/pull/157/commits/0ae66be1a0631a0d711708903f620e948a28ec14) and the locally tested commit were identical, with Git tree `06e125d336e6bbfcff4fe73d8594516b60e24d1e`. The measurements used Windows 11, x64 CPython 3.12.16, NumPy 2.3.5 and docutils 0.23.2. Matplotlib 3.10.8 rendered the chart.

## Method

1. Draw 1,024 rows with `np.random.default_rng(783016).normal(size=(1024, 3))` and normalize each row to a unit axis u.
2. Compute the half-turn matrix 2uuᵀ − I and round it to float32. Use the first two columns as observations of the float64 x and y reference axes. No sensor noise is added.
3. Compare the TRIAD quaternion with the analytic reference (0, u). Normalize both for the angle calculation and compute 4 asin(min(‖q−r‖, ‖q+r‖)/2) radians so either quaternion sign is valid.
4. Require finite output, a nonnegative scalar, original norm error ≤10⁻¹² and angle ≤10⁻⁶ rad. The angle threshold alone selects the same rows in these two files.

Each CSV row records the zero-based index, three axis components, error in radians and a binary pass flag. The chart shows the cumulative fraction of the 1,024 cases at or below each error on a logarithmic axis. At 1 µrad the counts are 16 before and 1,024 after the change. The measured error includes TRIAD reconstruction and conversion.

[Reproduce the measurements and chart](../examples/README.md#4-reproduce-the-ahrs-half-turn-correction)
