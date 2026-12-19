# Aerospace & Space Science Research Portfolio

**Independent open-source scientific software contributions by [@drkmtr1](https://github.com/drkmtr1)**

Numerical methods · Astrodynamics · Computational science · Verification and validation

This portfolio documents an ongoing effort to improve the correctness and robustness of engineering and scientific computing software. Each featured project addresses a documented upstream problem, includes a public implementation and regression tests, and has reported comparisons against independent mathematical or computational references. The focus is transferable aerospace engineering capability: problem investigation, numerical reasoning, reproducible testing and maintainable software.

## Selected contributions

| Project | Contribution | Targeted baseline → revised result | Code and evidence |
|---|---|---|---|
| **Asteroid Institute / ADAM Core** | Stabilize cometary coordinate transforms at and near eccentricity 1 | 1,589 → **4,545** of 4,545 cases | [Case study](case-studies/adam-core.md) · [PR #248](https://github.com/B612-Asteroid-Institute/adam_core/pull/248) |
| **Skyfield** | Restore coverage and correct boundary handling for JPL lunar orientation data | 81,793 → **401,793** of 401,793 daily dates per frame | [Case study](case-studies/skyfield.md) · [PR #1167](https://github.com/skyfielders/python-skyfield/pull/1167) |
| **LambertHub** | Correct multi-revolution Der 2011 Lambert branch selection and convergence | 316 → **864** of 864 feasible requests | [Case study](case-studies/lamberthub.md) · [PR #216](https://github.com/jorgepiloto/lamberthub/pull/216) |
| **batman** | Correct radius rounding and containment in uniform-disk light curves | Primary 0.75000000 → **0.74909919**. Secondary NaN → **1.07500000** | [Case study](case-studies/batman.md) · [PR #90](https://github.com/lkreidberg/batman/pull/90) |

The metrics represent targeted verification studies, not population-wide failure rates. All four pull requests are open and unmerged as of December 18, 2026 (Hawaiʻi time). The linked upstream PRs are the authoritative source of current status. Local verification results are reported by the contributor; external review and downstream adoption remain outstanding.

## Engineering highlights

### 1. Near-parabolic orbital mechanics

The existing ADAM Core conversion could return invalid Cartesian coordinates at the parabolic limit. The proposed correction uses a universal Kepler formulation and more stable recovery of orbital quantities near the transition between bound and unbound trajectories.

- 70-digit conic calculation cross-checked against CSPICE CONICS.
- Two cutoff round-trip position errors of 2.23 km and 3.15 km reduced below 0.05 mm.
- 20,000 ordinary control orbits with identical outputs for four conversions.
- 605 Rust workspace tests passed in each of the default and all-feature runs; 2,066 standard Python tests passed locally.

**Transferable capability** — handling floating-point edge cases in orbital transformations.

[Read the case study](case-studies/adam-core.md)

### 2. Lunar orientation and reference frames

Skyfield loaded multiple JPL binary planetary orientation segments but selected only the final segment for a frame. Date-aware selection restores access to covered dates and preserves behavior at overlaps and gaps.

- 320,000 additional daily dates passed per lunar frame against CSPICE N0067.
- 9,280 additional synthetic calls checked including record boundaries and gaps.
- 594 code tests and 293 documentation examples passed with pinned dependencies.

**Transferable capability** — coordinate frames, time representation and robust use of ephemeris data.

[Read the case study](case-studies/skyfield.md)

### 3. Multi-revolution spacecraft transfers

The Der 2011 solver could miss a valid branch or converge to the wrong trajectory when the two valid solutions lay on the same side of zero. The proposed change brackets each branch relative to the actual minimum-time point and improves numerical conditioning near the feasibility boundary.

- 864 of 864 feasible requests within 10⁻⁸ km/s endpoint velocity tolerance against an independent 60-digit reference at tight settings.
- 4,340 additional feasible near-minimum requests and their 4,340 infeasible counterparts checked against 65-digit references.
- 258 functional tests passed locally with JIT enabled and disabled; 175 optional benchmarks passed separately.

**Transferable capability** — orbital transfer algorithms, nonlinear root finding and numerical robustness.

[Read the case study](case-studies/lamberthub.md)

### 4. Exoplanet transit and eclipse modeling

The uniform-disk kernels rounded radius ratios near 0.5 to exactly 0.5. The secondary kernel could also return NaN when the stellar disk lay inside a larger planet's projected disk. The patch uses the supplied radius and shares a visibility calculation between the two kernels.

- 31,628 sampled cases across radius ratios 0.001–6 with a maximum absolute normalized flux error of 9.55 × 10⁻¹⁵.
- 51 regression and existing tests passed on the local Python 3.10–3.13 matrix.
- 1.38× maximum runtime relative to upstream across 34 native Windows ARM64 workloads.

**Transferable capability** — stable evaluation of geometric overlap and quantitative verification of scientific software.

[Read the case study](case-studies/batman.md)

## Engineering process

1. Identify a documented upstream problem and investigate competing methods and current development.
2. Reproduce the failure at a pinned baseline and analyze its cause.
3. Develop a narrowly scoped correction with independent reference calculations.
4. Verify targeted cases, controls, boundary conditions and regression suites.
5. Submit the change for maintainer review with limitations and reproducibility details.

## Portfolio status and attribution

This repository is an index and case-study collection. The code is hosted in the upstream pull requests and public contribution branches. The original projects retain their own licenses. There is no claim of affiliation with any aerospace organization or of use in a deployed flight system.

ChatGPT and OpenAI Codex assist with research, implementation, verification and technical writing under the contributor's direction. The case studies document that assistance. The work is evaluated by its reproducible evidence and transparent review status.

[Contribution index and update instructions](CONTRIBUTIONS.md)
