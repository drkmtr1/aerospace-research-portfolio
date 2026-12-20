"""Regenerate one SpacePy figure from paired CSVs without importing SpacePy."""
import argparse
import csv
from pathlib import Path

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np


INK, MUTED, OLD, NEW, GRID = '#112c49', '#415e77', '#aa4016', '#00766a', '#dbe4ea'
BASE = 'fe61c254b6329fcb8e84d83804c7d82bcc22820d'


def read(path, keys):
    with path.open(encoding='utf-8') as stream:
        records = list(csv.DictReader(stream))
    heads = {row['commit'] for row in records}
    if len(heads) != 1:
        raise ValueError('expected one commit in each file')
    rows = {tuple(row[k] for k in keys): row for row in records}
    if len(rows) != len(records):
        raise ValueError('duplicate measurement')
    return heads.pop(), rows


def compare(kind, assets):
    keys = ('weight_ratio', 'channel') if kind == 'axis' else ('case', 'clip', 'left', 'right')
    base, before = read(assets / f'spacepy-{kind}-base.csv', keys)
    head, after = read(assets / f'spacepy-{kind}-revised.csv', keys)
    if (base != BASE or head == base or before.keys() != after.keys()
            or len(after) != (20 if kind == 'axis' else 24)):
        raise ValueError('unexpected revisions or inconsistent measurements')
    good = 0
    for key, current in after.items():
        for stat in ('count', 'mean', 'unc'):
            ref = float(current['ref_' + stat])
            np.testing.assert_equal(ref, float(before[key]['ref_' + stat]))
            np.testing.assert_allclose(float(current[stat]), ref, equal_nan=True,
                                       rtol=2e-15, atol=0.)
            good += int(np.isclose(float(before[key][stat]), ref, equal_nan=True,
                                   rtol=2e-15, atol=0.))
    print('Matplotlib', matplotlib.__version__)
    print(base, good, 'of', 3 * len(after), 'scalar outputs match')
    print(head, 3 * len(after), 'of', 3 * len(after), 'scalar outputs match')
    return before, after


def setup(title, subhead, note):
    plt.rcParams.update({'font.family': 'DejaVu Sans', 'font.size': 11,
                         'text.color': INK, 'axes.labelcolor': INK,
                         'xtick.color': MUTED, 'ytick.color': MUTED})
    fig = plt.figure(figsize=(9.6, 5.3), facecolor='white')
    fig.text(.056, .90, title, size=18, weight='bold')
    fig.text(.057, .836, subhead, color=MUTED)
    fig.text(.057, .046, note, color=MUTED, size=10)
    ax = fig.add_axes([.114, .235, .83, .46])
    ax.set_axisbelow(True)
    ax.spines[:].set_visible(False)
    ax.grid(axis='y', color=GRID)
    ax.tick_params(length=0, pad=7)
    return fig, ax


def axis_figure(before, after):
    fig, ax = setup('How much influence does the second reading have?',
                    'SpacePy rebin   /   Channel A   /   Readings 1 and 5   /   First weight fixed at 1',
                    'Ten synthetic weight settings per revision. The curve shows the formula (1 + 5r) / (1 + r).')
    keys = sorted((k for k in before if k[1] == 'A'), key=lambda k: float(k[0]))
    r = [float(k[0]) for k in keys]
    x = np.linspace(min(r), max(r), 301)
    ax.plot(x, (1 + 5*x)/(1 + x), color=INK, lw=2, label='Weighted formula')
    ax.plot(r, [float(before[k]['mean']) for k in keys], 's--', color=OLD,
            lw=1.8, markersize=5, label='Upstream')
    ax.scatter(r, [float(after[k]['mean']) for k in keys], s=64, edgecolor=NEW,
               lw=2.2, facecolor='white', zorder=5, label='Axis correction')
    ax.set(xlim=(.14, 4.13), ylim=(1.47, 4.55), xticks=[.25, 1., 2., 3., 4.],
           yticks=[1.5, 2., 2.5, 3., 3.5, 4., 4.5])
    ax.set_ylabel('Mean of channel A', labelpad=9)
    ax.set_xlabel('Second weight r', labelpad=8)
    ax.annotate('', (3., 3.91), (3., 3.10),
                arrowprops=dict(arrowstyle='<->', lw=1.4, color=MUTED))
    ax.text(3.11, 3.5, '4 vs. 3', va='center', weight='bold')
    return fig, ax


def interval_figure(before, after):
    fig, ax = setup('A small overlap can decide whether a bin has data',
                    'SpacePy rebin   /   Half-width 2   /   Bin [3, 4)   /   Unit weight   /   No clipping',
                    'The five offsets are separate tests. At +1 the exact fraction is 2⁻⁵⁴, about 5.55 × 10⁻¹⁷.')
    x = [-2, -1, 0, 1, 2]
    keys = [(f'step{i:+}', '0', '3.0', '4.0') for i in x]

    def scaled(rows, field):
        return [2**54 * float(rows[k][field]) for k in keys]

    ax.scatter(x, scaled(before, 'ref_count'), s=162, facecolor='none',
               edgecolor=INK, lw=1.5, label='Exact fraction', zorder=3)
    ax.scatter(x, scaled(before, 'count'), s=48, marker='s', facecolor='none',
               edgecolor=OLD, lw=1.8, label='Upstream', zorder=4)
    ax.scatter(x, scaled(after, 'count'), s=24, color=NEW,
               label='Interval correction', zorder=5)
    ax.set(xlim=(-2.32, 2.32), ylim=(-.18, 2.22), xticks=x,
           xticklabels=['−2', '−1', '0', '+1', '+2'], yticks=[0, .5, 1, 1.5, 2])
    ax.set_xlabel('Center offset from 1, in units of 2⁻⁵²', labelpad=8)
    ax.set_ylabel('Fraction in units of 2⁻⁵⁴', labelpad=9)
    ax.annotate('', (1., .86), (1., .10),
                arrowprops=dict(arrowstyle='->', color=MUTED, lw=1.5))
    ax.text(.88, 1.1, 'Mean 7', color=NEW, ha='right', weight='bold')
    ax.text(.88, .1, 'Missing mean', color=OLD, ha='right', weight='bold')
    return fig, ax


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('study', choices=('axis', 'interval'))
    parser.add_argument('assets', type=Path, help='directory of paired CSVs')
    parser.add_argument('output', type=Path, help='new PNG path')
    args = parser.parse_args()
    before, after = compare(args.study, args.assets)
    build = axis_figure if args.study == 'axis' else interval_figure
    fig, ax = build(before, after)
    ax.legend(loc='lower left', bbox_to_anchor=(-.02, 1.01), ncol=3,
              frameon=False, borderaxespad=0., columnspacing=1.8)
    with args.output.open('xb') as out:
        fig.savefig(out, format='png', dpi=150)


if __name__ == '__main__':
    main()
