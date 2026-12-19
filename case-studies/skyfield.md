# Skyfield — Lunar reference-frame coverage

[Portfolio index](../README.md) | [Pull request #1167](https://github.com/skyfielders/python-skyfield/pull/1167) | [Published patch](https://github.com/skyfielders/python-skyfield/pull/1167/files)

**Status at portfolio creation (2026-12-18 HST)** — Open · submitted. Live review and merge status are available on the pull request.

| Revision | Commit |
|---|---|
| Upstream baseline | [`31a6ed7`](https://github.com/skyfielders/python-skyfield/commit/31a6ed7584cd09b6e48e07546a4b5921e1cd5bb4) |
| Tested contribution | [`421726e`](https://github.com/drkmtr1/python-skyfield/commit/421726e67b21254791957c9c5c1fa887150a4e4d) |

## Documented problem

JPL's `moon_pa_de440_200625.bpc` contains two orientation segments for frame 31008. The baseline loaded both, but chose only the final one when building the frame. A 2019 lunar-site example failed with an out-of-range error referring to coverage beginning in 2426, despite earlier valid data.

## Technical approach

- Select the last loaded segment covering the requested date, consistent with [NAIF binary PCK priority rules](https://naif.jpl.nasa.gov/pub/naif/toolkit_docs/C/req/pck.html#Loading%20Binary%20PCK%20Kernels).
- Batch dates by segment, restore input order, retain manually selected segments and raise an explicit error for gaps.
- Compare fractional-day endpoints carefully, promote lower-precision inputs, and move an evaluation value inward by one representable step only when conversion would otherwise round a covered endpoint outside its record.
- Preserve calendar TDB input through the time conversion path to avoid moving the first covered midnight outside the record.

## Reported validation

![Skyfield passes 81,793 of 401,793 daily dates per frame at baseline and all 401,793 after revision](../assets/skyfield-verification.png)

*Reported targeted comparison from the upstream PR; plotting data and code are available in the [reproduction guide](../examples/README.md).*

| Check | Result |
|---|---|
| Daily comparison per frame (double-precision Julian dates) | 81,793/401,793 baseline → 401,793/401,793 |
| Independent method | CSPICE N0067 with the same JPL coefficients |
| Additional synthetic record calls | 9,280 passed including adjacent gap rejections |
| Regression tests | Eight added cases; seven failed on baseline and one protects manual override |
| Pinned code suite | 594 passed |
| Documentation examples | 293 passed |
| Modern NumPy 2.3.5 | All 15 planetary tests passed |

Checks cover both MOON_PA_DE440 and MOON_ME_DE440_ME421, rotation and rate matrices, and a lunar site state. Calendar dates and exactly representable float32 midnights also passed.

## Engineering relevance and limitations

Applications using lunar surface locations and frame transformations require valid orientation data for the requested epochs. Restoring supported date coverage improves the reliability of astronomical computations and simulations using these inputs. The checks establish agreement with a reference implementation for identical coefficients. They do not independently improve or validate the underlying physical lunar ephemeris.

Promotion cannot recover precision lost before input. A pre-existing UTC datetime-list failure remains with NumPy 2.3.5, including on the baseline. A separate local integration with [PR #1160](https://github.com/skyfielders/python-skyfield/pull/1160) passed all 595 tests. Its unrelated fix was left outside this contribution.

## Source and review trail

- [Lunar frame report (#952)](https://github.com/skyfielders/python-skyfield/issues/952)
- [Binary segment selection report (#960)](https://github.com/skyfielders/python-skyfield/issues/960)
- [Related segment selection discussion (#837)](https://github.com/skyfielders/python-skyfield/issues/837)

### Changed source and test files at the tested revision

- [`documentation/planetary.rst`](https://github.com/drkmtr1/python-skyfield/blob/421726e67b21254791957c9c5c1fa887150a4e4d/documentation/planetary.rst)
- [`skyfield/planetarylib.py`](https://github.com/drkmtr1/python-skyfield/blob/421726e67b21254791957c9c5c1fa887150a4e4d/skyfield/planetarylib.py)
- [`skyfield/tests/test_planetarylib.py`](https://github.com/drkmtr1/python-skyfield/blob/421726e67b21254791957c9c5c1fa887150a4e4d/skyfield/tests/test_planetarylib.py)
- [`skyfield/tests/test_timelib.py`](https://github.com/drkmtr1/python-skyfield/blob/421726e67b21254791957c9c5c1fa887150a4e4d/skyfield/tests/test_timelib.py)
- [`skyfield/timelib.py`](https://github.com/drkmtr1/python-skyfield/blob/421726e67b21254791957c9c5c1fa887150a4e4d/skyfield/timelib.py)

To reproduce the changes, retrieve the upstream repository and compare the pinned base and contribution revisions. The following commands fetch the public PR head and verify that the recorded commit is available before checking it out.

```bash
git clone https://github.com/skyfielders/python-skyfield.git skyfield-reproduction
cd skyfield-reproduction
git fetch origin refs/pull/1167/head
git checkout --detach 421726e67b21254791957c9c5c1fa887150a4e4d
```

Use the project's installation and test instructions at that revision, then run the linked regression tests and the applicable upstream suites. The recorded independent reference comparisons and limitations are summarized in the PR description. The complete local research archives are retained privately; this repository links to the public implementation and tests.

## Contribution disclosure

Submitted by [@drkmtr1](https://github.com/drkmtr1). ChatGPT and OpenAI Codex assisted with investigation, mathematical analysis, implementation, testing and writing. See the upstream discussion for project maintainer decisions. Original project licenses and attribution remain applicable.
