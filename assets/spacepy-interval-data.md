# SpacePy interval measurements

[Case study](../case-studies/spacepy-interval.md) · [Reproduction](../examples/README.md) · [Figure](spacepy-interval.png)

| Source | Commit | Measurements |
|---|---|---|
| [Upstream](https://github.com/spacepy/spacepy/commit/fe61c254b6329fcb8e84d83804c7d82bcc22820d) | `fe61c254b6329fcb8e84d83804c7d82bcc22820d` | [Baseline CSV](spacepy-interval-base.csv) |
| Local interval proposal | `b8fb0e92bdc348699aeba58ecbfd43c9ba129e44` | [Revised CSV](spacepy-interval-revised.csv) |

The [script](../examples/reproduce_spacepy_interval.py) computes intersections in rational arithmetic from the exact binary64 inputs. A sample with center x and half-width d contributes the length shared by [x − d, x + d] and [3, 4), divided by 2d. For the clipped examples there is positive support in just one bin, so each fraction becomes 1. Reflecting signs repeats every test with the opposite edge at −3 and bin [−4, −3).

| CSV case | Center x | Half-width d | Measurement | Standard uncertainty | Weight |
|---|---:|---:|---:|---:|---:|
| step k, k = −2, −1, 0, 1, 2 | 1 + k × 2⁻⁵² | 2 | 7 | 0.5 | 1 |
| near_miss | Largest binary64 below 1 | 2 | 7 | 0.5 | 1 |
| tiny | 2⁻⁶⁰ | 3 | 7 | 0.5 | 1 |
| weighted, first | 1 + 2⁻⁵² | 2 | 7 | 0.5 | 1 |
| weighted, second | 2⁻⁶⁰ | 3 | 11 | 0.25 | 3 |

For each sample, multiply its weight by its fraction to get a coefficient. The count is the sum of these coefficients. Normalize the coefficients by the count for the mean. For independent uncertainties, square each normalized coefficient, multiply by its input variance and sum, then take a square root. The calculation retains exact rational counts, means and variances until conversion for comparison and the floating square root. At zero count the mean and uncertainty should both be missing. The comparator requires equal missing positions, zero absolute tolerance and 2 × 10⁻¹⁵ relative tolerance.

Eight configurations per direction run without clipping. The four having positive support also run with clipping. The resulting 24 cases each produce one count, one mean and one uncertainty in separate API calls. [The plot](../examples/plot_spacepy.py) shows the five unclipped step cases on the positive side only. It scales the fractions by 2⁵⁴ to display a lost count without rounding it to zero.

| Statistic | Baseline matches out of 24 | Interval matches out of 24 | Revised finite comparisons | Largest revised absolute difference |
|---|---:|---:|---:|---:|
| Weighted count | 12 | 24 | 24 | 0 |
| Mean | 12 | 24 | 16 | 8.89 × 10⁻¹⁶ or less |
| Independent uncertainty | 12 | 24 | 16 | 0 |

Eight bins correctly have missing means and uncertainties on both revisions. The baseline also lost twelve occupied bins. Six of those involved clipping and produced invalid division warnings in each of the three modes. No warning occurred in this revised demonstration. These checks exercise clipping only where the exact overlap is positive.

In the weighted case the two coefficients are 2⁻⁵⁴ and 2⁻⁶¹. Their ratio is 128 to 1. Before clipping, the reference mean is 907/129 and uncertainty is √65537/516. After clipping, the count is 4, mean is 10 and uncertainty is √13/16. The two directions and parameter variations are related tests. These results do not measure prevalence or the accuracy of observational data.

These measurements used local source checkouts on a Snapdragon Arm64 Windows host running x64 Python 3.12.16 under emulation, with NumPy 2.3.5 and Matplotlib 3.10.8. No new Linux or macOS run, hosted CI result or upstream release is claimed.
