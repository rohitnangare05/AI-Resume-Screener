import sys

from extractor import extract_text
from matcher import match
from gaps import roadmap


def build_report(resume_path, jd_path):
    resume = extract_text(resume_path)
    with open(jd_path, encoding="utf-8") as f:
        jd = f.read()

    r = match(resume, jd)
    r["roadmap"] = roadmap(r["missing_required"], r["missing_nice"])
    return r


if __name__ == "__main__":
    r = build_report(sys.argv[1], sys.argv[2])

    print(f"\nFINAL SCORE: {r['score']}%  (skills {r['skill_score']}% | semantic {r['semantic_score']}%)")
    print("\nStrengths:", ", ".join(r["matched_required"] + r["matched_nice"]) or "-")

    print("\nSKILL GAP ROADMAP")
    total_days = 0
    for item in r["roadmap"]:
        total_days += item["days"]
        print(f"\n- {item['skill'].upper()}  [{item['priority']}]  ~{item['days']} days")
        print(f"  {item['plan']}")
    print(f"\nEstimated time to close all gaps: ~{total_days} days")