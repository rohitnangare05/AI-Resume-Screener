import { useState } from "react";
import App from "./App.jsx";
import Recruiter from "./Recruiter.jsx";
import "./Root.css";

export default function Root() {
  const [tab, setTab] = useState("candidate");
  return (
    <>
      <nav className="tabs">
        <button className={tab === "candidate" ? "tab active" : "tab"} onClick={() => setTab("candidate")}>
          Candidate view
        </button>
        <button className={tab === "recruiter" ? "tab active" : "tab"} onClick={() => setTab("recruiter")}>
          Recruiter view
        </button>
      </nav>
      {tab === "candidate" ? <App /> : <Recruiter />}
    </>
  );
}