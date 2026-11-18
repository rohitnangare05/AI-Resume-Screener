import { useState } from "react";
import "./App.css";

const API = "http://127.0.0.1:8000";

export default function Recruiter() {
  const [files, setFiles] = useState([]);
  const [jd, setJd] = useState("");
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState("");
  const [data, setData] = useState(null);

  async function rank() {
    setError("");
    setData(null);
    if (files.length === 0) return setError("Choose at least one resume.");
    if (!jd.trim()) return setError("Please paste a job description.");

    const form = new FormData();
    files.forEach((f) => form.append("resumes", f));
    form.append("jd_text", jd);

    setLoading(true);
    try {
      const res = await fetch(`${API}/rank`, { method: "POST", body: form });
      const json = await res.json();
      if (!res.ok) throw new Error(json.detail || "Something went wrong.");
      setData(json);
    } catch (e) {
      setError(e.message || "Could not reach the server. Is uvicorn running?");
    } finally {
      setLoading(false);
    }
  }

  return (
    <div className="page">
      <header className="hero">
        <h1>Recruiter View</h1>
        <p>Upload several resumes for one job and see them ranked.</p>
      </header>

      <section className="card">
        <div className="grid">
          <div>
            <label className="label">1. Resumes (PDF or DOCX, up to 20)</label>
            <input
              type="file"
              accept=".pdf,.docx"
              multiple
              onChange={(e) => setFiles(Array.from(e.target.files))}
            />
            {files.length > 0 && <p className="muted">{files.length} file(s) selected</p>}
          </div>
          <div>
            <label className="label">2. Job description</label>
            <textarea
              rows={9}
              value={jd}
              onChange={(e) => setJd(e.target.value)}
              placeholder="Paste the job description here..."
            />
          </div>
        </div>
        <button className="primary" onClick={rank} disabled={loading}>
          {loading ? "Ranking... (this can take a while for many resumes)" : "Rank candidates"}
        </button>
        {error && <div className="error">{error}</div>}
      </section>

      {data && (
        <section className="card">
          <h2>Ranking</h2>
          {data.warning && <div className="error">{data.warning}</div>}
          {data.errors.map((e, i) => (
            <div key={i} className="error">{e}</div>
          ))}
          {data.candidates.length === 0 && <p className="muted">No candidates could be scored.</p>}
          {data.candidates.length > 0 && (
            <table>
              <thead>
                <tr>
                  <th>#</th>
                  <th>Candidate (file)</th>
                  <th>Score</th>
                  <th>Skill</th>
                  <th>Semantic</th>
                  <th>Missing required</th>
                </tr>
              </thead>
              <tbody>
                {data.candidates.map((c, i) => (
                  <tr key={c.file + i}>
                    <td>{i + 1}</td>
                    <td>{c.file}</td>
                    <td>
                      <div className="bar"><div className="bar-fill" style={{ width: `${c.score}%` }} /></div>
                      <strong>{c.score}%</strong>
                    </td>
                    <td>{c.skill_score}%</td>
                    <td>{c.semantic_score}%</td>
                    <td>
                      {c.missing_required.length === 0 ? (
                        <span className="muted">None</span>
                      ) : (
                        <div className="chips">
                          {c.missing_required.map((s) => (
                            <span key={s} className="chip bad">{s}</span>
                          ))}
                        </div>
                      )}
                    </td>
                  </tr>
                ))}
              </tbody>
            </table>
          )}
        </section>
      )}
    </div>
  );
}