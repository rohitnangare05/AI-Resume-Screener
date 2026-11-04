import re

import spacy

_nlp = None

EMAIL = re.compile(r"[\w.+-]+@[\w-]+\.[\w.-]+")
PHONE = re.compile(r"(?<!\w)\+?\d[\d\s().-]{8,}\d(?!\w)")
URL = re.compile(r"(https?://\S+|www\.\S+|linkedin\.com/\S+|github\.com/\S+)", re.I)
SOCIAL_LINE = re.compile(r"^.*\b(linkedin|github)\s*:.*$", re.I | re.M)
PERSONAL_LINE = re.compile(
    r"^\s*(date of birth|dob|gender|sex|marital status|nationality|religion|"
    r"father'?s name|mother'?s name|address)\b.*$",
    re.I | re.M,
)


def _get_nlp():
    global _nlp
    if _nlp is None:
        _nlp = spacy.load("en_core_web_sm")
    return _nlp


def _find_names(text):
    """Find the candidate's name. Only the first 3 lines are checked,
    so skills mentioned later (Java, Algorithms...) are never mistaken for names."""
    names = set()
    lines = [l.strip() for l in text.splitlines() if l.strip()]
    if not lines:
        return names

    # heuristic: the first line is usually the name (2 to 4 words, letters only)
    first = lines[0]
    words = first.split()
    if 2 <= len(words) <= 4 and all(w.replace(".", "").replace("-", "").isalpha() for w in words):
        names.add(first)

    # spaCy on the top 3 lines only, and only multi-word names
    header = "\n".join(lines[:3])
    for ent in _get_nlp()(header).ents:
        if ent.label_ == "PERSON" and len(ent.text.split()) >= 2:
            names.add(ent.text.strip())
    return names


def anonymize(text):
    """Remove information that should not influence the score."""
    names = _find_names(text)

    text = SOCIAL_LINE.sub("[LINK]", text)
    text = EMAIL.sub("[EMAIL]", text)
    text = URL.sub("[LINK]", text)
    text = PHONE.sub("[PHONE]", text)
    text = PERSONAL_LINE.sub("[REMOVED]", text)
    for name in sorted(names, key=len, reverse=True):
        text = re.sub(r"\b" + re.escape(name) + r"\b", "[NAME]", text, flags=re.I)
    return text


if __name__ == "__main__":
    import sys
    from extractor import extract_text

    print(anonymize(extract_text(sys.argv[1])))