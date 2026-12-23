import { useState } from "react";
import { sendEvent } from "../api/intelligence";

function EventsPanel({ events, loading, lastUpdated }) {
  const [open, setOpen] = useState(false);

  // 🔥 NEW: trigger event from UI
  const triggerFailure = async () => {
    const res = await sendEvent({
      type: "auth_failure",
      message: "Login failed from UI"
    });

    console.log("Event sent:", res);
  };

  if (loading) {
    return <div className="card">Loading Events...</div>;
  }

  if (!events) {
    return <div className="card">No Events Data</div>;
  }

  const data = events;

  return (
    <div className="card">
      <h2
        onClick={() => setOpen(!open)}
        style={{ cursor: "pointer" }}
      >
        📊 Total Events {open ? "▲" : "▼"}
      </h2>

      {open && (
        <>
          <div className="score">{data.total_events}</div>
          <p>Events Recorded</p>

          {/* 🔥 NEW BUTTON */}
          <button onClick={triggerFailure} style={{ marginTop: "10px" }}>
            Simulate Login Failure
          </button>

          <p className="timestamp">
            Last updated: {lastUpdated || "—"}
          </p>
        </>
      )}
    </div>
  );
}

export default EventsPanel;