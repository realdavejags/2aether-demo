function AlertsPage({ bugReports, qaData }) {
  const analysis = qaData.analysis;
  const findings = analysis?.findings || [];
  return (
    <div className="card">
      <h3 className="card-title">Alerts</h3>
      {!findings.length && !bugReports.length ? (
        <div className="empty">No active alerts. The alert-to-QA-leads layer ships next.</div>
      ) : (
        <>
          {findings.map((f, i) => (
            <div key={`f${i}`} style={{ display: "flex", gap: 10, padding: "8px 0", borderBottom: "1px solid var(--border)" }}>
              <span className="pill" style={{ background: { critical: "#db2777", high: "#d97706", medium: "#0d9488", low: "#94a3b8" }[(f.severity || "low").toLowerCase()] }}>{(f.severity || "low").toUpperCase()}</span>
              <span>{f.issue}</span>
            </div>
          ))}
          {bugReports.map((b) => (
            <div key={`b${b.id}`} style={{ display: "flex", gap: 10, padding: "8px 0", borderBottom: "1px solid var(--border)" }}>
              <span className="pill" style={{ background: { critical: "#db2777", high: "#d97706", medium: "#0d9488", low: "#94a3b8" }[b.severity] }}>{b.severity.toUpperCase()}</span>
              <span>Bug report: {b.title}</span>
            </div>
          ))}
        </>
      )}
    </div>
  );
}

export default AlertsPage;
