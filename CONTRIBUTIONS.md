# Contribution record

[Portfolio home](README.md)

## Status snapshot

Original status snapshot verified from GitHub on December 18, 2026 (Hawaiʻi time); later rows carry their own verification dates.

| Project | Upstream pull request | Tested head | Status at check |
|---|---|---|---|
| ADAM Core | [#248](https://github.com/B612-Asteroid-Institute/adam_core/pull/248) | `0429d5a36ae3266a5190e3689169f633115007a6` | Open · submitted |
| Skyfield | [#1167](https://github.com/skyfielders/python-skyfield/pull/1167) | `421726e67b21254791957c9c5c1fa887150a4e4d` | Open · submitted |
| LambertHub | [#216](https://github.com/jorgepiloto/lamberthub/pull/216) | `7c9db975b0654561b63376d95a949eb8a1b1907d` | Open · [documentation added](https://github.com/drkmtr1/lamberthub/commit/b9816cad835df07d35af362a79ed8a50a1fd4313) · [new run](https://github.com/jorgepiloto/lamberthub/actions/runs/50729537181) requires action · December 20, 2026 HST |
| batman | [#90](https://github.com/lkreidberg/batman/pull/90) | `ab4e1002bea239f921ce39f712bf46887445c381` | Open · submitted |
| AHRS | [#157](https://github.com/Mayitzin/ahrs/pull/157) | `0ae66be1a0631a0d711708903f620e948a28ec14` | Open · submitted |
| SpacePy · Sample alignment | [#871](https://github.com/spacepy/spacepy/pull/871) | `444b1384f6595b700354d5811fa5d0bcc2474b61` | Open · submitted December 19, 2026 HST |
| SpacePy · Interval overlap | [#872](https://github.com/spacepy/spacepy/pull/872) | `b8fb0e92bdc348699aeba58ecbfd43c9ba129e44` | Open · submitted December 19, 2026 HST |
| LASP Space Packet Parser | [#305](https://github.com/lasp/space_packet_parser/pull/305) | `e2683c173e1c2509a087bc8941ee11838959e81f` | Open · revised after Copilot review; thread unresolved; checked December 20, 2026 HST |

The pull request pages provide current status, review history and any confirmed merge. The reported results apply to the recorded tested revisions. The Skyfield hosted run required action at the earlier check. LambertHub’s [original style check](https://github.com/jorgepiloto/lamberthub/actions/runs/50418334378/job/156265467006) failed at 255/256 documented items (99.6% against 100% required). The [current head](https://github.com/drkmtr1/lamberthub/commit/b9816cad835df07d35af362a79ed8a50a1fd4313) adds the missing docstring. Its [GitHub Actions run](https://github.com/jorgepiloto/lamberthub/actions/runs/50729537181) reported `action_required` with zero jobs. The [reported numerical results](case-studies/lamberthub.md#upstream-ci-update-december-20-2026-hst) remain pinned to `7c9db97`. The batman hosted run also required action at submission. Local tests are distinguished from hosted CI. No maintainer acceptance or merge is claimed.

## Accessible verification artifacts

- [Reproduction guide](examples/README.md) with pinned checkouts, batman and AHRS examples, and chart regeneration.
- SpacePy synthetic evidence · [Axis measurements](assets/spacepy-axis-data.md) · [Interval measurements](assets/spacepy-interval-data.md) · [Pinned reproduction](examples/README.md#reproduce-the-spacepy-examples).
- [Chart data](assets/) includes the reported ADAM Core, Skyfield and LambertHub counts and measured batman and AHRS CSVs. The first three validation campaigns were not repeated for this update.
- The [original figures](examples/plot_results.py) and [AHRS chart](examples/plot_ahrs.py) each use the published CSVs.
- [AHRS half-turn verification](case-studies/ahrs.md) · [Paired TRIAD measurements](assets/ahrs-data.md) · [Public example](examples/reproduce_ahrs.py). The verified [public head](https://github.com/drkmtr1/ahrs/commit/0ae66be1a0631a0d711708903f620e948a28ec14) matched the local test commit. On December 18, 2026 HST, [GitHub Actions](https://github.com/Mayitzin/ahrs/actions/runs/50457521583) reported `action_required` with zero jobs run. No review had been submitted.
- [LASP telemetry ingestion](case-studies/lasp-space-packet-parser.md) · [Reported packet counts](assets/lasp-packet-counts.csv) · [Chart reproduction](examples/README.md#reproduce-the-lasp-space-packet-parser-evidence). The original public results apply to `087170666255385c68db9c056697852e8f752b35`. The [review follow-up](https://github.com/lasp/space_packet_parser/pull/305#discussion_r4993071568) reports 520 passing tests per supported Python version at `e2683c173e1c2509a087bc8941ee11838959e81f`, matched benchmark misses and a passing repeat; see the [dated case study update](case-studies/lasp-space-packet-parser.md#december-20-review-follow-up). Upstream pre-commit and documentation statuses were successful at the latest check; the separate [GitHub Actions run](https://github.com/lasp/space_packet_parser/actions/runs/50628528724) reported `action_required` with zero executed jobs on December 20, 2026 HST. Private reports and raw logs are not published here.

## Maintaining this portfolio

For the README's Selected contributions table, explain what the software does and what went wrong in ordinary language, then describe the practical capability restored or enabled by the proposed fix, how the fix achieves it, and why it matters. Write for a recruiter without specialist aerospace knowledge. Do not substitute counts, percentages or benchmark scores for an explanation of what was solved. Preserve exact before-and-after metrics, test criteria, units, denominators, technical details and limitations in the linked case study and quantitative evidence artifacts. Clearly distinguish proposed changes, local verification and actual upstream acceptance; never claim operational impact without evidence.

Mandatory plain-language editorial gate for every new or revised Selected contributions row:

- **What was broken:** Identify the real task the software performs, the specific condition that triggers the defect, and the observable consequence for a researcher or engineer. Name the affected calculation, measurement, object or output; avoid vague phrases such as "matching array sizes could stop a calculation" or "an occupied bin appeared empty" without explaining what that means.
- **What the proposed fix solves:** Explain what the change actually does in everyday words, which previously failing or incorrect capability it restores, and why that capability is useful. Keep the explanation specific to the affected cases; do not claim users have adopted the fix or that missions benefit without evidence.
- Keep each cell to one or two concise sentences, readable as a standalone pair by someone with no knowledge of the software, code, equations or specialist terms. Define indispensable terms in ordinary language. Do not use numerical results, test counts, benchmarks, acronyms or code symbols as substitutes for the practical outcome. Keep quantitative evidence, exact tested revisions, caveats and reproduction details in the linked case study.
- Use the current ADAM Core, Skyfield, LambertHub, batman, AHRS and revised SpacePy rows on main as style references. For example, explain that SpacePy could attach coordinates to the wrong dimension of scientific measurements or apply weights incorrectly, producing failed calculations or misleading averages; the correction matches coordinates to the intended dimension and keeps each weight with its reading so affected data can be grouped and averaged correctly. Explain interval overlap in terms of losing a real measurement's small contribution to a group and consequently reporting missing averages and uncertainties, then explain how preserving that contribution restores those outputs.
- Before publication, read the two cells together and check that a non-specialist can answer: What is this software used for? What specific wrong result or failure occurred? What did the proposed change do? What useful capability is restored? If any answer is missing, ambiguous or requires opening the case study, revise the row and repeat the check. Apply this check during independent Codex verification of the portfolio draft, during human approval preparation, and again before automated publication. Preserve the same wording standard during later status updates.

For each new contribution, record:

- Upstream problem, issue link and relevant prior art.
- Exact baseline and tested commit identifiers.
- Scope of the solution and transferable engineering competencies.
- Reference method, quantitative metrics, acceptance threshold and test outcomes.
- Known limitations, including any failed or unexecuted verification.
- Links to the public code, regression tests and upstream pull request.
- Review, merge and release status as separate facts.
- Accurate attribution of the contributor's role and AI assistance.
- Reproducibility links and, where appropriate, a quantitative visual with source data. Keep previously published evidence accessible.

Update existing records after independently observing meaningful changes in upstream review status or after retesting a changed revision. Record downstream impact only when supported by evidence.

The portfolio contains original summaries and links; upstream code remains in its own repository under its original license. Retained private research packages can support verification on request, subject to the contributor's approval.
