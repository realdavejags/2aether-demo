import { SEVERITY_COLORS } from "../lib.js";

function RecentFailures({ rows }) {
  if (!rows.length) return <div className="empty">No failures match the current filters.</div>;
  return (
    <table className="table">
      <thead>
        <tr><th>Module</th><th>Severity</th><th>Time</th></tr>
      </thead>
      <tbody>
        {rows.map((r, i) => (
          <tr key={`${r.test_name}-${r.id}-${i}`}>
            <td>{r.test_name || "unknown"}</td>
            <td>
              <span className="pill" style={{ background: SEVERITY_COLORS[r.severity] }}>
                {r.severity[0].toUpperCase() + r.severity.slice(1)}
              </span>
            </td>
            <td>{r.timeLabel}</td>
          </tr>
        ))}
      </tbody>
    </table>
  );
}

export default RecentFailures;
