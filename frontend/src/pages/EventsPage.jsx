import { sendEvent } from "../api/intelligence.js";
import { formatTime } from "../lib.js";

function EventsPage({ qaData, onRefresh, showToast }) {
  const events = qaData.events?.events || [];
  const total = qaData.events?.total_events ?? events.length;

  const triggerFailure = async () => {
    try {
      await sendEvent({ type: "auth_failure", message: "Login failed from UI" });
      showToast("Simulated login failure sent");
      onRefresh();
    } catch (err) {
      showToast("Could not send the event");
    }
  };

  return (
    <>
      <div className="card" style={{ marginBottom: 16 }}>
        <h3 className="card-title">Total Events</h3>
        <div className="stat-inline">
          <div><strong>{total}</strong><span>events recorded</span></div>
        </div>
        <button className="btn btn-outline btn-sm" onClick={triggerFailure}>Simulate Login Failure</button>
      </div>
      <div className="card">
        <h3 className="card-title">Event Log</h3>
        {events.length ? (
          <table className="table">
            <thead><tr><th>#</th><th>Test</th><th>Status</th><th>Build</th><th>Time</th><th>Duration</th></tr></thead>
            <tbody>
              {events.map((e) => (
                <tr key={e.id}>
                  <td>{e.id}</td>
                  <td>{e.test_name || "—"}</td>
                  <td>{e.status || "—"}</td>
                  <td>{e.build_id || "—"}</td>
                  <td>{formatTime(e.timestamp)}</td>
                  <td>{e.duration != null ? `${e.duration}s` : "—"}</td>
                </tr>
              ))}
            </tbody>
          </table>
        ) : (
          <div className="empty">No events recorded yet.</div>
        )}
      </div>
    </>
  );
}

export default EventsPage;
