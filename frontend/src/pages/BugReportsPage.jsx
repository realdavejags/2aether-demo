function BugReportsPage({ bugReports, onNew }) {
  return (
    <>
      <div className="card" style={{ marginBottom: 16 }}>
        <h3 className="card-title">Submit a Bug Report</h3>
        <p style={{ margin: "0 0 12px", color: "var(--muted)" }}>
          Describe the bug and how to reproduce it. Reports feed the alert system.
        </p>
        <button className="btn btn-primary" onClick={onNew}>New Bug Report</button>
      </div>
      <div className="card">
        <h3 className="card-title">Submitted Reports</h3>
        {bugReports.length ? (
          <table className="table">
            <thead><tr><th>Title</th><th>Severity</th><th>Submitted</th></tr></thead>
            <tbody>
              {bugReports.map((b) => (
                <tr key={b.id}>
                  <td>{b.title}</td>
                  <td><span className="pill" style={{ background: { critical: "#db2777", high: "#d97706", medium: "#0d9488", low: "#94a3b8" }[b.severity] }}>{b.severity}</span></td>
                  <td>{b.createdAt}</td>
                </tr>
              ))}
            </tbody>
          </table>
        ) : (
          <div className="empty">No bug reports yet.</div>
        )}
      </div>
    </>
  );
}

export default BugReportsPage;
