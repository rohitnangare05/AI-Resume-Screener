import csv
import re
from pathlib import Path

SKILLS_FILE = Path(__file__).parent.parent / "data" / "skills.csv"


def load_skills(path=SKILLS_FILE):
    """Return {canonical_skill: [all names it can appear as]}."""
    skills = {}
    with open(path, newline="", encoding="utf-8") as f:
        for row in csv.DictReader(f):
            names = [row["skill"]] + [a for a in row["aliases"].split("|") if a]
            skills[row["skill"]] = [n.lower().strip() for n in names]
    return skills


def _pattern(name):
    # whole-word match; the lookarounds keep "c" from matching inside "c++"
    return re.compile(r"(?<![a-z0-9+#])" + re.escape(name) + r"(?![a-z0-9+#])")


def find_skills(text, skills=None):
    """Return {canonical_skill: evidence_line} for skills found in text."""
    skills = skills or load_skills()
    found = {}
    lines = [l.strip() for l in text.splitlines() if l.strip()]
    for skill, names in skills.items():
        patterns = [_pattern(n) for n in names]
        for line in lines:
            low = line.lower()
            if any(p.search(low) for p in patterns):
                found[skill] = line
                break
    return found


if __name__ == "__main__":
    import sys
    from extractor import extract_text

    text = extract_text(sys.argv[1])
    for skill, evidence in find_skills(text).items():
        print(f"{skill:20} <- {evidence}")