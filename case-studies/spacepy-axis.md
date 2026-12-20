# SpacePy and the weight of each reading

**Open · submitted December 19, 2026 HST** · [PR #871](https://github.com/spacepy/spacepy/pull/871) · [Tested commit](https://github.com/drkmtr1/spacepy/commit/444b1384f6595b700354d5811fa5d0bcc2474b61) · [Regression tests](https://github.com/drkmtr1/spacepy/blob/444b1384f6595b700354d5811fa5d0bcc2474b61/tests/test_datamanager.py) · [Measurements](../assets/spacepy-axis-data.md) · [Reproduce](../examples/README.md#reproduce-the-spacepy-examples)

The original report used ten rows and ten columns. Each column had a coordinate. SpacePy matched the ten coordinates to the rows first, although the caller selected the column axis. Grouping by coordinate then failed. Inserting an explicit row dimension in the coordinate array worked around the error.

During investigation, a second example produced plausible numbers with the wrong meaning. Consider two readings of channels A and B. Give the second reading three times the weight of the first.

| Reading | Channel A | Channel B | Weight |
|---|---:|---:|---:|
| First | 1 | 2 | 1 |
| Second | 5 | 10 | 3 |

Channel A should give (1 + 3 × 5) / 4 = **4**. The original code returned 3. Both readings in a channel received the same weight, so the weight canceled in the average. Channel B similarly returned 6 instead of 8. Checking only the total weight would have missed the problem. Both implementations give 8 in total, but the original divides it between channels as 2 and 6.

![The original mean stays at 3. The corrected mean follows the weighted formula and reaches 4 when the second weight is 3.](../assets/spacepy-axis.png)

## Proposed change

Local commit `444b1384f6595b700354d5811fa5d0bcc2474b61` applies a matching coordinate vector along the requested axis. It moves weights with their samples and expands a shared coordinate over the samples it represents. In the [documented pitch-angle example](https://github.com/spacepy/spacepy/blob/fe61c254b6329fcb8e84d83804c7d82bcc22820d/spacepy/datamanager.py#L799-L817), matching by size alone could confuse equally long time and detector axes.

For ambiguous arrays, spell out which axes vary. Given data of shape (2, 2, 2) and sample axis 0, the coordinate shape (1, 2) can mean (1, 2, 1) or (1, 1, 2). The distinction changes which measurements reach a bin. In this case the proposed code asks the caller to insert the singleton axis. Some previously returning calls will now raise. Where the first ordered match already spans the sample axis, the code retains that interpretation and warns about alternatives. Callers that treat warnings as errors should spell out the shape for coordinates, weights and array half-widths.

## Local evidence

| Synthetic check | [Upstream fe61c25](https://github.com/spacepy/spacepy/commit/fe61c254b6329fcb8e84d83804c7d82bcc22820d) | Axis proposal |
|---|---|---|
| Square array with a coordinate vector | Count and mean both raised | 300 cells matched in each mode |
| Explicit square workaround | 300 cells matched in each mode | Same |
| Example at weights 1 and 3 | Means 3 and 6, counts 2 and 6 | Means 4 and 8, counts 4 and 4 |
| Ten weight settings, two channels and three statistics | 6 of 60 scalar outputs matched | 60 of 60 matched |

The sweep includes the example above. Equal weights conceal the defect. The statistics are count, mean and propagated uncertainty under independent errors. These synthetic checks cannot establish a failure rate in observations. The axis change leaves floating-point interval arithmetic unchanged.

## Contribution disclosure

William Shin Groah directed the investigation and set the verification and approval requirements. OpenAI ChatGPT and Codex researched the defects, wrote and revised code, ran tests, reviewed the results and drafted the materials. The SpacePy team supplied the upstream implementation. The issue reporter supplied the square example and workaround. This record claims local software verification only.

## Verification and review status

The installed local suite ran 1,247 unit tests, including the same five expected failures as upstream. All 13 integration tests and the strict HTML documentation build passed under Windows x64 emulation on Arm64. Numerical checks also ran on native Arm64. [GitHub Actions](https://github.com/spacepy/spacepy/actions/runs/50602511879) reported `action_required` with zero jobs at submission. The proposal was open at the time of verification.
