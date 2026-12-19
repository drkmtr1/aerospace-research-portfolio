"""Reproduce synthetic TRIAD and public chiaverini checks on a single AHRS installation."""
import argparse
import csv
import itertools
import math
from pathlib import Path
import warnings

import numpy as np
import ahrs
from ahrs.filters import TRIAD
from ahrs.common.orientation import chiaverini, shepperd


def measure(out, ref, tol):
    norm = np.linalg.norm(out, axis=1)
    ok = np.isfinite(out).all(axis=1) & (norm > 0)
    unit = out[ok] / norm[ok, None]
    expected = ref[ok] / np.linalg.norm(ref[ok], axis=1)[:, None]
    chord = np.minimum(np.linalg.norm(unit - expected, axis=1),
                       np.linalg.norm(unit + expected, axis=1))
    angle = np.full(len(ref), np.inf)
    angle[ok] = 4 * np.arcsin(chord / 2)
    good = ok & (angle <= tol) & (np.abs(norm - 1) <= 1e-12) & (out[:, 0] >= 0)
    return angle, good


def main():
    p = argparse.ArgumentParser()
    p.add_argument('--expect', choices=['baseline', 'revised'], required=True)
    p.add_argument('--csv', type=Path)
    args = p.parse_args()
    old = args.expect == 'baseline'
    print('AHRS', ahrs.__version__, ahrs.__file__, 'NumPy', np.__version__)
    x, _, z = np.eye(3)
    yaw = TRIAD(v1=z, v2=x).estimate(z, -x, representation='quaternion')
    print('180 degree yaw', yaw)
    np.testing.assert_allclose(abs(yaw), [1, 0, 0, 0] if old else [0, 0, 0, 1], atol=1e-14)

    axes = np.array([v for v in itertools.product(range(-4, 5), repeat=3)
                     if math.gcd(*v) == 1 and next(i for i in v if i) > 0])
    n2 = (axes * axes).sum(axis=1)[:, None, None]
    rotations = (2 * axes[:, :, None] * axes[:, None, :] - n2 * np.eye(3, dtype=int)) / n2
    ref = np.c_[np.zeros(len(axes)), axes / np.linalg.norm(axes, axis=1)[:, None]]
    with warnings.catch_warnings(record=True) as caught:
        warnings.simplefilter('always', RuntimeWarning)
        batch = chiaverini(rotations)
    single = np.array([chiaverini(r) for r in rotations])
    alternative = np.array([shepperd(r) for r in rotations])
    for name, values in [('scalar', single), ('batch', batch), ('Shepperd', alternative)]:
        _, passed = measure(values, ref, 1.e-12)
        print(name, int(passed.sum()), '/', len(axes), 'nonfinite', int((~np.isfinite(values).all(axis=1)).sum()))
        assert len(axes) == 289 and passed.sum() == (0 if old and name != 'Shepperd' else 289)
    print('Batch warnings', [str(w.message) for w in caught])
    if not old:
        assert not caught

    # Vector observations are the first two columns of the ideal attitude, rounded to binary32.
    u = np.random.default_rng(783016).normal(size=(1024, 3))
    u /= np.linalg.norm(u, axis=1)[:, None]
    matrices = (2 * u[:, :, None] * u[:, None, :] - np.eye(3)).astype(np.float32)
    triad = TRIAD(v1=np.eye(3)[0], v2=np.eye(3)[1])
    out = np.array([triad.estimate(r[:, 0], r[:, 1], representation='quaternion') for r in matrices])
    angles, passed = measure(out, np.c_[np.zeros(len(u)), u], 1e-6)
    print('TRIAD mixed precision', int(passed.sum()), '/', len(u), 'max rad', angles.max())
    assert passed.sum() == (16 if old else 1024)
    if args.csv:
        with args.csv.open('w', newline='') as f:
            w = csv.writer(f)
            w.writerow(['index', 'axis_x', 'axis_y', 'axis_z', 'error_rad', 'pass'])
            for i, axis in enumerate(u):
                w.writerow([i, *axis, angles[i], int(passed[i])])
    print('Expected', args.expect, 'behavior confirmed')


if __name__ == '__main__':
    main()
