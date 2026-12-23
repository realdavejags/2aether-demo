import { useState, useEffect } from "react";
import { useNavigate } from "react-router-dom";
import { getAnalysis } from "../api/intelligence";

function IntelligencePanel() {
  const [open, setOpen] = useState(true);
  const [analysis, setAnalysis] = useState(null);
  const [loading, setLoading] = useState(true);
  const [lastUpdated, setLastUpdated] = useState(null);

  const navigate = useNavigate();

  // 🔥 Load analysis from backend
  const loadAnalysis = async () => {
    try {
      setLoading(true);

      const res = await getAnalysis();
      console.log("Analysis data:", res);

      setAnalysis(res);
      setLastUpdated(new Date().toLocaleTimeString());
    } catch (err) {
      console.error("Failed to load analysis:", err);
    } finally {
      setLoading(false);
    }
  };

  // 🔁 Run once on mount
  useEffect(() => {
    loadAnalysis();
  }, []);

  if (loading) {
    return <div className="card">Loading Intelligence...</div>;
  }

  return (
    <div className="card">

      {/* HEADER */}
      <h2 onClick={() => setOpen(!open)} style={{ cursor: "pointer" }}>
        🧠 Silent Whisper Insights {open ? "▲" : "▼"}
      </h2>

      {open && (
        <div style={{ marginTop: "15px" }}>

          {/* SYSTEM STATUS */}
          <div style={{ marginBottom: "12px" }}>
            <strong>System Status</strong>
            <p>
              {analysis?.issues_detected > 0 ? "issues detected" : "healthy"}
            </p>
          </div>

          {/* RISK LEVEL */}
          <div style={{ marginBottom: "12px" }}>
            <strong>Risk Level</strong>
            <p>
              {analysis?.issues_detected > 3
                ? "high"
                : analysis?.issues_detected > 0
                ? "medium"
                : "low"}
            </p>
          </div>

          {/* HEALTH SCORE */}
          <div style={{ marginBottom: "12px" }}>
            <strong>System Health Score</strong>
            <p>
              {analysis
                ? Math.max(0, 100 - analysis.issues_detected * 10)
                : "N/A"}
            </p>
          </div>

          {/* LIVE ISSUE COUNT */}
          <div style={{ marginTop: "20px", marginBottom: "12px" }}>
            <strong>Live Issues Detected</strong>
            <p>{analysis?.issues_detected ?? 0}</p>
          </div>

          {/* FINDINGS */}
          <div>
            {analysis?.findings?.length > 0 ? (
              analysis.findings.map((item, index) => (
                <div
                  key={index}
                  onClick={() => navigate(`/issue/${item.event_id}`)}
                  style={{
                    cursor: "pointer",
                    border: "1px solid #333",
                    padding: "10px",
                    marginBottom: "10px",
                    borderRadius: "8px"
                  }}
                >
                  <strong>{item.issue}</strong>
                  <p>Severity: {item.severity}</p>
                </div>
              ))
            ) : (
              <p>No issues detected</p>
            )}
          </div>

          {/* 🔥 SINGLE BUTTON */}
          <button onClick={loadAnalysis} style={{ marginTop: "15px" }}>
            Run Analysis
          </button>

          {/* TIMESTAMP */}
          <p className="timestamp" style={{ marginTop: "15px" }}>
            Last updated: {lastUpdated || "—"}
          </p>

        </div>
      )}
    </div>
  );
}

export default IntelligencePanel;