"""Reproduce the two conjunction defects in batman PR #90 via the public API.

Run separately with the baseline and revised package installed. No data downloads.
The central primary reference is 1-p**2 (uniform star, fully interior planet).
The central secondary reference for p=2, fp=0.1 is 1+fp*(1-1/p**2).
"""
import argparse
import csv
import math
from pathlib import Path

import batman
import numpy as np


def run():
    p = batman.TransitParams()
    p.t0, p.per, p.a = 0., 1., 15.
    p.inc, p.ecc, p.w = 90., 0., 90.
    p.limb_dark, p.u, p.rp = "uniform", [], 0.5
    m = batman.TransitModel(p, np.array([0.]))
    rows = []
    for ratio in np.linspace(0.4985, 0.5015, 601):
        p.rp = float(ratio)
        observed = float(m.light_curve(p)[0])
        expected = 1 - p.rp**2
        rows.append((p.rp, observed, expected))
    p.rp = 0.5009
    primary = float(m.light_curve(p)[0])
    p.rp, p.fp, p.t_secondary = 2., 0.1, 0.5
    m = batman.TransitModel(p, np.array([0.5]), transittype="secondary")
    secondary = float(m.light_curve(p)[0])
    return rows, primary, secondary


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--expect", choices=["baseline", "corrected"], required=True)
    parser.add_argument("--csv", type=Path, help="Optional sweep CSV output")
    args = parser.parse_args()
    rows, primary, secondary = run()
    affected = [row for row in rows if abs(row[0] - 0.5) < 0.001]
    unique = len({row[1] for row in affected})
    print("Imported:", batman.__file__)
    print(f"Primary: {primary:.8f}; reference: {1-0.5009**2:.8f}")
    print(f"Secondary: {secondary:.8f}; reference: {1+0.1*(1-1/4):.8f}")
    print(f"Affected sweep: {len(affected)} radii, {unique} distinct fluxes")
    if args.expect == "baseline":
        assert primary == 0.75 and math.isnan(secondary)
        assert len(affected) > 1 and unique == 1
    else:
        assert abs(primary - (1-0.5009**2)) < 1e-13
        assert abs(secondary - 1.075) < 1e-13
        assert unique == len(affected)
        assert max(abs(observed-expected) for _, observed, expected in rows) < 1e-13
    if args.csv:
        with args.csv.open("w", newline="") as f:
            writer = csv.writer(f)
            writer.writerow(["radius_ratio", "modeled_flux", "analytic_flux"])
            writer.writerows(rows)
    print("PASS")


if __name__ == "__main__":
    main()
