# LambertHub — Multi-revolution Lambert solver

[Portfolio index](../README.md) | [Pull request #216](https://github.com/jorgepiloto/lamberthub/pull/216) | [Published patch](https://github.com/jorgepiloto/lamberthub/pull/216/files)

**Status at portfolio creation (2026-12-18 HST)** — Open · submitted. Live review and merge status are available on the pull request.

| Revision | Commit |
|---|---|
| Upstream baseline | [`78790bb`](https://github.com/jorgepiloto/lamberthub/commit/78790bb4c5623c47097e639dd4c15bdc6e2d9744) |
| Reported numerical validation | [`7c9db97`](https://github.com/drkmtr1/lamberthub/commit/7c9db975b0654561b63376d95a949eb8a1b1907d) |
| Current head · documentation only | [`b9816ca`](https://github.com/drkmtr1/lamberthub/commit/b9816cad835df07d35af362a79ed8a50a1fd4313) |

## Documented problem

The Lambert problem determines a two-body transfer orbit from two position vectors and a specified flight duration. For a given multi-revolution transfer, two solutions may exist on either side of the minimum-time point. In the reported example both path parameters were positive, approximately 0.02305 and 0.26387, while the minimum was near 0.14598. Splitting the search at zero left one bracket without a root; an unrestricted iteration could cross to the other branch.

## Technical approach

- Preserve the true minimizing parameter and bracket each solution on its own side of the minimum.
- Route crossing steps through a bracketed solver; account for the long-way transfer sign convention and correct the minimum equation's fallback derivative.
- Remove a pole at zero in the minimum equation and use the monotone transform `sqrt(1 - (Tmin/T)^(2/3))` to improve conditioning near the minimum and endpoints.
- Retain triangle-perimeter rounding corrections and use compensated arithmetic for the small time residual in near-coincident-root cases.

The public function signature remains unchanged.

## Reported validation

![LambertHub baseline passes 316 of 864 feasible requests and revised solver passes all 864](../assets/lamberthub-verification.png)

*Reported targeted comparison from the upstream PR; plotting data and code are available in the [reproduction guide](../examples/README.md).*

| Check | Result |
|---|---|
| 60-digit independent conic endpoint-velocity reference | 316/864 baseline → 864/864 at 10⁻⁸ km/s tight threshold |
| Comparison against Gooding on that panel | Gooding also passed 864/864 |
| Infeasible cases in that panel | 288/288 correctly rejected by revision |
| Additional 65-digit near-minimum checks | 4,340 feasible passes and 4,340 below-minimum rejections in both JIT modes |
| Two Gooding comparison panels | 2,000 requests each passed at ordinary 10⁻⁴ km/s threshold with maxiter=10 |
| Independent DOP853 integration | Both reported branches reach target after 1.33 turns |
| Functional suite | 258 passed with JIT enabled and disabled |
| Optional benchmarks | 175 passed separately |
| Added regression cases | 12 passed |

The five-revolution test 0.355 ns above its minimum includes independent endpoint velocities and rejection below the minimum. The revised solver addresses the previously failing tight-accuracy case while retaining the original threshold.

## Upstream CI update (December 20, 2026 HST)

The [original run](https://github.com/jorgepiloto/lamberthub/actions/runs/50418334378) checked `7c9db975b0654561b63376d95a949eb8a1b1907d` against the pinned baseline. The [style check](https://github.com/jorgepiloto/lamberthub/actions/runs/50418334378/job/156265467006) found 255 of 256 items documented (99.6% against a 100% requirement). The nested [`scaled_time` helper](https://github.com/drkmtr1/lamberthub/blob/7c9db975b0654561b63376d95a949eb8a1b1907d/src/lamberthub/universal_solvers/der.py#L239-L250) lacked a docstring. Ruff, type checking, documentation style and build, changelog and Actions security checks passed. GitHub skipped the numerical tests, benchmarks and library build.

The [follow-up commit](https://github.com/drkmtr1/lamberthub/commit/b9816cad835df07d35af362a79ed8a50a1fd4313) adds only that docstring. The [new GitHub Actions run](https://github.com/jorgepiloto/lamberthub/actions/runs/50729537181) for `b9816cad835df07d35af362a79ed8a50a1fd4313` reported `action_required` with zero jobs executed. The PR was open and unmerged at this check. The reference comparisons above still describe `7c9db97`.

## Engineering relevance and limitations

Lambert solvers support preliminary transfer design and broad trajectory surveys, including [NASA's Trajectory Browser](https://trajbrowser.arc.nasa.gov/user_guide.php). Correct branch selection prevents omission of feasible two-body transfer options in this solver. This is an improvement to the Der implementation; an existing Gooding method already passed the original independent panel. The targeted tests do not establish superiority over all solvers, operational failure rates, fuel savings or guarantees at the limits of floating-point feasibility. The unrelated Negrete report remains outside the scope of the PR.

## Source and review trail

- [Original multi-revolution failure (#209)](https://github.com/jorgepiloto/lamberthub/issues/209)

### Changed source and test files at the tested revision

- [`src/lamberthub/universal_solvers/der.py`](https://github.com/drkmtr1/lamberthub/blob/7c9db975b0654561b63376d95a949eb8a1b1907d/src/lamberthub/universal_solvers/der.py)
- [`tests/tests_universal_solvers/test_der_branches.py`](https://github.com/drkmtr1/lamberthub/blob/7c9db975b0654561b63376d95a949eb8a1b1907d/tests/tests_universal_solvers/test_der_branches.py)

To reproduce the changes, retrieve the upstream repository and compare the pinned base and contribution revisions. The following commands fetch the public PR head and verify that the recorded commit is available before checking it out.

```bash
git clone https://github.com/jorgepiloto/lamberthub.git lamberthub-reproduction
cd lamberthub-reproduction
git fetch origin refs/pull/216/head
git checkout --detach 7c9db975b0654561b63376d95a949eb8a1b1907d
```

Use the project's installation and test instructions at that revision, then run the linked regression tests and the applicable upstream suites. The recorded independent reference comparisons and limitations are summarized in the PR description. The complete local research archives are retained privately; this repository links to the public implementation and tests.

## Contribution disclosure

Submitted by [@drkmtr1](https://github.com/drkmtr1). ChatGPT and OpenAI Codex assisted with investigation, mathematical analysis, implementation, testing and writing. See the upstream discussion for project maintainer decisions. Original project licenses and attribution remain applicable.
