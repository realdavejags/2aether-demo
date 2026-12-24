import { SEVERITY_COLORS } from "../lib.js";

function AnalysisModal({ report, onClose }) {
  if (!report) return null;
  return (
    <div className="modal-backdrop" onClick={onClose}>
      <div className="modal" onClick={(e) => e.stopPropagation()}>
        <h2>Analysis Report</h2>
        <div className="stat-inline">
          <div><strong>{report.total_events}</strong><span>Total events</span></div>
          <div><strong>{report.issues_detected}</strong><span>Issues detected</span></div>
        </div>
        {report.findings && report.findings.length > 0 ? (
          <>
            <h3 style={{ fontSize: 14, margin: "14px 0 8px" }}>Findings</h3>
            {report.findings.map((f, i) => (
              <div key={i} style={{ display: "flex", gap: 10, alignItems: "flex-start", padding: "8px 0", borderBottom: "1px solid var(--border)" }}>
                <span className="pill" style={{ background: SEVERITY_COLORS[(f.severity || "low").toLowerCase()] || SEVERITY_COLORS.low }}>
                  {(f.severity || "low").toUpperCase()}
                </span>
                <span>{f.issue}</span>
              </div>
            ))}
          </>
        ) : (
          <p className="empty">No issues detected this run.</p>
        )}
        <div className="modal-foot">
          <button className="btn btn-primary" onClick={onClose}>Close</button>
        </div>
      </div>
    </div>
  );
}

export default AnalysisModal;
