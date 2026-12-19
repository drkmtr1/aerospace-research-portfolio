# ADAM Core — Near-parabolic cometary coordinate conversion

[Portfolio index](../README.md) | [Pull request #248](https://github.com/B612-Asteroid-Institute/adam_core/pull/248) | [Published patch](https://github.com/B612-Asteroid-Institute/adam_core/pull/248/files)

**Status at portfolio creation (2026-12-18 HST)** — Open · submitted. Live review and merge status are available on the pull request.

| Revision | Commit |
|---|---|
| Upstream baseline | [`803b494`](https://github.com/B612-Asteroid-Institute/adam_core/commit/803b494f7492ca9495933dd26736a787963c79ea) |
| Tested contribution | [`0429d5a`](https://github.com/drkmtr1/adam_core/commit/0429d5a36ae3266a5190e3689169f633115007a6) |

## Documented problem

The parabolic eccentricity threshold is physically important. For nondegenerate Keplerian conics, an eccentricity of 1 marks the boundary between elliptic and hyperbolic trajectories. On the pinned baseline, a public forward transform produced six NaNs in a parabolic case for which Barker's equation gives the Cartesian state `[0, -2, 0, 0, -0.5, -0.5]` in the specified astronomical units. Very small inbound elliptical mean anomalies could also lose their signed timing information.

## Technical approach

- Use the universal Kepler equation from perihelion in the near-parabolic interval, keeping signed timing information and preserving eccentricity and its derivative.
- Recover perihelion distance from angular momentum and signed time of flight from radial motion and energy.
- Extend inverse selection by 10⁻¹⁰ at each cutoff so rounded eccentricities stay in the stable algorithm where intended. The margin chooses the algorithm and leaves the eccentricity unchanged.
- Apply the same routing to macOS batches and use a wider interval for the Stumpff series in the conversion.

## Reported validation

![ADAM Core passes 1,589 of 4,545 cases at baseline and 4,545 after revision](../assets/adam-core-verification.png)

*Reported targeted comparison from the upstream PR; plotting data and code are available in the [reproduction guide](../examples/README.md).*

| Check | Result |
|---|---|
| Independent 70-digit conic reference, cross-checked with CSPICE CONICS | 1,589/4,545 baseline → 4,545/4,545 revision |
| Additional long-arc and boundary checks | Both builds passed 1,008 |
| Two adjacent floating-point cutoff position round trips | 2.23 km and 3.15 km → each below 0.05 mm |
| Ordinary orbit control set | 20,000 inputs; four outputs matched byte for byte |
| Python regression cases | 30 passed; three new Rust tests added |
| Standard Python suite | 2,066 passed; six profile and 118 benchmark cases passed separately |
| Rust workspace | 605 passed and nine ignored in each of default and all-feature runs |

## Engineering relevance and limitations

More robust coordinate transformations can benefit asteroid and comet propagation and related analysis. The [Asteroid Institute's ADAM Core description](https://b612.ai/opensource/adam_core/) identifies its role in astrodynamics, trajectory optimization and impact probability services. The tests here establish numerical software behavior, and do not establish a measured improvement in the accuracy of operational impact predictions.

Native macOS Accelerate and the CI-pinned Rust 1.87 toolchain still require confirmation. Very large hyperbolic mean anomalies may still fail in the existing ordinary solver. Optional skips, baseline Clippy warnings and a pre-existing opt-in test failure are recorded in the upstream PR.

## Source and review trail

- [Original near-parabolic failure (#210)](https://github.com/B612-Asteroid-Institute/adam_core/issues/210)
- [Earlier inbound hyperbolic sign fix (#239)](https://github.com/B612-Asteroid-Institute/adam_core/issues/239)

### Changed source and test files at the tested revision

- [`rust/adam_core_rs_coords/src/c2k_macos.rs`](https://github.com/drkmtr1/adam_core/blob/0429d5a36ae3266a5190e3689169f633115007a6/rust/adam_core_rs_coords/src/c2k_macos.rs)
- [`rust/adam_core_rs_coords/src/generic.rs`](https://github.com/drkmtr1/adam_core/blob/0429d5a36ae3266a5190e3689169f633115007a6/rust/adam_core_rs_coords/src/generic.rs)
- [`rust/adam_core_rs_coords/src/propagate.rs`](https://github.com/drkmtr1/adam_core/blob/0429d5a36ae3266a5190e3689169f633115007a6/rust/adam_core_rs_coords/src/propagate.rs)
- [`src/adam_core/coordinates/tests/test_near_parabolic.py`](https://github.com/drkmtr1/adam_core/blob/0429d5a36ae3266a5190e3689169f633115007a6/src/adam_core/coordinates/tests/test_near_parabolic.py)

To reproduce the changes, retrieve the upstream repository and compare the pinned base and contribution revisions. The following commands fetch the public PR head and verify that the recorded commit is available before checking it out.

```bash
git clone https://github.com/B612-Asteroid-Institute/adam_core.git adam-core-reproduction
cd adam-core-reproduction
git fetch origin refs/pull/248/head
git checkout --detach 0429d5a36ae3266a5190e3689169f633115007a6
```

Use the project's installation and test instructions at that revision, then run the linked regression tests and the applicable upstream suites. The recorded independent reference comparisons and limitations are summarized in the PR description. The complete local research archives are retained privately; this repository links to the public implementation and tests.

## Contribution disclosure

Submitted by [@drkmtr1](https://github.com/drkmtr1). ChatGPT and OpenAI Codex assisted with investigation, mathematical analysis, implementation, testing and writing. See the upstream discussion for project maintainer decisions. Original project licenses and attribution remain applicable.
