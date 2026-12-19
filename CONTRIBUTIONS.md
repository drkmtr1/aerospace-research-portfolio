# Contribution record

[Portfolio home](README.md)

## Status snapshot

Verified from GitHub on December 18, 2026 (Hawaiʻi time).

| Project | Upstream pull request | Tested head | Status at check |
|---|---|---|---|
| ADAM Core | [#248](https://github.com/B612-Asteroid-Institute/adam_core/pull/248) | `0429d5a36ae3266a5190e3689169f633115007a6` | Open · submitted |
| Skyfield | [#1167](https://github.com/skyfielders/python-skyfield/pull/1167) | `421726e67b21254791957c9c5c1fa887150a4e4d` | Open · submitted |
| LambertHub | [#216](https://github.com/jorgepiloto/lamberthub/pull/216) | `7c9db975b0654561b63376d95a949eb8a1b1907d` | Open · submitted |
| batman | [#90](https://github.com/lkreidberg/batman/pull/90) | `ab4e1002bea239f921ce39f712bf46887445c381` | Open · submitted |
| AHRS | [#157](https://github.com/Mayitzin/ahrs/pull/157) | `0ae66be1a0631a0d711708903f620e948a28ec14` | Open · submitted |

The pull request pages provide current status, review history and any confirmed merge. The reported results apply to the recorded tested revisions. For Skyfield and LambertHub the new hosted Actions runs required action and had no executed jobs at the earlier verification check. The batman hosted run also required action at submission. Local tests are distinguished from hosted CI. No maintainer acceptance or merge is claimed.

## Accessible verification artifacts

- [Reproduction guide](examples/README.md) with pinned checkouts, batman and AHRS examples, and chart regeneration.
- [Chart data](assets/) includes the reported ADAM Core, Skyfield and LambertHub counts and measured batman and AHRS CSVs. The first three validation campaigns were not repeated for this update.
- The [original figures](examples/plot_results.py) and [AHRS chart](examples/plot_ahrs.py) each use the published CSVs.
- [AHRS half-turn verification](case-studies/ahrs.md) · [Paired TRIAD measurements](assets/ahrs-data.md) · [Public example](examples/reproduce_ahrs.py). The verified [public head](https://github.com/drkmtr1/ahrs/commit/0ae66be1a0631a0d711708903f620e948a28ec14) matched the local test commit. On December 18, 2026 HST, [GitHub Actions](https://github.com/Mayitzin/ahrs/actions/runs/50457521583) reported `action_required` with zero jobs run. No review had been submitted.

## Maintaining this portfolio

When adding to the README's Selected contributions table, explain what the software does and what went wrong in ordinary language, then show what improved using a concrete, evidence-supported before/after result with understandable units and denominators. Write for a recruiter without specialist aerospace knowledge; keep derivations, technical terminology, precise thresholds and limitations in the linked case study. Clearly identify local tests and avoid claiming operational impact or maintainer acceptance without evidence.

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
