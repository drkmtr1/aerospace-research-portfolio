# LASP Space Packet Parser · preserving telemetry records

**Open · submitted and revised after Copilot review December 20, 2026 HST** · [PR #305](https://github.com/lasp/space_packet_parser/pull/305) · [Issue #303](https://github.com/lasp/space_packet_parser/issues/303) · [Latest tested head](https://github.com/drkmtr1/space_packet_parser/commit/e2683c173e1c2509a087bc8941ee11838959e81f) · [Initial tested commit](https://github.com/drkmtr1/space_packet_parser/commit/087170666255385c68db9c056697852e8f752b35) · [Latest regression tests](https://github.com/drkmtr1/space_packet_parser/blob/e2683c173e1c2509a087bc8941ee11838959e81f/tests/unit/test_generators/test_binary_sources.py) · [Reproduce](../examples/README.md#reproduce-the-lasp-space-packet-parser-evidence)

## Engineering problem

Space Packet Parser decodes binary spacecraft telemetry into structured scientific measurements using packet format definitions. [The maintainer's issue](https://github.com/lasp/space_packet_parser/issues/303) describes readers rejected by the existing interface, streams that cannot seek, and cloud storage cleanup bypassed by a local-file opener. It documents a Libera ingest service whose temporary storage filled after repeated downloads. An open binary file could also be mistaken for a collection of lines; a response body's iteration could divide records at network chunk boundaries.

## Proposed correction

The [baseline](https://github.com/lasp/space_packet_parser/commit/b14d4e23c70dd678170074c486eb5b9dea0b8cfc) could treat a binary reader as an iterable of sources. The [revised source](https://github.com/drkmtr1/space_packet_parser/blob/087170666255385c68db9c056697852e8f752b35/space_packet_parser/xarr.py) recognizes it as a single input. The [reader setup](https://github.com/drkmtr1/space_packet_parser/blob/087170666255385c68db9c056697852e8f752b35/space_packet_parser/generators/utils.py) accepts blocking binary readers and defaults to positive 4,096-byte requests for unknown-length streams. The CCSDS packet length field counts data bytes minus one; with a six-byte header, a count of C means a complete frame occupies 7 + C bytes before any extra prefix. Short reads are joined rather than treated as complete records.

Clean end-of-input stops quietly on unknown-length streams; incomplete records are warned about and discarded on the CCSDS and fixed-length routes. The caller retains ownership of their reader. Cloud-style path objects use their own opener and close hook, so configured cleanup can run. No new runtime dependencies were added. See related upstream [file-like support #183](https://github.com/lasp/space_packet_parser/pull/183) and [memory-use issue #185](https://github.com/lasp/space_packet_parser/issues/185).

## Initial reported validation

The results below apply to the initial submitted revision `087170666255385c68db9c056697852e8f752b35`, not the subsequent review correction. They are transcribed from the [public PR description](https://github.com/lasp/space_packet_parser/pull/305), which names the experimental conditions and limitations. They were not rerun for this portfolio entry; the private report and raw logs remain private.

![Reported complete decoded records out of 130: path 130 to 130, open file 0 to 130, response stream 113 to 130.](../assets/lasp-packet-counts.png)

| Windows synthetic telemetry (expected 130 records) | Baseline | Revised |
|---|---:|---:|
| Local file path (control) | 130 | 130 |
| Single open file handle | 0 | 130 |
| botocore response body | 113 | 130 |
| Cache files left after eight emulated downloads | 8 | 0 |

Each synthetic packet was nine bytes, including a line feed in its payload. The PR reports six decoded fields checked in order, with no warnings on the revised source. The file and botocore experiments used Windows CPython 3.12.16 and botocore 1.45.5. Offline cloudpathlib 0.26.0 checks retained all eight source objects and removed eight 1,170-byte cache files (9,360 bytes). A universal-pathlib 0.3.11 memory path decoded two packets as expected; this was not a live-service test.

| Reported qualification on Ubuntu 26.04.1 LTS x86-64 | Baseline | Revised |
|---|---:|---:|
| Full suite per interpreter (Python 3.10–3.14) | 494 passed | 517 passed |
| Same new regressions per interpreter | 2/23 | 23/23 |
| Adversarial checks (Python 3.12.16) | Not reported for final baseline panel | 102/102 |
| Framing checks (Python 3.12.16) | Not reported for final baseline panel | 70/70 |
| Existing benchmark thresholds met, five interpreters × nine benchmarks × two paired orders | 90/90 | 90/90 |

CCSDSPy 2.1.0 served as the reference parser for ordered CTIM and synthetic packets under seekable and fragmented inputs. The highest reported revised normalized JPSS mean was 0.750 s against a 0.800 s limit. Timing varied; the measurements establish no speedup. Static checks, builds, examples and changed-file pre-commit checks were reported passing, with inherited documentation and example warnings. These were private workflow results reported publicly in the submission, not the upstream project's CI.

## December 20 review follow-up

An [automated Copilot review](https://github.com/lasp/space_packet_parser/pull/305#discussion_r4992719134) identified a remaining defect: a compressed stream over a pipe could fail if a wrapper forwarded its file descriptor but did not inherit from the standard binary I/O classes. Seeking to the end drains the pipe; trying to rewind can then fail because a pipe cannot move backward.

The [follow-up commit](https://github.com/lasp/space_packet_parser/commit/e2683c173e1c2509a087bc8941ee11838959e81f) checks available file descriptors for pipe-backed readers before seeking, regardless of class ancestry. It also avoids forcing spooled temporary files onto disk when probing directly available descriptors, and preserves real descriptor I/O errors rather than treating them as unsupported descriptor access. The [updated regression file](https://github.com/drkmtr1/space_packet_parser/blob/e2683c173e1c2509a087bc8941ee11838959e81f/tests/unit/test_generators/test_binary_sources.py) covers direct and wrapped gzip readers, spool rollover avoidance, and error propagation. The public code includes two-packet direct/wrapped regression fixtures; the separate public reply reports a three-packet verification.

### Latest reported qualification

The [posted response](https://github.com/lasp/space_packet_parser/pull/305#discussion_r4993071568) reports the following for `e2683c173e1c2509a087bc8941ee11838959e81f` on native Ubuntu x86-64. The public reply is the source for these results; the portfolio update did not rerun or inspect the underlying private report.

| Check | Reported outcome |
|---|---|
| Full test suite, each CPython 3.10–3.14 | 520 passed per interpreter |
| Direct and wrapped gzip readers | All 3 expected packets in order on each interpreter, as reported |
| Seekable file, short-read and offline cloud-cache checks | Passed |
| Unchanged benchmark gates, initial paired run | Baseline 88/90; revised 88/90 |
| Python 3.11 JPSS timing | Both revisions exceeded the limit in both execution orders |
| Fresh Ubuntu VM repeat | All 36 limits met, including JPSS on both revisions |

Both revisions missed the same timing threshold in the initial campaign and passed on repeat. That supports the absence of a consistent revision-specific regression in these observations, without proving that performance is identical or that every future run will pass. No speedup is claimed. The 90/90 figures and Windows packet-count chart above are historical results for the initial submission only.

## Engineering relevance and limitations

This demonstrates telemetry data integrity, binary protocol framing, stream and resource-management interfaces, regression testing and verification of engineering ingestion infrastructure. The documented Libera problem establishes a practical use case; the synthetic and offline results do not show a fix deployed in Libera, SpaceX or any flight system.

The reader expects blocking byte reads and accurate seek metadata. The latest correction handles wrappers that expose or forward a usable pipe descriptor. A wrapper that hides that descriptor while falsely advertising seek support remains outside the documented contract; no broader compression or nonblocking-stream support is claimed. Path inputs are still read in full and the resulting dataset accumulates in memory; there is no total memory bound or live cloud performance claim. The public submission does not report macOS or operational qualification.

## Reproduction and status

Compare the pinned base, initial submission and latest head using the public regression file and [reproduction guide](../examples/README.md#reproduce-the-lasp-space-packet-parser-evidence). The [chart data](../assets/lasp-packet-counts.csv) and [plotter](../examples/plot_lasp.py) reproduce the reported packet counts without rerunning experiments.

GitHub verified the PR was open and unmerged on December 20, 2026 HST, targeting main with head `e2683c173e1c2509a087bc8941ee11838959e81f`. Both upstream pre-commit and Read the Docs statuses were successful at this check. The separate [GitHub Actions CI run](https://github.com/lasp/space_packet_parser/actions/runs/50628528724) reported `action_required` with zero jobs on December 20, 2026 HST; no hosted numerical or functional suite pass is claimed. The Copilot discussion remains unresolved even though a correction and public response have been posted. No human maintainer acceptance, merge, release, or deployment is claimed. See [upstream checks and discussion](https://github.com/lasp/space_packet_parser/pull/305).

## Attribution

William Shin Groah directed the research and set verification and approval requirements. As disclosed in the public PR, OpenAI tools developed the initial implementation; a separate ChatGPT Work Mode agent reviewed the earlier candidate. A separate Codex session found defects, revised the solution and verified it on Windows and Ubuntu, as reported in the PR. The implementation, review and measurements were AI-assisted. The upstream team supplied the original code; its license remains in the upstream repository.
