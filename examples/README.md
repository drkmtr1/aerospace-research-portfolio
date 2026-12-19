# Reproduce and examine the evidence

[Portfolio home](../README.md) · [Contribution record](../CONTRIBUTIONS.md)

## 1. Run the batman defect reproduction

The example calls the public API on synthetic central primary and secondary events. It compares fluxes with closed-form uniform-disk geometry. No catalog data or proprietary software is needed. Use Python 3.12 and a working C compiler; other compatible Python versions may work.

Clone this portfolio and the upstream project into sibling directories:

```bash
git clone https://github.com/drkmtr1/aerospace-research-portfolio.git
git clone https://github.com/lkreidberg/batman.git batman-reproduction
cd batman-reproduction
git fetch origin refs/pull/90/head
git checkout --detach 3c69c4381d9785cd4d06e898c2cdf83b22ffb365
python3.12 -m venv ../batman-base-env
../batman-base-env/bin/python -m pip install . numpy
cd ../aerospace-research-portfolio
../batman-base-env/bin/python examples/reproduce_batman.py --expect baseline --csv /tmp/batman-baseline.csv
```

For the revised implementation:

```bash
cd ../batman-reproduction
git checkout --detach ab4e1002bea239f921ce39f712bf46887445c381
python3.12 -m venv ../batman-revised-env
../batman-revised-env/bin/python -m pip install . numpy pytest
cd ../aerospace-research-portfolio
../batman-revised-env/bin/python examples/reproduce_batman.py --expect corrected --csv /tmp/batman-revised.csv
```

Commands target Linux/macOS shell syntax. On Windows use the virtual environment's Scripts/python.exe and an appropriate build toolchain. Run the two examples separately to avoid importing a stale or incorrect package. The script prints the imported path. A PASS confirms the expected baseline or corrected behavior, not all scientific requirements.

| Check | Baseline | Revised | Independent analytic value |
|---|---:|---:|---:|
| Primary normalized flux, radius ratio 0.5009 | 0.75000000 | 0.74909919 | 0.74909919 |
| Secondary normalized flux, radius ratio 2, planet/star flux ratio 0.1 | NaN | 1.07500000 | 1.07500000 |
| Distinct fluxes across 399 radii within 0.001 of 0.5 | 1 | 399 | 399 |

Both modes were run successfully against the pinned code during portfolio preparation. The primary reference is 1 − p² for an interior planet at conjunction; for a planet of radius ratio p > 1 behind the star the secondary flux is 1 + fp(1 − 1/p²), using batman's normalization. Both assume uniform disks. The wider validation scope and full test results are in the [batman case study](../case-studies/batman.md).

## 2. Recreate the figures

From the portfolio root:

```bash
python -m pip install numpy matplotlib
python examples/plot_results.py
```

- [Verification counts](../assets/verification-counts.csv): transcribed from the three upstream PR reports. The plotter does not rerun those studies.
- [Baseline sweep](../assets/batman-baseline.csv) and [revised sweep](../assets/batman-revised.csv): 601 modeled and analytic fluxes measured by the standalone demonstration.

To regenerate the batman plot with newly measured data, replace the corresponding sweep CSVs with your own output before running the plot generator. Preserve the published CSVs if comparing results.

## 3. Inspect and run the upstream regressions

Each case study includes exact base and revised SHAs, public source/test links, reference methods, and pinned checkout instructions:

- [ADAM Core](../case-studies/adam-core.md) — universal Kepler formulation, Python and Rust regression suites.
- [Skyfield](../case-studies/skyfield.md) — binary PCK segment selection and boundary tests.
- [LambertHub](../case-studies/lamberthub.md) — multi-revolution branch and precision regressions.
- [batman](../case-studies/batman.md) — uniform-disk geometry and public API tests.

Use upstream build instructions and the stated reference conditions. Full private research archives are retained separately. The portfolio is a public evidence index, not a replacement for those comprehensive experiment packages.
