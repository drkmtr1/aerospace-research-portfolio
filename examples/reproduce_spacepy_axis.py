"""Check SpacePy issue 419 and measure counts, means and uncertainties."""
import argparse
import csv
from fractions import Fraction
from math import sqrt
from pathlib import Path
import subprocess
import sys

import numpy as np
import spacepy.datamanager as dm


def square(baseline):
    data = np.ones((10, 10))
    tags = np.array([0.05 + 0.1 * i for i in range(10)])
    edges = np.linspace(0, 1, 31)
    # Sample j falls at 1.5 + 3j bin widths in exact arithmetic.
    expected = np.zeros((10, 30))
    expected[:, 1::3] = 1
    for mode in ('count', 'mean'):
        if mode == 'mean':
            expected[expected == 0] = np.nan
        manual = dm.rebin(data, tags[None, :], edges, axis=1, bintype=mode)
        np.testing.assert_array_equal(manual, expected)
        print(mode, 'explicit shape matches all 300 cells')
        try:
            actual = dm.rebin(data, tags, edges, axis=1, bintype=mode)
        except ValueError as exc:
            if not baseline or not any(s in str(exc) for s in ('matmul', 'not aligned')):
                raise
            print(mode, 'expected dimension error', exc)
        else:
            if baseline:
                raise AssertionError('expected dimension error')
            np.testing.assert_array_equal(actual, expected)
            print(mode, 'direct call matches all 300 cells')


def measured_rows(sha, baseline):
    data = np.array([[1., 2.], [5., 10.]])
    for ratio in (0.25, 0.5, 0.75, 1., 1.5, 2., 2.5, 3., 3.5, 4.):
        results = {}
        for mode in ('count', 'mean', 'unc'):
            result = dm.rebin(data, [.25, .75], [0., 1.], axis=0,
                              weights=[1., ratio], bintype=mode)
            np.testing.assert_equal(result.shape, (1, 2))
            results[mode] = result[0]
        for k, (first, last) in enumerate(((1, 5), (2, 10))):
            # For unc, take the two inputs as independent standard deviations.
            r = Fraction(ratio)
            count = 1 + r
            mean = (first + r * last) / count
            var = (first**2 + (r * last)**2) / count**2
            reference = [float(count), float(mean), sqrt(var)]
            observed = [float(v[k]) for v in results.values()]
            old = [2 * (1., ratio)[k], (first + last) / 2,
                   sqrt(first**2 + last**2) / 2]
            np.testing.assert_allclose(observed, old if baseline else reference,
                                       atol=0., rtol=2e-15)
            if ratio == 3:
                print('channel', 'AB'[k], 'weight 3, observed', observed,
                      'reference', reference)
            yield [sha, ratio, 'AB'[k], *observed, *reference]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('commit', help='full expected Git commit ID')
    parser.add_argument('output', type=Path, help='new CSV path')
    args = parser.parse_args()
    source = Path(dm.__file__).resolve()
    git = ['git', '-C', str(source.parents[1])]
    sha = subprocess.check_output(git + ['rev-parse', 'HEAD'], text=True).strip()
    if sha != args.commit or source.read_bytes() != subprocess.check_output(
            git + ['show', 'HEAD:spacepy/datamanager.py']):
        raise ValueError('unexpected revision or changed datamanager.py')
    print(sha, 'Python', sys.version.split()[0], 'NumPy', np.__version__)
    baseline = sha == 'fe61c254b6329fcb8e84d83804c7d82bcc22820d'
    square(baseline)
    rows = list(measured_rows(sha, baseline))
    with args.output.open('x', newline='', encoding='utf-8') as stream:
        writer = csv.writer(stream, lineterminator='\n')
        writer.writerow(['commit', 'weight_ratio', 'channel', 'count', 'mean',
                         'unc', 'ref_count', 'ref_mean', 'ref_unc'])
        writer.writerows(rows)
    print(len(rows), 'channel results verified')


if __name__ == '__main__':
    main()
