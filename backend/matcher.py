from skills import load_skills, find_skills
from extractor import extract_text
from semantic import semantic_score

NICE_WORDS = ("preferred", "nice to have", "good to have", "bonus", "optional", "is a plus")
REQ_WORDS = ("required", "requirements", "must", "mandatory", "qualifications")


def parse_jd(text, skills):
    """Split JD skills into required and nice-to-have."""
    required, nice = set(), set()
    mode = "required"
    for line in text.splitlines():
        low = line.lower().strip()
        if not low:
            continue
        if any(w in low for w in NICE_WORDS):
            mode = "nice"
        elif any(w in low for w in REQ_WORDS):
            mode = "required"
        for skill in find_skills(line, skills):
            (required if mode == "required" else nice).add(skill)
    nice -= required  # required wins if a skill appears in both
    return required, nice


def match(resume_text, jd_text):
    skills = load_skills()
    resume_skills = find_skills(resume_text, skills)   # {skill: evidence line}
    required, nice = parse_jd(jd_text, skills)

    matched_req = sorted(s for s in required if s in resume_skills)
    matched_nice = sorted(s for s in nice if s in resume_skills)
    missing_req = sorted(required - set(resume_skills))
    missing_nice = sorted(nice - set(resume_skills))

    # required skills count double
    total = 2 * len(required) + len(nice)
    got = 2 * len(matched_req) + len(matched_nice)
    score = round(100 * got / total, 1) if total else 0.0

    sem, pairs = semantic_score(resume_text, jd_text)

    if total:
        final = round(0.7 * score + 0.3 * sem, 1)
        warning = ""
    else:
        final = sem
        warning = ("No known skills were found in this job description, so the score "
                   "uses semantic similarity only. Add specific skills "
                   "(for example Python, React, SQL) for a reliable result.")

    return {
        "score": final,
        "skill_score": score,
        "semantic_score": sem,
        "warning": warning,
        "matched_required": matched_req,
        "matched_nice": matched_nice,
        "missing_required": missing_req,
        "missing_nice": missing_nice,
        "evidence": {s: resume_skills[s] for s in matched_req + matched_nice},
        "semantic_pairs": pairs,
    }


if __name__ == "__main__":
    import sys

    resume = extract_text(sys.argv[1])
    with open(sys.argv[2], encoding="utf-8") as f:
        jd = f.read()

    r = match(resume, jd)
    print(f"\nFINAL SCORE: {r['score']}%  (skills {r['skill_score']}% | semantic {r['semantic_score']}%)\n")
    print("Matched required:", ", ".join(r["matched_required"]) or "-")
    print("Matched nice-to-have:", ", ".join(r["matched_nice"]) or "-")
    print("MISSING required:", ", ".join(r["missing_required"]) or "-")
    print("Missing nice-to-have:", ", ".join(r["missing_nice"]) or "-")