import { useState } from "react";
import "./App.css";

const API = "http://127.0.0.1:8000";

const SAMPLE_JD = `Full Stack Developer (Fresher)

Requirements
- Strong knowledge of JavaScript, React.js and Node.js with Express
- Experience with MongoDB and building REST APIs
- Version control using Git
- Basic Docker knowledge

Nice to have
- TypeScript
- AWS
- Agile methodology`;

function Chips({ items, kind }) {
  if (!items.length) return <span className="muted">None</span>;
  return (
    <div className="chips">
      {items.map((s) => (
        <span key={s} className={`chip ${kind}`}>{s}</span>
      ))}
    </div>
  );
}

export default function App() {
  const [file, setFile] = useState(null);
  const [jd, setJd] = useState("");
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState("");
  const [result, setResult] = useState(null);

  async function analyze() {
    setError("");
    setResult(null);
    if (!file) return setError("Please choose a resume (PDF or DOCX).");
    if (!jd.trim()) return setError("Please paste a job description.");

    const form = new FormData();
    form.append("resume", file);
    form.append("jd_text", jd);

    setLoading(true);
    try {
      const res = await fetch(`${API}/analyze`, { method: "POST", body: form });
      const data = await res.json();
      if (!res.ok) throw new Error(data.detail || "Something went wrong.");
      setResult(data);
    } catch (e) {
      setError(e.message || "Could not reach the server. Is uvicorn running?");
    } finally {
      setLoading(false);
    }
  }

  const totalDays = result ? result.roadmap.reduce((n, r) => n + r.days, 0) : 0;
  const verdict =
       result && (result.skill_score < 20 ? "Weak match" : result.score >= 44 ? "Strong match" : result.score >= 30 ? "Partial match" : "Weak match");

  return (
    <div className="page">
      <header className="hero">
        <h1>AI Resume Screener</h1>
        <p>Match a resume to a job description, see why, and find the skill gaps.</p>
      </header>

      <section className="card">
        <div className="grid">
          <div>
            <label className="label">1. Resume (PDF or DOCX)</label>
            <input
              type="file"
              accept=".pdf,.docx"
              onChange={(e) => setFile(e.target.files[0] || null)}
            />
            {file && <p className="muted">Selected: {file.name}</p>}
          </div>
          <div>
            <div className="row">
              <label className="label">2. Job description</label>
              <button className="link" onClick={() => setJd(SAMPLE_JD)}>Use sample</button>
            </div>
            <textarea
              rows={9}
              value={jd}
              onChange={(e) => setJd(e.target.value)}
              placeholder="Paste the job description here..."
            />
          </div>
        </div>
        <button className="primary" onClick={analyze} disabled={loading}>
          {loading ? "Analyzing... (first run can take a few seconds)" : "Analyze match"}
        </button>
        {error && <div className="error">{error}</div>}
      </section>

      {result && (
        <>
          <section className="card result-top">
            <div className="ring" style={{ "--pct": result.score }}>
              <div className="ring-inner">
                <strong>{result.score}%</strong>
                <span>{verdict}</span>
              </div>
            </div>
            <div className="scores">
              <div><span>Skill match</span><strong>{result.skill_score}%</strong></div>
              <div><span>Semantic match</span><strong>{result.semantic_score}%</strong></div>
              <p className="muted">
               Final score = 20% skill match + 80% semantic similarity. Use it to compare candidates, not as an exam mark.
              </p>
            </div>
          </section>

          <section className="card">
            <h2>Skills breakdown</h2>
            <h3>Matched (required)</h3>
            <Chips items={result.matched_required} kind="good" />
            <h3>Matched (nice to have)</h3>
            <Chips items={result.matched_nice} kind="good" />
            <h3>Missing (required)</h3>
            <Chips items={result.missing_required} kind="bad" />
            <h3>Missing (nice to have)</h3>
            <Chips items={result.missing_nice} kind="warn" />
          </section>

          <section className="card">
            <h2>Why it matched (evidence)</h2>
            {Object.keys(result.evidence).length === 0 && <p className="muted">No matched skills.</p>}
            <ul className="evidence">
              {Object.entries(result.evidence).map(([skill, line]) => (
                <li key={skill}>
                  <span className="chip good">{skill}</span>
                  <span>{line}</span>
                </li>
              ))}
            </ul>
          </section>

          <section className="card">
            <h2>Skill gap roadmap</h2>
            {result.roadmap.length === 0 && <p className="muted">No gaps. Great fit!</p>}
            {result.roadmap.map((r) => (
              <div key={r.skill} className="road">
                <div className="road-head">
                  <strong>{r.skill}</strong>
                  <span className={`tag ${r.priority.startsWith("High") ? "high" : "med"}`}>
                    {r.priority}
                  </span>
                  <span className="muted">~{r.days} days</span>
                </div>
                <p>{r.plan}</p>
              </div>
            ))}
            {result.roadmap.length > 0 && (
              <p className="muted">Estimated time to close all gaps: ~{totalDays} days</p>
            )}
          </section>

          <section className="card">
            <h2>Best resume line for each job line</h2>
            <table>
              <thead>
                <tr><th>Job line</th><th>Closest resume line</th><th>Similarity</th></tr>
              </thead>
              <tbody>
                {result.semantic_pairs.map(([jdLine, resLine, sim], i) => (
                  <tr key={i}>
                    <td>{jdLine}</td>
                    <td>{resLine}</td>
                    <td>{sim}</td>
                  </tr>
                ))}
              </tbody>
            </table>
          </section>
        </>
      )}

      <footer className="muted">
        Decision support only. A human recruiter should make the final decision.
      </footer>
    </div>
  );
}