function HealthScoresPage({ qaData }) {
  const health = qaData.health;
  const stability = qaData.stability;
  const overview = qaData.overview?.dashboard;
  const fusion = overview?.fusion;

  return (
    <div className="grid-2">
      <div className="card">
        <h3 className="card-title">Test Suite Health</h3>
        {health ? (
          <>
            <div className="stat-inline">
              <div><strong>{health.health_score}</strong><span>health score</span></div>
              <div><strong style={{ color: "var(--green)" }}>{health.status}</strong><span>status</span></div>
            </div>
            <p className="card-note">Flaky tests: {health.signals?.flaky_tests} · Repeated failures: {health.signals?.repeated_failures} · Risk score: {health.signals?.risk_score}</p>
          </>
        ) : <div className="empty">No health data yet.</div>}
      </div>
      <div className="card">
        <h3 className="card-title">Build Stability</h3>
        {stability ? (
          <>
            <div className="stat-inline">
              <div><strong>{stability.stability_score}</strong><span>stability score</span></div>
              <div><strong style={{ color: "var(--green)" }}>{stability.status}</strong><span>status</span></div>
            </div>
            <p className="card-note">Failure frequency: {stability.signals?.failure_frequency} · Correlations: {stability.signals?.correlations}</p>
          </>
        ) : <div className="empty">No stability data yet.</div>}
      </div>
      <div className="card" style={{ gridColumn: "1 / -1" }}>
        <h3 className="card-title">Silent Whisper Insight</h3>
        {fusion ? (
          <>
            <p style={{ margin: "0 0 8px" }}>{fusion.key_insight}</p>
            <p className="card-note">Risk score: {fusion.overall_risk_score} · Priority: {fusion.priority} · System status: {fusion.system_status}</p>
          </>
        ) : <div className="empty">No insight yet.</div>}
      </div>
    </div>
  );
}

export default HealthScoresPage;
