"""Measure what survives rounding beside an output bin in SpacePy rebin."""
import argparse
import csv
from fractions import Fraction
from math import nan, sqrt
from pathlib import Path
import subprocess
import sys
import warnings

import numpy as np
import spacepy.datamanager as dm


def experiments():
    # (center, half-width, measurement, standard deviation, sample weight)
    eps = 2.**-52
    for offset in (-2, -1, 0, 1, 2):
        yield f'step{offset:+}', [(1. + offset * eps, 2., 7., .5, 1.)]
    yield 'near_miss', [(float(np.nextafter(1., 0.)), 2., 7., .5, 1.)]
    yield 'tiny', [(2.**-60, 3., 7., .5, 1.)]
    yield 'weighted', [(1. + eps, 2., 7., .5, 1.), (2.**-60, 3., 11., .25, 3.)]


def reference(samples, edges, clip):
    left, right = map(Fraction, edges)
    count = total = variance = Fraction(0)
    for row in samples:
        center, radius, value, sigma, weight = map(Fraction, row)
        overlap = max(Fraction(0), min(center + radius, right)
                      - max(center - radius, left))
        if clip and not overlap:
            raise ValueError('clipping requires positive overlap in this example')
        coefficient = weight * overlap / (overlap if clip else 2 * radius)
        count += coefficient
        total += coefficient * value
        variance += (coefficient * sigma)**2
    if not count:
        return [0., nan, nan]
    return [float(count), float(total / count), sqrt(variance / count**2)]


def measure(samples, edges, clip):
    x, d, y, sigma, w = np.array(samples).T
    results = []
    with warnings.catch_warnings(record=True) as events:
        warnings.simplefilter('always')
        for mode in ('count', 'mean', 'unc'):
            result = dm.rebin(sigma if mode == 'unc' else y, x, edges,
                              bindatadelta=d, bintype=mode, weights=w, clip=clip)
            np.testing.assert_equal(result.shape, (1,))
            results.append(float(result[0]))
    return results, events


def measured_rows(sha, baseline):
    for name, original in experiments():
        for sign, edges in ((1, [3., 4.]), (-1, [-4., -3.])):
            samples = [(sign * x, *rest) for x, *rest in original]
            unclipped = reference(samples, edges, False)
            for clip in ((False, True) if unclipped[0] else (False,)):
                expected = reference(samples, edges, clip)
                actual, events = measure(samples, edges, clip)
                dropped = baseline and name in ('step+1', 'tiny', 'weighted')
                observed_pattern = [nan if clip else 0., nan, nan] if dropped else expected
                np.testing.assert_allclose(actual, observed_pattern, atol=0.,
                                           rtol=2e-15, equal_nan=True)
                if len(events) != (3 if dropped and clip else 0) or any(
                        e.category is not RuntimeWarning
                        or 'invalid value encountered in divide' not in str(e.message)
                        for e in events):
                    raise AssertionError([str(e.message) for e in events])
                print(name, edges, 'clip', clip, 'observed', actual,
                      'reference', expected, 'divide warnings', len(events))
                yield [sha, name, int(clip), *edges, *actual, *expected, len(events)]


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
    rows = list(measured_rows(sha, baseline))
    with args.output.open('x', newline='', encoding='utf-8') as stream:
        writer = csv.writer(stream, lineterminator='\n')
        writer.writerow(['commit', 'case', 'clip', 'left', 'right', 'count', 'mean',
                         'unc', 'ref_count', 'ref_mean', 'ref_unc', 'divide_warnings'])
        writer.writerows(rows)
    print(len(rows), 'cases verified')


if __name__ == '__main__':
    main()
