# AHRS — Recovering 180° rotations in TRIAD

[Portfolio index](../README.md) | [Pull request #157](https://github.com/Mayitzin/ahrs/pull/157) | [Published patch](https://github.com/Mayitzin/ahrs/pull/157/files)

**Status at submission (2026-12-18 HST)** — Open · submitted. The PR head matched the tested commit. [GitHub Actions](https://github.com/Mayitzin/ahrs/actions/runs/50457521583) reported `action_required` with no jobs run. No review had been submitted.

| Revision | Commit |
|---|---|
| Upstream baseline | [`f462829fec845d3bd32f296bdae773e2f6acd98a`](https://github.com/Mayitzin/ahrs/commit/f462829fec845d3bd32f296bdae773e2f6acd98a) |
| Tested contribution | [`0ae66be1a0631a0d711708903f620e948a28ec14`](https://github.com/drkmtr1/ahrs/commit/0ae66be1a0631a0d711708903f620e948a28ec14) |

## Documented problem

A vehicle turns 180° about its vertical axis. The vertical direction stays fixed and the forward direction reverses. Given these two observations, [TRIAD](https://github.com/drkmtr1/ahrs/blob/0ae66be1a0631a0d711708903f620e948a28ec14/ahrs/filters/triad.py#L446-L453) returned the correct rotation matrix, yet its quaternion indicated no turn at all.

The [original Chiaverini converter](https://github.com/Mayitzin/ahrs/blob/f462829fec845d3bd32f296bdae773e2f6acd98a/ahrs/common/orientation.py#L928-L1013) took signs from differences between opposite matrix entries. A half-turn matrix is symmetric. All three differences vanish, so the signs erase the vector part of the quaternion. The scalar path can fall back to identity and a batch can divide by zero.

## Technical approach

For a unit axis u, a half turn has matrix R = 2uuᵀ − I and quaternion ±(0, u). The symmetric entries retain the relative signs of the axis components, even when some components are negative.

The correction uses the existing [Shepperd method](https://ahrs.readthedocs.io/en/latest/special/Shepperd.html) for one affected matrix. For a batch, it selects the largest diagonal per affected row and reconstructs a scaled quaternion from symmetric sums and one skew difference. Normalization removes the scale. Comparing the clipped trace directly keeps the cutoff 1 + tr(**R**) ≤ 16ε₃₂ inclusive even when float32 inputs have been promoted to float64.

## Reported validation

![At one microradian, 16 of 1,024 baseline TRIAD results and all 1,024 revised results meet the tolerance.](../assets/ahrs-triad.png)

*Each point in the distribution comes from a synthetic half turn with float32 observations and float64 reference directions. [Measurements and method](../assets/ahrs-data.md) · [Run the example](../examples/README.md#4-reproduce-the-ahrs-half-turn-correction)*

| Check | Baseline | Revised |
|---|---:|---:|
| Binary64 half turns within 10⁻¹² rad, per conversion path | 0/289 | 289/289 |
| Mixed-precision TRIAD within 1 µrad | 16/1,024 | 1,024/1,024 |
| Exact and near-half turns against 80-digit axis-angle and CSPICE references, per path | 2,350/4,752 | 4,752/4,752 |
| Ordinary binary64 controls within 10⁻⁸ rad, per path | 2,051/2,051 | 2,051/2,051 |

The [submission](https://github.com/Mayitzin/ahrs/pull/157) reports the scalar and batch paths separately. The high-precision check required angular error within 64 input epsilons against both references and norm error within eight epsilons. The existing Shepperd alternative already passed all 289 direct cases.

All six added tests failed on the baseline and passed on the correction. The local Windows suites passed 260 → 266 tests per configuration across three Python and NumPy combinations. After submission, a fresh checkout of the public revisions reproduced both suite counts on Python 3.12.16 with NumPy 2.3.5, the direct half turns and the TRIAD measurements. Maximum revised TRIAD error was 0.135 µrad. The broader high-precision comparison and ordinary controls are from the submission.

## Engineering relevance and limitations

[TRIAD has long been used for spacecraft attitude determination](https://ntrs.nasa.gov/citations/19990064162). Here the same pair of directions exposed a disagreement between two representations of one attitude. The repair benefits callers of the affected conversion path. These synthetic tests establish no flight qualification or measured mission impact.

At 4.5√ε₃₂ radians from π, all 1,024 float32 controls remained above 1 µrad on both revisions. Affected batches require extra work. General noisy matrices and a separate stack normalization issue in `DCM.to_quaternion` remain outside this change.

## Source and review trail

[Conversion](https://github.com/drkmtr1/ahrs/blob/0ae66be1a0631a0d711708903f620e948a28ec14/ahrs/common/orientation.py#L928-L1041) · [Matrix tests](https://github.com/drkmtr1/ahrs/blob/0ae66be1a0631a0d711708903f620e948a28ec14/tests/test_dcm.py#L121-L171) · [TRIAD test](https://github.com/drkmtr1/ahrs/blob/0ae66be1a0631a0d711708903f620e948a28ec14/tests/test_estimators.py#L18-L23) · [Public example](../examples/reproduce_ahrs.py) · [Review and checks](https://github.com/Mayitzin/ahrs/pull/157)

## Contribution disclosure

Submitted by [@drkmtr1](https://github.com/drkmtr1). William Shin Groah directed the investigation and set the verification requirements. OpenAI Codex assisted with research, implementation, testing and writing.
