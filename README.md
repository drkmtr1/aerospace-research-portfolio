# William Shin Groah | Aerospace Software & Research

**Numerical methods · Astrodynamics · Scientific computing · Verification & validation**

I'm a U.S. Air Force Master Sergeant with over 21 years of military service, including avionics, missile and space systems, technical troubleshooting and maintenance leadership. I hold a B.S. in Computer Science (Cybersecurity), earned in 2025 with a 3.99 GPA.

My independent research portfolio focuses on reliable engineering software: identifying real numerical defects, working from mathematical references, validating corrections against challenging cases, and contributing reproducible fixes to established open-source projects.

[GitHub profile](https://github.com/drkmtr1) · [Contribution record](CONTRIBUTIONS.md) · [Reproduce the results](examples/README.md)

## Selected contributions

| Project | Engineering problem | Targeted baseline → revised result | Code and evidence |
|---|---|---|---|
| **Asteroid Institute / ADAM Core** | Near-parabolic orbital state conversion | 1,589 → **4,545** of 4,545 cases | [Case study](case-studies/adam-core.md) · [PR #248](https://github.com/B612-Asteroid-Institute/adam_core/pull/248) |
| **Skyfield** | Date coverage and boundary handling in lunar reference frames | 81,793 → **401,793** of 401,793 daily dates per frame | [Case study](case-studies/skyfield.md) · [PR #1167](https://github.com/skyfielders/python-skyfield/pull/1167) |
| **LambertHub** | Multi-revolution spacecraft transfer branch selection | 316 → **864** of 864 feasible requests | [Case study](case-studies/lamberthub.md) · [PR #216](https://github.com/jorgepiloto/lamberthub/pull/216) |
| **batman** | Radius rounding and disk containment in transit/eclipse modeling | Primary 0.75000000 → **0.74909919**; secondary NaN → **1.07500000** | [Case study](case-studies/batman.md) · [PR #90](https://github.com/lkreidberg/batman/pull/90) |
| **AHRS** | Recovering 180° turns in TRIAD attitude estimation | 16 → **1,024** of 1,024 synthetic mixed-precision cases within 1 µrad | [Case study](case-studies/ahrs.md) · [PR #157](https://github.com/Mayitzin/ahrs/pull/157) |

All five pull requests are open and unmerged as of December 18, 2026 (Hawaiʻi time). The metrics are targeted local verification results, not operational failure rates or independent maintainer endorsements. See the live upstream PRs and [contribution record](CONTRIBUTIONS.md) for status, tested revisions and limitations.

## Featured engineering result: multi-revolution orbital transfers

![LambertHub baseline passed 316 of 864 feasible cases; revised solver passed all 864](assets/lamberthub-verification.png)

The proposed LambertHub fix correctly brackets both transfer solutions relative to the minimum flight time, restoring valid solutions missed by the Der algorithm. The reference panel uses independent 60-digit endpoint velocities at a tolerance of 10⁻⁸ km/s. Gooding already passes the entire panel; the contribution restores the Der solver's reliability on those cases.

[Read the derivation, validation and limitations →](case-studies/lamberthub.md)

## Engineering competencies demonstrated

| Competency | Evidence |
|---|---|
| Orbital mechanics and numerical stability | Universal Kepler formulation; near-parabolic state transformations; two cutoff position errors of 2.23 km and 3.15 km reduced below 0.05 mm. [ADAM Core](case-studies/adam-core.md) |
| Reference frames and time systems | JPL orientation kernels; date-aware segment priority; 320,000 additional daily dates per lunar frame matching CSPICE. [Skyfield](case-studies/skyfield.md) |
| Numerical optimization and root finding | Minimum-time branch isolation; conditioning and compensated arithmetic; independent DOP853 trajectory integration. [LambertHub](case-studies/lamberthub.md) |
| Scientific modeling and floating-point geometry | Stable circle-overlap and visible-crescent calculations; public API reproduction and high-precision numerical integration. [batman](case-studies/batman.md) |
| Attitude determination and sensor fusion | Traced a two-vector attitude error to quaternion conversion. Checked TRIAD against known rotation axes and the converter against CSPICE. [AHRS](case-studies/ahrs.md) |
| Software assurance | Python, Rust, C, numerical regression testing, pinned revisions, boundary and failure-mode analysis, cross-platform checks and performance benchmarking. [Verification record](CONTRIBUTIONS.md) |

## Reproducibility and engineering process

- Investigate documented defects, existing methods and relevant prior art.
- Reproduce the failure at a pinned upstream revision.
- Develop a focused correction with a mathematical justification.
- Compare with independent references and test controls, boundaries and regressions.
- Make the changes available for maintainer review, with measured results and explicit limitations.

Explore the [reproduction guide](examples/README.md), [source data for the charts](assets/), and case studies for the actual code, test evidence and reference methods. The batman and AHRS examples run against both tested revisions using synthetic inputs.

## Attribution and scope

These are independent, publicly submitted scientific software contributions. Upstream code remains in its original repository under its original license. This portfolio does not imply institutional affiliation, maintainer approval or deployment in a flight system.

ChatGPT and OpenAI Codex assist with research, implementation, verification and technical writing under my direction. The contribution record and each case study document that assistance and distinguish local results from external acceptance.

[Contribution index and update instructions](CONTRIBUTIONS.md)
