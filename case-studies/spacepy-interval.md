# SpacePy and a bin that looked empty

**Open · submitted December 19, 2026 HST** · [PR #872](https://github.com/spacepy/spacepy/pull/872) · [Tested commit](https://github.com/drkmtr1/spacepy/commit/b8fb0e92bdc348699aeba58ecbfd43c9ba129e44) · [Regression tests](https://github.com/drkmtr1/spacepy/blob/b8fb0e92bdc348699aeba58ecbfd43c9ba129e44/tests/test_datamanager.py) · [Measurements](../assets/spacepy-interval-data.md) · [Reproduce](../examples/README.md#reproduce-the-spacepy-examples)

A measurement can cover a range of coordinates. SpacePy divides its weight among bins according to the fraction of that range inside each bin. When one sample barely crosses a boundary, rounding its endpoint can erase the only contribution. A tiny error in the fractional count then makes the mean and uncertainty disappear.

## A boundary case

Give a reading of 7 a standard uncertainty of 0.5. Put its center at the first binary64 value above 1 and set its half-width to 2. The upper endpoint is exactly 3 + 2⁻⁵². That is halfway between two binary64 numbers, so rounding to nearest with ties to even gives 3.

In the bin [3, 4), the exact overlap is 2⁻⁵². Dividing by the full width of 4 gives **2⁻⁵⁴**. The [original calculation](https://github.com/spacepy/spacepy/blob/fe61c254b6329fcb8e84d83804c7d82bcc22820d/spacepy/datamanager.py#L1061-L1102) used the rounded endpoint and returned zero. A check allowing an absolute count error of 10⁻¹² would accept this. The examples here use zero absolute tolerance and check which bins contain missing values.

![At a center offset of one unit of 2 to the minus 52, the corrected overlap is one unit of 2 to the minus 54. The original count is zero and the mean is missing.](../assets/spacepy-interval.png)

## Proposed change

Local commit `b8fb0e92bdc348699aeba58ecbfd43c9ba129e44` keeps the part lost when each endpoint rounds. It subtracts the bin edge from the rounded endpoint before adding that residual. In the example, 3 − 3 gives zero, then adding back 2⁻⁵² recovers the tiny positive length. With no clipping, a true touch still contributes zero. For unusually small or large factors, the calculation can separate significands from powers of two to reduce the risk of losing a weighted contribution during multiplication or squaring.

The proposal also changes how some callers' inputs are handled. It requires positive finite half-widths and computes interval fractions in at least double precision. When clipping leaves no surviving length, it assigns the sample to the nearest extreme bin. Extreme values and nearly canceling signed sums can require extra work. These demonstrations measure accuracy only.

## Local evidence

| One sample in [3, 4) | Original | Interval proposal |
|---|---|---|
| Fractional count | 0 | 2⁻⁵⁴ |
| Mean and propagated uncertainty | Both missing | 7 and 0.5 |
| Count when clipped to the surviving tail | Missing, with a division warning | 1 |

For a single contributor, the fraction cancels during normalization of the mean and standard uncertainty. With two contributors, their relative fractions matter. A second synthetic sample with weight 3, center 2⁻⁶⁰ and half-width 3 contributes 2⁻⁶¹ after weighting. The first contributes 128 times as much. Giving the second sample value 11 and standard uncertainty 0.25 produces a mean of 907/129 and propagated uncertainty of approximately 0.49613. The original code discarded both tails.

Across 24 related examples with three statistics each, 36 of 72 original outputs and 72 of 72 revised outputs matched. This includes correctly missing values in empty bins. These tests arose during review of interval arithmetic. They are separate from [issue #419](https://github.com/spacepy/spacepy/issues/419), which concerns array alignment. The interval proposal leaves axis matching unchanged. The sample checks do not establish an error bound for all inputs or account for correlations across bins.

## Contribution disclosure

William Shin Groah directed the investigation and set the verification and approval requirements. OpenAI ChatGPT and Codex performed the research, implementation, testing, computational review and writing. The SpacePy team supplied the upstream implementation. The numerical examples are synthetic software tests. They establish no effect on published analyses or real instruments.

## Verification and review status

The installed local suite ran 1,246 unit tests, including the same five expected failures as upstream. All 13 integration tests and the strict HTML documentation build passed under Windows x64 emulation on Arm64. Numerical checks also ran on native Arm64. [GitHub Actions](https://github.com/spacepy/spacepy/actions/runs/50602608550) reported `action_required` with zero jobs at submission. The proposal was open at the time of verification.

Two native Arm64 benchmark repeats measured about 1.6–1.8 times baseline CPU cycles for a shared-coordinate mean. A constructed cancellation test with 1,920 affected outputs took about 47 ms versus 0.10 ms on the baseline.
