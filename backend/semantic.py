from sentence_transformers import SentenceTransformer, util

_model = None


def _get_model():
    global _model
    if _model is None:
        _model = SentenceTransformer("all-MiniLM-L6-v2")
    return _model


def _lines(text, min_len=15):
    return [l.strip(" -•\t") for l in text.splitlines() if len(l.strip()) >= min_len]


def semantic_score(resume_text, jd_text):
    """For each JD line, find the most similar resume line.
    Returns (score 0-100, list of (jd_line, resume_line, similarity))."""
    model = _get_model()
    jd_lines = _lines(jd_text)
    resume_lines = _lines(resume_text)
    if not jd_lines or not resume_lines:
        return 0.0, []

    jd_emb = model.encode(jd_lines, convert_to_tensor=True)
    res_emb = model.encode(resume_lines, convert_to_tensor=True)
    sims = util.cos_sim(jd_emb, res_emb)       # JD lines x resume lines
    best_vals, best_idx = sims.max(dim=1)

    pairs = [
        (jd_lines[i], resume_lines[int(best_idx[i])], round(float(best_vals[i]), 2))
        for i in range(len(jd_lines))
    ]
    avg = float(best_vals.mean())
    return round(max(0.0, min(1.0, avg)) * 100, 1), pairs