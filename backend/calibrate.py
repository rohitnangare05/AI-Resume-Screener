"""Show how the final score (20% skills + 80% semantic) is spread for good, partial and poor matches.
Run from the backend folder after evaluate.py:   python calibrate.py
"""
import csv
from pathlib import Path

RESULTS = Path(__file__).parent.parent / "data" / "eval" / "results.csv"
W = 0.2  # weight on the skill score

groups = {0: [], 1: [], 2: []}
with open(RESULTS, newline="", encoding="utf-8") as f:
    for row in csv.DictReader(f):
        score = W * float(row["keyword"]) + (1 - W) * float(row["semantic"])
        groups[int(row["label"])].append(score)

names = {0: "poor match", 1: "partial match", 2: "good match"}
means = {}
print(f"{'Label':<15} {'Pairs':>5} {'Min':>6} {'Average':>8} {'Max':>6}")
for lab in (2, 1, 0):
    vals = groups[lab]
    means[lab] = sum(vals) / len(vals)
    print(f"{names[lab]:<15} {len(vals):>5} {min(vals):>6.1f} {means[lab]:>8.1f} {max(vals):>6.1f}")

strong = round((means[2] + means[1]) / 2)
partial = round((means[1] + means[0]) / 2)
print(f"\nSuggested labels for the website: Strong match at {strong}% or more,")
print(f"Partial match at {partial}% or more, otherwise Weak match.")