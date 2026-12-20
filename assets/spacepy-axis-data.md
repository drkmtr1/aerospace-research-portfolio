# SpacePy axis measurements

[Case study](../case-studies/spacepy-axis.md) · [Reproduction](../examples/README.md) · [Figure](spacepy-axis.png)

| Source | Commit | Measurements |
|---|---|---|
| [Upstream](https://github.com/spacepy/spacepy/commit/fe61c254b6329fcb8e84d83804c7d82bcc22820d) | `fe61c254b6329fcb8e84d83804c7d82bcc22820d` | [Baseline CSV](spacepy-axis-base.csv) |
| Local axis proposal | `444b1384f6595b700354d5811fa5d0bcc2474b61` | [Revised CSV](spacepy-axis-revised.csv) |

The [script](../examples/reproduce_spacepy_axis.py) verifies the imported module against Git and checks the reported 10 × 10 example. Ten equally spaced coordinates fall in zero-based bins 1, 4, …, 28 of thirty. With one observation in each occupied bin, mean and count are both 1 there. Empty bins have count 0 and missing mean. The script checks each mode separately, including the explicit workaround. These outputs are outside the weight sweep.

## Weight sweep

Rebin the rows of [[1, 2], [5, 10]] into one bin [0, 1), using coordinates 0.25 and 0.75 and weights 1 and r. For channel values a and b, the total weight is 1 + r and the expected mean is (a + rb)/(1 + r). For the uncertainty check alone, treat the same numbers as independent standard deviations. The standard uncertainty is √(a² + r²b²)/(1 + r). The script computes weighted means and variances with rational arithmetic, then takes a floating square root for the latter. It compares each output with its binary64 reference at relative tolerance 2 × 10⁻¹⁵ and zero absolute tolerance.

| Statistic | Baseline matches out of 20 | Axis matches out of 20 | Largest absolute difference on axis branch |
|---|---:|---:|---:|
| Weighted count | 2 | 20 | 0 |
| Mean | 2 | 20 | 0 |
| Independent uncertainty | 2 | 20 | 8.89 × 10⁻¹⁶ or less |

The [plotter](../examples/plot_spacepy.py) shows only channel A's mean. The curve gives the analytic result. Symbols show measured values at ten ratios. Each ratio uses three calls returning two channels each, so the 60 scalars come from 30 calls per revision. The equal-weight case accounts for every baseline match. This deliberately repeated example gives no estimate of how often a failure occurs.

These measurements used local source checkouts on a Snapdragon Arm64 Windows host running x64 Python 3.12.16 under emulation, with NumPy 2.3.5 and Matplotlib 3.10.8. No new Linux or macOS run, hosted CI result or upstream release is claimed.
