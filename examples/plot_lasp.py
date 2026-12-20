"""Render the packet counts transcribed from public LASP PR #305."""
import csv
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

root = Path(__file__).resolve().parents[1]
with (root / "assets/lasp-packet-counts.csv").open(newline="", encoding="utf-8") as source:
    rows = list(csv.DictReader(source))
assert len(rows) == 3 and all(int(r["expected_records"]) == 130 for r in rows)
before = [int(r["baseline_records"]) for r in rows]
after = [int(r["revised_records"]) for r in rows]
assert before == [130, 0, 113] and after == [130, 130, 130]
labels = [r["source"] for r in rows]
fig, ax = plt.subplots(figsize=(8, 4.5))
x = list(range(len(rows)))
a = ax.bar([i - .19 for i in x], before, width=.36, label="Baseline", color="#64748b")
b = ax.bar([i + .19 for i in x], after, width=.36, label="Proposed revision", color="#087e8b")
ax.bar_label(a, padding=3)
ax.bar_label(b, padding=3)
ax.set_xticks(x, labels)
ax.set_ylim(0, 165)
ax.set_ylabel("Decoded records (out of 130)")
ax.set_title("Telemetry recovery across binary input types", loc="left", weight="bold")
ax.legend(loc="upper center", bbox_to_anchor=(.5, 1.005), ncol=2, frameon=False)
ax.spines[["top", "right"]].set_visible(False)
ax.set_axisbelow(True)
ax.grid(axis="y", alpha=.2)
fig.text(.12, .015, "Source: public LASP PR #305; reported synthetic data, not a new test run.", fontsize=9)
fig.tight_layout(rect=(0, .04, 1, 1))
fig.savefig(root / "assets/lasp-packet-counts.png", dpi=180)
