"""Fair test of the skill weight: choose it on 4 job descriptions, test it on the 5th.

Run from the backend folder after evaluate.py:   python weight_test.py
It only reads ../data/eval/results.csv (no AI model needed, takes a second).
"""
import csv
from pathlib import Path

from scipy.stats import spearmanr

RESULTS = Path(__file__).parent.parent / "data" / "eval" / "results.csv"
WEIGHTS = [i / 10 for i in range(11)]  # weight on the keyword (skill) score


def load():
    by_jd = {}
    with open(RESULTS, newline="", encoding="utf-8") as f:
        for row in csv.DictReader(f):
            r = {"resume": row["resume"], "label": int(row["label"]),
                 "keyword": float(row["keyword"]), "semantic": float(row["semantic"])}
            by_jd.setdefault(row["jd"], []).append(r)
    return by_jd


def blend(w):
    return lambda r: w * r["keyword"] + (1 - w) * r["semantic"]


def p_at_k(pairs, score):
    k = sum(1 for r in pairs if r["label"] == 2)
    if k == 0:
        return None
    top = sorted(pairs, key=lambda r: (-score(r), r["resume"]))[:k]
    return sum(1 for r in top if r["label"] == 2) / k


def rho(pairs, score):
    v = spearmanr([score(r) for r in pairs], [r["label"] for r in pairs])[0]
    return 0.0 if v != v else float(v)


def quality(by_jd, jds, score):
    """Average of precision@k and Spearman over the given job descriptions."""
    ps = [p_at_k(by_jd[j], score) for j in jds]
    ps = [p for p in ps if p is not None]
    rs = [rho(by_jd[j], score) for j in jds]
    return sum(ps) / len(ps), sum(rs) / len(rs)


def main():
    by_jd = load()
    jds = sorted(by_jd)
    methods = {"semantic only (w=0.0)": lambda w: blend(0.0),
               "keyword only (w=1.0)": lambda w: blend(1.0),
               "fixed hybrid (w=0.7)": lambda w: blend(0.7),
               "tuned hybrid (w chosen)": lambda w: blend(w)}
    totals = {name: [0.0, 0.0] for name in methods}

    print("Leave-one-job-out test: the weight is chosen on 4 jobs and tested on the 5th\n")
    print(f"{'Held-out job':<18} {'Chosen w':>8}")
    for held in jds:
        train = [j for j in jds if j != held]

        def train_score(w):
            p, s = quality(by_jd, train, blend(w))
            return (p + s) / 2

        w_best = max(WEIGHTS, key=lambda w: (train_score(w), -abs(w - 0.5)))
        print(f"{held:<18} {w_best:>8.1f}")
        for name, make in methods.items():
            p, s = quality(by_jd, [held], make(w_best))
            totals[name][0] += p
            totals[name][1] += s

    n = len(jds)
    print(f"\n{'Method':<26} {'P@k':>6} {'Spearman':>9}   (average over the {n} held-out jobs)")
    for name, (p, s) in totals.items():
        print(f"{name:<26} {p / n:>6.2f} {s / n:>9.2f}")
    print("\nThe chosen weight never saw the job it was tested on, so this is a fairer test")
    print("than picking the best row of the weight table. The data is still small and synthetic.")


if __name__ == "__main__":
    main()
