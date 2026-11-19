"""Compare keyword-only, semantic-only and hybrid scoring on the labelled pairs.

Run from the backend folder:   python evaluate.py
Reads  ../data/eval/jds/*.txt, ../data/eval/resumes/*.txt, ../data/eval/labels.csv
Writes ../data/eval/results.csv
Labels: 2 = good match, 1 = partial match, 0 = poor match
"""
import csv
from pathlib import Path

from scipy.stats import spearmanr

from matcher import match

EVAL = Path(__file__).parent.parent / "data" / "eval"
METHODS = ["keyword", "semantic", "hybrid"]


def read(path):
    return Path(path).read_text(encoding="utf-8")


def best_f1(scores, good):
    """Sweep thresholds 0..100 and return (f1, precision, recall, threshold)."""
    best = (0.0, 0.0, 0.0, 0)
    for t in range(0, 101):
        tp = sum(1 for s, g in zip(scores, good) if s >= t and g)
        fp = sum(1 for s, g in zip(scores, good) if s >= t and not g)
        fn = sum(1 for s, g in zip(scores, good) if s < t and g)
        p = tp / (tp + fp) if tp + fp else 0.0
        r = tp / (tp + fn) if tp + fn else 0.0
        f = 2 * p * r / (p + r) if p + r else 0.0
        if f > best[0]:
            best = (f, p, r, t)
    return best


def spearman(scores, labels):
    rho = spearmanr(scores, labels)[0]
    return 0.0 if rho != rho else float(rho)  # NaN (constant input) -> 0


def precision_at_k(rows, jds, method):
    """Per job: take the top k resumes (k = number of good ones) and count the good."""
    vals = []
    for jd in jds:
        pairs = [r for r in rows if r["jd"] == jd]
        k = sum(1 for r in pairs if r["label"] == 2)
        if k == 0:
            continue
        top = sorted(pairs, key=lambda r: (-r[method], r["resume"]))[:k]
        vals.append(sum(1 for r in top if r["label"] == 2) / k)
    return sum(vals) / len(vals) if vals else 0.0


def mean_spearman(rows, jds, method):
    vals = []
    for jd in jds:
        pairs = [r for r in rows if r["jd"] == jd]
        vals.append(spearman([r[method] for r in pairs], [r["label"] for r in pairs]))
    return sum(vals) / len(vals)


def main():
    jd_text = {p.stem: read(p) for p in sorted((EVAL / "jds").glob("*.txt"))}
    cv_text = {p.stem: read(p) for p in sorted((EVAL / "resumes").glob("*.txt"))}
    with open(EVAL / "labels.csv", newline="", encoding="utf-8") as f:
        labels = list(csv.DictReader(f))

    print(f"{len(jd_text)} job descriptions, {len(cv_text)} resumes, {len(labels)} labelled pairs")
    print("Scoring every pair (the first run loads the AI model, please wait)...\n")

    rows = []
    for i, item in enumerate(labels, 1):
        r = match(cv_text[item["resume"]], jd_text[item["jd"]])
        rows.append({
            "resume": item["resume"],
            "jd": item["jd"],
            "label": int(item["label"]),
            "keyword": r["skill_score"],
            "semantic": r["semantic_score"],
            "hybrid": r["score"],
        })
        if i % 25 == 0:
            print(f"  scored {i}/{len(labels)}")

    with open(EVAL / "results.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=["resume", "jd", "label"] + METHODS)
        w.writeheader()
        w.writerows(rows)

    jds = sorted(jd_text)
    good = [r["label"] == 2 for r in rows]
    labs = [r["label"] for r in rows]

    print("\n=== RESULTS: main comparison (good match = label 2) ===")
    print(f"{'Method':<10} {'Precision':>9} {'Recall':>7} {'F1':>6} {'Thresh':>7} {'P@k':>6} {'Spearman':>9}")
    for m in METHODS:
        scores = [r[m] for r in rows]
        f1, p, rec, t = best_f1(scores, good)
        print(f"{m:<10} {p:>9.2f} {rec:>7.2f} {f1:>6.2f} {t:>7d} "
              f"{precision_at_k(rows, jds, m):>6.2f} {mean_spearman(rows, jds, m):>9.2f}")
    print("Precision/Recall/F1 use the best threshold for each method (tuned on this same data,")
    print("so they are slightly optimistic). P@k and Spearman are averaged over the job descriptions.")

    print("\n=== Effect of the skill weight in the hybrid score ===")
    print(f"{'Skill weight':<13} {'F1':>6} {'P@k':>6} {'Spearman':>9}")
    for w in (0.0, 0.3, 0.5, 0.7, 0.85, 1.0):
        blended = [dict(r, blend=w * r["keyword"] + (1 - w) * r["semantic"]) for r in rows]
        f1 = best_f1([r["blend"] for r in blended], good)[0]
        tag = "  <- used in the app" if w == 0.7 else ""
        print(f"{w:<13} {f1:>6.2f} {precision_at_k(blended, jds, 'blend'):>6.2f} "
              f"{mean_spearman(blended, jds, 'blend'):>9.2f}{tag}")

    print("\n=== Pairs worth discussing in the report ===")
    print("Good matches that the hybrid score ranks low (score below 40):")
    misses = [r for r in rows if r["label"] == 2 and r["hybrid"] < 40]
    for r in sorted(misses, key=lambda r: r["hybrid"])[:8]:
        print(f"  {r['resume']:<30} vs {r['jd']:<16} hybrid {r['hybrid']:>5}  (keyword {r['keyword']}, semantic {r['semantic']})")
    if not misses:
        print("  none")
    print("Weak or partial matches that the hybrid score ranks high (score 50 or more):")
    alarms = [r for r in rows if r["label"] < 2 and r["hybrid"] >= 50]
    for r in sorted(alarms, key=lambda r: -r["hybrid"])[:8]:
        print(f"  {r['resume']:<30} vs {r['jd']:<16} hybrid {r['hybrid']:>5}  (label {r['label']})")
    if not alarms:
        print("  none")
    print("\nAll scores were saved to data/eval/results.csv")


if __name__ == "__main__":
    main()
