# batman — Uniform-disk transit and eclipse flux

[Portfolio index](../README.md) | [Pull request #90](https://github.com/lkreidberg/batman/pull/90) | [Patch and regression tests](https://github.com/lkreidberg/batman/pull/90/files)

**Status at submission (2026-12-18 HST)** — Open · submitted. The upstream PR records changes in review, merge and release status.

| Revision | Commit |
|---|---|
| Upstream baseline | [`3c69c4381d9785cd4d06e898c2cdf83b22ffb365`](https://github.com/lkreidberg/batman/commit/3c69c4381d9785cd4d06e898c2cdf83b22ffb365) |
| Tested contribution | [`ab4e1002bea239f921ce39f712bf46887445c381`](https://github.com/lkreidberg/batman/pull/90/commits/ab4e1002bea239f921ce39f712bf46887445c381) |

## Problem and approach

The uniform transit and secondary eclipse kernels replaced radius ratios within 0.001 of 0.5 with exactly 0.5. A mid-transit calculation at radius ratio 0.5009 returned a normalized flux of 0.75, 900.81 ppm above the analytic value. The secondary kernel could also return NaN at conjunction when the planet's projected disk contained the stellar disk. The upstream PR includes a two-event reproduction using the public Python API.

The shared helper uses the supplied radius, classifies containment before partial coverage and normalizes the same overlap area by the area of the source being covered. Factored triangle half-angles and direct calculation of small visible crescents reduce cancellation near totality. The geometry follows [Mandel & Agol (2002)](https://doi.org/10.1086/345520), with related stable triangle methods in [Gordon & Agol (2022)](https://doi.org/10.3847/1538-3881/ac82b1). The package is described in [Kreidberg (2015)](https://doi.org/10.1086/683602).

## Reported validation

![At central transit, the baseline flux is flat near radius ratio 0.5, while the revised model follows the analytic curve](../assets/batman-radius-sweep.png)

*Measured through the public API at both pinned revisions in a separate 601-point conjunction sweep. The baseline collapses 399 radius values to one flux value; the revision resolves all 399. [Run the example](../examples/README.md).*

| Check | Result |
|---|---|
| Central primary at radius ratio 0.5009 | 0.75000000 → 0.74909919 |
| Central secondary at radius ratio 2 and planet/star flux ratio 0.1 | NaN → 1.07500000 |
| Independent high-precision Cartesian disk integral | 31,628 rows with radius ratios 0.001–6. Maximum absolute flux error 9.55 × 10⁻¹⁵ against a 10⁻¹⁰ acceptance threshold. |
| Supplemental small-radius cases | 1,498 rows. Maximum absolute flux error 7.15 × 10⁻¹³. |
| Local test matrix | 18 existing tests and 33 new cases passed on Python 3.10–3.13. Linux OpenMP output matched bitwise with one and two threads. |
| Native Windows ARM64 timings | 1.38× peak median runtime across 34 workloads. At radius ratio 0.5009, cached 120-second exposure calls took 0.86× upstream for primary and 1.04× for secondary. |

The main sample covers contiguous binary64 inputs, nonnegative separations and planet/star flux ratios of 0.001 and 0.1. The separate small-radius sample probes numerical limits. Linux correctness checks used Debian under QEMU. The timing comparisons reuse orbital coordinates and apply to the tested Windows ARM64 host. GitHub Actions reported that the run required action at submission. Native Linux performance, macOS and accelerators were outside the test scope. The experiments use synthetic geometry and model inputs. [Current hosted checks](https://github.com/lkreidberg/batman/pull/90/checks).

A fresh Linux Python 3.12 build of the submitted revision passed all 51 tests during portfolio preparation. The small standalone reproduction also passed its baseline and revised assertions. This is not a repeat of the entire original multi-platform or high-precision validation campaign.

## Engineering relevance

Accurate contact geometry matters when a light-curve signal is small or a model is evaluated repeatedly in a fit. The same numerical techniques apply to other scientific calculations that recover a small residual from nearly equal quantities. The upstream PR provides the public implementation, executable reproduction and regression tests. [View the diff](https://github.com/lkreidberg/batman/pull/90/files).

## Contribution disclosure

Submitted by [@drkmtr1](https://github.com/drkmtr1). ChatGPT and OpenAI Codex assisted with investigation, mathematical analysis, implementation, testing and writing.
