import { useState } from "react";

function BugReportModal({ onClose, onSubmit }) {
  const [title, setTitle] = useState("");
  const [severity, setSeverity] = useState("medium");
  const [steps, setSteps] = useState("");

  const submit = (e) => {
    e.preventDefault();
    if (!title.trim()) return;
    onSubmit({ title: title.trim(), severity, steps: steps.trim() });
  };

  return (
    <div className="modal-backdrop" onClick={onClose}>
      <form className="modal" onClick={(e) => e.stopPropagation()} onSubmit={submit}>
        <h2>Submit Bug Report</h2>
        <div className="field">
          <label>Title</label>
          <input value={title} onChange={(e) => setTitle(e.target.value)} placeholder="Short summary of the bug" required />
        </div>
        <div className="field">
          <label>Severity</label>
          <select value={severity} onChange={(e) => setSeverity(e.target.value)}>
            <option value="low">Low</option>
            <option value="medium">Medium</option>
            <option value="high">High</option>
            <option value="critical">Critical</option>
          </select>
        </div>
        <div className="field">
          <label>Steps to reproduce</label>
          <textarea value={steps} onChange={(e) => setSteps(e.target.value)} placeholder={"1. Go to ...\n2. Click ..."} />
        </div>
        <p className="card-note">Saved locally for now. The alert-to-QA-leads layer ships next.</p>
        <div className="modal-foot">
          <button type="button" className="btn btn-outline" onClick={onClose}>Cancel</button>
          <button type="submit" className="btn btn-primary">Submit</button>
        </div>
      </form>
    </div>
  );
}

export default BugReportModal;
