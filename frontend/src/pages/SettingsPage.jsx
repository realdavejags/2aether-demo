function SettingsPage({ qaData }) {
  return (
    <div className="card canvas-narrow" style={{ maxWidth: 640 }}>
      <h3 className="card-title">About 2Aether</h3>
      <table className="table">
        <tbody>
          <tr><td>Version</td><td>2.0 (redesigned UI)</td></tr>
          <tr><td>Data policy</td><td>Fully local and cloudless. Nothing leaves this machine.</td></tr>
          <tr><td>Analysis engine</td><td>Silent Whisper (backend)</td></tr>
          <tr><td>Last data refresh</td><td>{qaData.lastUpdated || "—"}</td></tr>
        </tbody>
      </table>
      <p className="card-note">Theme switching (light / dark) planned for a future update.</p>
    </div>
  );
}

export default SettingsPage;
