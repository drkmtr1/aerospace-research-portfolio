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
- [AHRS](../case-studies/ahrs.md) — half-turn attitude conversion and mixed-precision TRIAD.

Use upstream build instructions and the stated reference conditions. Full private research archives are retained separately. The portfolio is a public evidence index, not a replacement for those comprehensive experiment packages.

## 4. Reproduce the AHRS half-turn correction

Run this Bash example from a fresh portfolio checkout with Git, [uv](https://docs.astral.sh/uv/) and Python 3.12. Leave the sibling directories `ahrs-source`, `ahrs-baseline` and `ahrs-revised` free for the checkout and isolated environments. The example generates synthetic observations and requires no sensor logs or kernel files.

```bash
set -eu
git clone https://github.com/Mayitzin/ahrs.git ../ahrs-source
git -C ../ahrs-source fetch origin refs/pull/157/head
for stage in baseline revised; do
    ref=f462829fec845d3bd32f296bdae773e2f6acd98a
    if test "$stage" = revised; then ref=0ae66be1a0631a0d711708903f620e948a28ec14; fi
    git -C ../ahrs-source checkout --detach "$ref"
    test "$(git -C ../ahrs-source rev-parse HEAD)" = "$ref"
    envdir="../ahrs-$stage"
    uv venv --python 3.12 "$envdir"
    py="$envdir/bin/python"
    if test -f "$envdir/Scripts/python.exe"; then py="$envdir/Scripts/python.exe"; fi
    uv pip install --python "$py" numpy==2.3.5 docutils==0.23.2 pytest==9.2.0 ../ahrs-source
    "$py" examples/reproduce_ahrs.py --expect "$stage" --csv "../ahrs-$stage.csv"
    "$py" -m pytest -q ../ahrs-source/tests
done
uv pip install --python "$py" matplotlib==3.10.8
"$py" examples/plot_ahrs.py
```

These commands ran in Git Bash on Windows with CPython 3.12.16. The baseline reports identity for a 180° yaw, fails all 289 direct half turns on each path and emits a batch division warning. The revision recovers the yaw and passes all 289 without that warning. The mixed-precision TRIAD result changes from 16/1,024 to 1,024/1,024 within 1 µrad. The suites passed 260 and 266 tests respectively, plus two subtests each.

The [example](reproduce_ahrs.py) writes new CSVs beside the checkout. Compare them with the [published measurements](../assets/ahrs-data.md). Small rounding differences can occur across platforms. The [plotter](plot_ahrs.py) reads the checked-in CSVs and regenerates `assets/ahrs-triad.png`. To plot a fresh run, use the new CSVs in a separate copy of the portfolio. The broader high-precision and CSPICE checks are documented in [PR #157](https://github.com/Mayitzin/ahrs/pull/157).

## Reproduce the SpacePy examples

Run from this portfolio's root in PowerShell 7 with Git and Python 3.12. The examples verify the imported revision and use synthetic inputs. The baseline reproduces the defects and the pull request heads exercise the two proposed changes. NumPy 2.3.5 and Matplotlib 3.10.8 were used for the saved results. Rendering can vary with platform and fonts.

```powershell
$ErrorActionPreference = 'Stop'
$PSNativeCommandUseErrorActionPreference = $true
$work = Join-Path ([System.IO.Path]::GetTempPath()) ("spacepy-replay-" + [guid]::NewGuid())
New-Item -ItemType Directory -Path $work | Out-Null
py -3.12 -m venv "$work/env"
$py = "$work/env/Scripts/python.exe"
& $py -m pip install numpy==2.3.5 matplotlib==3.10.8
$env:SPACEPY = "$work/settings"
$env:MPLCONFIGDIR = "$work/mpl"
$env:OPENBLAS_NUM_THREADS = '1'
$env:PYTHONNOUSERSITE = '1'
git -c core.autocrlf=false clone --no-checkout https://github.com/spacepy/spacepy.git "$work/source"
git -C "$work/source" config core.autocrlf false
git -C "$work/source" fetch origin refs/pull/871/head refs/pull/872/head
$base = 'fe61c254b6329fcb8e84d83804c7d82bcc22820d'
$tested = @{
    axis = '444b1384f6595b700354d5811fa5d0bcc2474b61'
    interval = 'b8fb0e92bdc348699aeba58ecbfd43c9ba129e44'
}
$env:PYTHONPATH = "$work/source"
foreach ($study in 'axis','interval') {
    foreach ($state in 'base','revised') {
        $commit = if ($state -eq 'base') { $base } else { $tested[$study] }
        git -C "$work/source" checkout --detach $commit
        & $py -B "examples/reproduce_spacepy_$study.py" $commit "$work/spacepy-$study-$state.csv"
    }
    & $py -B examples/plot_spacepy.py $study $work "$work/spacepy-$study.png"
}
```

An expected matrix dimension exception on the baseline is checked separately for count and mean. The weight sweep compares 60 scalar outputs, and the interval script compares 72. A successful baseline run means the expected defects were reproduced. The [plotter](plot_spacepy.py) counts agreement with the numerical references and verifies all revised values before rendering. See the [axis record](../assets/spacepy-axis-data.md) and [interval record](../assets/spacepy-interval-data.md) for denominators, clipping and uncertainty assumptions.


## Reproduce the LASP Space Packet Parser evidence

The [public PR #305](https://github.com/lasp/space_packet_parser/pull/305) reports a comparison against the same binary inputs on two pinned revisions. The regression file is new in the proposal. Run it on both revisions from separate checkouts and environments; copy only the new test file onto the baseline for an equivalent comparison. The following Linux/macOS shell instructions are proposed replay commands based on the public test file and project metadata; they have not been executed for this portfolio entry. Use Python 3.12 and compatible dependencies.

```bash
git clone https://github.com/lasp/space_packet_parser.git lasp-source
git -C lasp-source fetch origin refs/pull/305/head
git -C lasp-source worktree add --detach ../lasp-baseline b14d4e23c70dd678170074c486eb5b9dea0b8cfc
git -C lasp-source worktree add --detach ../lasp-revised 087170666255385c68db9c056697852e8f752b35
for stage in baseline revised; do
  (
    cd "lasp-$stage"
    python3.12 -m venv .venv
    .venv/bin/python -m pip install '.[test]'
    if [ "$stage" = baseline ]; then
      cp ../lasp-revised/tests/unit/test_generators/test_binary_sources.py tests/unit/test_generators/
    fi
    .venv/bin/python -m pytest tests/unit/test_generators/test_binary_sources.py
  )
done
```

Run the original full suite before adding the new test file to the baseline. The PR reports 2 of 23 new regressions passing on the baseline and all 23 on the revision on each of five Ubuntu Python interpreters. See the [case study](../case-studies/lasp-space-packet-parser.md) for the full reported verification scope. This replay exercises the published focused tests, not the separate private benchmark and synthetic dataset campaigns.

Regenerate the portfolio figure from the publicly reported counts:

```bash
python -m pip install matplotlib
python examples/plot_lasp.py
```

The plotter reads [the data CSV](../assets/lasp-packet-counts.csv). No raw private logs, datasets, or reports are included.

### Replay the December 20 review correction

The historical commands above remain pinned to the initial submission, so the original evidence is reproducible. To exercise the latest review correction, from the same directory after fetching PR #305, create a new worktree and environment:

```bash
git -C lasp-source fetch origin refs/pull/305/head
git -C lasp-source worktree add --detach ../lasp-review-revised e2683c173e1c2509a087bc8941ee11838959e81f
cd lasp-review-revised
python3.12 -m venv .venv
.venv/bin/python -m pip install '.[test]'
.venv/bin/python -m pytest tests/unit/test_generators/test_binary_sources.py
.venv/bin/python -m pytest
```

These are proposed replay commands, not newly executed validation. The [public review reply](https://github.com/lasp/space_packet_parser/pull/305#discussion_r4993071568) reports 520 tests passed per interpreter on native Ubuntu for Python 3.10–3.14, with direct and wrapped gzip checks passing. It also reports initial benchmark results of 88/90 on both revisions and a successful fresh-VM repeat of all 36 limits. The earlier chart remains tied to the initial submitted revision; the follow-up's raw private artifacts are not included.
