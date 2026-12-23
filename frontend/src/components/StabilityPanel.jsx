import { useState } from "react";

function StabilityPanel({ stability, loading, lastUpdated }) {
  const [open, setOpen] = useState(true);

  if (loading) {
    return <div className="card">Loading Stability...</div>;
  }

  if (!stability) {
    return <div className="card">No Stability Data</div>;
  }

  const data = stability;

  return (
    <div className="card">
      <h2
        onClick={() => setOpen(!open)}
        style={{ cursor: "pointer" }}
      >
        🏗️ Build Stability {open ? "▲" : "▼"}
      </h2>

      {open && (
        <>
          <div className="score">{data.stability_score}</div>
          <p className="status">{data.status}</p>

          <p className="timestamp">
            Last updated: {lastUpdated || "—"}
          </p>
        </>
      )}
    </div>
  );
}

export default StabilityPanel;