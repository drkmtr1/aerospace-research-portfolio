# William Shin Groah | Avionics Troubleshooting & Test

**Aircraft avionics · Bench test and repair · Flight-line maintenance · Software verification**

I'm a U.S. Air Force Master Sergeant with over 21 years of military service. My background is in troubleshooting aircraft avionics, managing and performing component repair through the Air Force Repair Enhancement Program, and leading maintenance teams. I hold a B.S. in Computer Science (Cybersecurity), earned in 2025 with a 3.99 GPA.

## Hands-on experience

- **Bench test and repair:** Managed and performed work in an Air Force component repair program. My experience includes isolating faults, performing repairs, and checking whether a component worked as expected after repair.
- **Flight-line troubleshooting and coordination:** Worked as a U-2 avionics expediter and later led an F-22 specialist flight. These roles paired technical troubleshooting with coordinating maintenance and communicating what still needed to be checked.
- **Software verification:** I use the same approach in my independent software work: reproduce the fault, isolate the cause, then test both the repair and the cases that already worked.

[GitHub profile](https://github.com/drkmtr1) · [Contribution record](CONTRIBUTIONS.md) · [Reproduce the results](examples/README.md)

## Featured engineering result: keeping spacecraft telemetry intact

**What went wrong:** The parser could mistake a network read boundary for a packet boundary, corrupting the inputs used to decode spacecraft measurements. A separate edge case found in automated review could make compressed data arriving through a pipe fail when the reader tried to seek.

**How the fix was checked:** The AI-assisted work used synthetic packet fixtures to exercise short reads and compressed streams, with controls for ordinary files and cloud storage behavior. The public follow-up reports **520 tests passing per Python version** on Ubuntu across five versions. It also reports the benchmark misses on both the original and revised builds and the outcome of a fresh repeat.

**Status:** Submitted for upstream review. The tests reported in the case study are not evidence of a merge, upstream CI approval, or flight use.

[Read the case study and verification limits](case-studies/lasp-space-packet-parser.md) · [View LASP pull request #305](https://github.com/lasp/space_packet_parser/pull/305)

## Selected contributions

| Project | What was broken | What the proposed fix solves | Code and evidence |
|---|---|---|---|
| **Asteroid Institute / ADAM Core** | Orbit calculations for asteroids and comets could fail when an object's path was close to the boundary between a returning orbit and an escape trajectory. | Restores reliable conversion between an object's orbit and its position and velocity near the escape boundary, allowing previously failing asteroid and comet trajectories to be analyzed. | [Case study](case-studies/adam-core.md) · [PR #248](https://github.com/B612-Asteroid-Institute/adam_core/pull/248) |
| **Skyfield** | Software could not calculate the Moon's orientation for many dates even though the necessary data was available. | Selects the correct lunar orientation data for each requested date, restoring calculations of the Moon's orientation and the positions of lunar surface sites in space for dates that previously produced errors. | [Case study](case-studies/skyfield.md) · [PR #1167](https://github.com/skyfielders/python-skyfield/pull/1167) |
| **LambertHub** | One trajectory-planning algorithm could miss valid spacecraft routes that circle a celestial body before reaching a target. | Separates the two possible flight paths when both exist, allowing the affected solver to recover feasible routes that mission designers would otherwise miss using that algorithm. | [Case study](case-studies/lamberthub.md) · [PR #216](https://github.com/jorgepiloto/lamberthub/pull/216) |
| **batman** | Software that models changes in observed brightness when a planet passes in front of or behind its star could produce inaccurate or invalid results. | Uses the actual planet size and correctly handles full overlap of the planet and star in the model. This restores accurate brightness predictions for the affected transit and eclipse cases, supporting more reliable interpretation of exoplanet observations. | [Case study](case-studies/batman.md) · [PR #90](https://github.com/lkreidberg/batman/pull/90) |
| **AHRS** | A vehicle's orientation calculation could report no rotation after the vehicle had actually turned 180°. | Preserves the true 180° rotation when converting between orientation formats, so software using the affected method can correctly distinguish a vehicle facing the opposite direction from one that never turned. | [Case study](case-studies/ahrs.md) · [PR #157](https://github.com/Mayitzin/ahrs/pull/157) |
| **SpacePy · Sample alignment** | When grouping scientific measurements, the software could match coordinates to the wrong dimension and fail, or apply weights incorrectly and produce misleading averages. | Matches coordinates to the selected dimension and keeps each weight with its reading, allowing affected datasets to be grouped and weighted averages to be calculated correctly. | [Case study](case-studies/spacepy-axis.md) · [PR #871](https://github.com/spacepy/spacepy/pull/871) |
| **SpacePy · Interval overlap** | When a measurement barely crossed into a group, rounding could erase its contribution and cause the calculated average and uncertainty to appear missing. | Preserves small overlaps lost to rounding when assigning measurements to groups, so affected calculations can report an average and uncertainty instead of treating the group as empty. | [Case study](case-studies/spacepy-interval.md) · [PR #872](https://github.com/spacepy/spacepy/pull/872) |
| **LASP · Space Packet Parser** | Software that turns spacecraft telemetry into usable measurements could split binary records at ordinary data bytes or network read boundaries, losing readings. Cloud downloads could also accumulate until storage filled. | Keeps incoming binary records intact across partial reads and uses the storage provider’s own file opener so it can clean up cached downloads. This restores decoding of affected telemetry and lets engineers control temporary storage. | [Case study](case-studies/lasp-space-packet-parser.md) · [PR #305](https://github.com/lasp/space_packet_parser/pull/305) |

**LASP review update (December 20, 2026 HST):** An automated review found that compressed telemetry arriving through an intermediary reader could fail when the software tried to rewind a stream that can only move forward. The follow-up detects these streams before trying to rewind them, preserving readings in the affected case. [Revision and verification results](case-studies/lasp-space-packet-parser.md#december-20-review-follow-up).

**LambertHub update (December 20, 2026 HST)** — The [follow-up](case-studies/lamberthub.md#upstream-ci-update-december-20-2026-hst) adds the missing function documentation without changing the solver. GitHub requires action before the new checks can run.

The listed pull requests were open and unmerged at their recorded verification dates. The proposed fixes have documented validation; the linked case studies contain the exact before-and-after results, test criteria and limitations. These results do not establish operational improvements or independent maintainer endorsements. See the live upstream PRs and [contribution record](CONTRIBUTIONS.md) for status, tested revisions and limitations.

## Additional technical example: multi-revolution orbital transfers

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
| Multidimensional data processing | The [axis study](case-studies/spacepy-axis.md) checks sample placement and weighted statistics when dimensions repeat. |
| Numerical accuracy | The [interval study](case-studies/spacepy-interval.md) checks tiny intersections and uncertainty propagation against rational calculations. |
| Telemetry ingestion and data integrity | Binary record framing, blocking stream handling, end-of-input detection, cloud path lifecycle and compatibility checks. [LASP Space Packet Parser](case-studies/lasp-space-packet-parser.md) |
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
