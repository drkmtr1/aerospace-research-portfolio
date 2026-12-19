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

The pull request pages provide current status, review history and any confirmed merge. The reported results apply to the recorded tested revisions. For Skyfield and LambertHub the new hosted Actions runs required action and had no executed jobs at the earlier verification check. The batman hosted run also required action at submission. Local tests are distinguished from hosted CI. No maintainer acceptance or merge is claimed.

## Accessible verification artifacts

- [Reproduction guide](examples/README.md): pinned checkout instructions, public-API batman demonstration and chart regeneration.
- [Chart data](assets/): reported reference-check counts and measured batman conjunction sweep CSVs. The counts summarize the original PR reports; the other three full validation campaigns were not rerun for this portfolio refresh.
- [Plot generator](examples/plot_results.py): generates the figures directly from the CSVs.

## Maintaining this portfolio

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
