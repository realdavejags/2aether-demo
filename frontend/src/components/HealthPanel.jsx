import { useState } from "react";

function HealthPanel({ health, loading, lastUpdated }) {
  const [open, setOpen] = useState(true); // ✅ KEEP UI STATE

  if (loading) {
    return <div className="card">Loading Health...</div>;
  }

  if (!health) {
    return <div className="card">No Health Data</div>;
  }

  const data = health;

  return (
    <div className="card">
      <h2
        onClick={() => setOpen(!open)}
        style={{ cursor: "pointer" }}
      >
        🧪 Test Suite Health {open ? "▲" : "▼"}
      </h2>

      {open && (
        <>
          <div className="score">{data.health_score}</div>
          <p className="status">{data.status}</p>

          <p className="timestamp">
            Last updated: {lastUpdated || "—"}
          </p>
        </>
      )}
    </div>
  );
}

export default HealthPanel;