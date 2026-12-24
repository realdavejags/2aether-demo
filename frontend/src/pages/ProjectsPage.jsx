import { useEffect, useState } from "react";
import { useNavigate } from "react-router-dom";

const STORAGE_KEY = "aether_projects";

const SEED = [
  { id: "p-storefront", name: "Storefront API", method: "pointer", source: "/home/you/storefront-api", lastScan: "Today, 5:41 PM", health: 96, runs: 412 },
  { id: "p-mobile", name: "Mobile Checkout App", method: "push", source: "Test runner posts results to 2Aether", lastScan: "Today, 4:12 PM", health: 88, runs: 173 },
];

function loadProjects() {
  try {
    const raw = window.localStorage.getItem(STORAGE_KEY);
    if (raw) {
      const parsed = JSON.parse(raw);
      if (Array.isArray(parsed) && parsed.length) return parsed;
    }
  } catch { /* private mode */ }
  return SEED;
}

function ProjectsPage({ showToast }) {
  const navigate = useNavigate();
  const [projects, setProjects] = useState(loadProjects);
  const [showNew, setShowNew] = useState(false);
  const [form, setForm] = useState({ name: "", method: "pointer", source: "" });

  useEffect(() => {
    try { window.localStorage.setItem(STORAGE_KEY, JSON.stringify(projects)); } catch { /* private mode */ }
  }, [projects]);

  const openProject = (p) => {
    try {
      window.localStorage.setItem("aether_active_project", p.id);
      window.localStorage.setItem("aether_first_scan_done", "1");
    } catch { /* private mode */ }
    navigate("/");
  };

  const submit = (e) => {
    e.preventDefault();
    if (!form.name.trim()) return;
    const p = {
      id: `p-${Date.now()}`,
      name: form.name.trim(),
      method: form.method,
      source: form.method === "pointer" ? (form.source.trim() || "Folder or URL not set yet") : "Test runner posts results to 2Aether",
      lastScan: "Never",
      health: null,
      runs: 0,
    };
    setProjects((prev) => [...prev, p]);
    setForm({ name: "", method: "pointer", source: "" });
    setShowNew(false);
    if (showToast) showToast(`Project "${p.name}" added`);
  };

  return (
    <>
      <h1 className="page-title">Projects</h1>
      <p className="card-note" style={{ maxWidth: 720, marginBottom: 16 }}>
        Each project is a program you are testing. You keep 2Aether running and link the program to it:
        point 2Aether at a folder or URL, or let your test runner push results in.
        Nothing is installed inside the program you are testing, and everything stays on this machine.
      </p>

      <div className="proj-grid">
        {projects.map((p) => (
          <button key={p.id} type="button" className="proj-card" onClick={() => openProject(p)}>
            <div style={{ display: "flex", justifyContent: "space-between", alignItems: "center", gap: 8 }}>
              <span className="proj-name">{p.name}</span>
              <span className="pill pill-teal">{p.method === "pointer" ? "Pointer" : "Push"}</span>
            </div>
            <span className="proj-meta">{p.source}</span>
            <span className="proj-meta">
              {p.lastScan === "Never" ? "Not scanned yet" : `Last scan: ${p.lastScan}`}
              {" · "}
              {p.runs ? `${p.runs} runs` : "no runs yet"}
            </span>
            <span className="proj-health">{p.health == null ? "New project" : `Suite health ${p.health}`}</span>
          </button>
        ))}

        <button type="button" className="proj-card new-card" onClick={() => setShowNew(true)}>
          <span style={{ fontSize: 24, fontWeight: 700 }}>+</span>
          <span className="proj-name">New Project</span>
          <span className="proj-meta">Link a program you are testing</span>
        </button>
      </div>

      {showNew && (
        <div className="modal-backdrop" onClick={() => setShowNew(false)}>
          <form className="modal" onClick={(e) => e.stopPropagation()} onSubmit={submit}>
            <h2>New Project</h2>
            <div className="field">
              <label>Project name</label>
              <input
                value={form.name}
                onChange={(e) => setForm({ ...form, name: e.target.value })}
                placeholder="e.g. Storefront API"
                autoFocus
              />
            </div>
            <div className="field">
              <label>How does 2Aether connect to it?</label>
              <div className="radio-row">
                <label className="radio-opt">
                  <input
                    type="radio"
                    name="method"
                    checked={form.method === "pointer"}
                    onChange={() => setForm({ ...form, method: "pointer" })}
                  />
                  <span>
                    <strong>Point at it</strong>
                    <br />
                    <small>Give 2Aether the folder or URL of the program you are testing.</small>
                  </span>
                </label>
                <label className="radio-opt">
                  <input
                    type="radio"
                    name="method"
                    checked={form.method === "push"}
                    onChange={() => setForm({ ...form, method: "push" })}
                  />
                  <span>
                    <strong>Push results in</strong>
                    <br />
                    <small>Your test runner sends its results to 2Aether&apos;s local endpoint.</small>
                  </span>
                </label>
              </div>
            </div>
            {form.method === "pointer" ? (
              <div className="field">
                <label>Folder or URL</label>
                <input
                  value={form.source}
                  onChange={(e) => setForm({ ...form, source: e.target.value })}
                  placeholder="/home/you/my-app or https://staging.myapp.com"
                />
              </div>
            ) : (
              <div className="field">
                <label>Local endpoint your test runner posts to</label>
                <input readOnly value="http://127.0.0.1:8000/events" onFocus={(e) => e.target.select()} />
              </div>
            )}
            <p className="card-note">Everything stays on this machine. Nothing is installed inside the program you are testing.</p>
            <div className="modal-foot">
              <button type="button" className="btn btn-outline" onClick={() => setShowNew(false)}>Cancel</button>
              <button type="submit" className="btn btn-primary">Add Project</button>
            </div>
          </form>
        </div>
      )}
    </>
  );
}

export default ProjectsPage;
