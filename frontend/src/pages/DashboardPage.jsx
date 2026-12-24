import { useMemo, useState } from "react";
import { Link } from "react-router-dom";
import KpiCards from "../components/KpiCards.jsx";
import SlicerRow, { SLICER_ALL } from "../components/SlicerRow.jsx";
import { DonutChart, TrendChart, ModuleBars } from "../components/charts.jsx";
import RecentFailures from "../components/RecentFailures.jsx";
import { summarizeFailures, trendBuckets, formatTime } from "../lib.js";

const getFlag = (k) => {
  try { return window.localStorage.getItem(k) === "1"; } catch { return false; }
};
const setFlag = (k) => {
  try { window.localStorage.setItem(k, "1"); } catch { /* private mode */ }
};

function DashboardPage({ qaData, onRunAnalysis }) {
  const [filters, setFilters] = useState({ dateRange: "all", severity: SLICER_ALL, module: SLICER_ALL, environment: SLICER_ALL });
  const [welcomeSeen, setWelcomeSeen] = useState(() => getFlag("aether_welcome_seen"));
  const [scanDone, setScanDone] = useState(() => getFlag("aether_first_scan_done"));

  const events = qaData.events?.events || [];
  const overview = qaData.overview?.dashboard;
  const analysis = qaData.analysis;

  const runScan = () => {
    setFlag("aether_welcome_seen");
    setFlag("aether_first_scan_done");
    setWelcomeSeen(true);
    setScanDone(true);
    if (onRunAnalysis) onRunAnalysis();
  };
  const dismissWelcome = () => {
    setFlag("aether_welcome_seen");
    setWelcomeSeen(true);
  };

  const isFirstRun = !qaData.loading && !welcomeSeen;
  const isBlankCanvas = !qaData.loading && welcomeSeen && !scanDone;

  const sum = useMemo(() => summarizeFailures(events), [events]);

  const filtered = useMemo(() => {
    let rows = sum.sortedFails.map((f) => {
      const test = sum.tests.find((t) => t.name === (f.test_name || "unknown"));
      return { ...f, severity: test ? test.severity : "low", timeLabel: formatTime(f.timestamp) };
    });
    if (filters.severity !== SLICER_ALL) rows = rows.filter((r) => r.severity === filters.severity);
    if (filters.module !== SLICER_ALL) rows = rows.filter((r) => (r.test_name || "unknown") === filters.module);
    if (filters.dateRange !== "all") {
      const days = filters.dateRange === "7d" ? 7 : 30;
      const cutoff = Date.now() - days * 86400000;
      rows = rows.filter((r) => new Date(r.timestamp).getTime() >= cutoff);
    }
    return rows;
  }, [sum, filters]);

  const severityCounts = useMemo(() => {
    const counts = { critical: 0, high: 0, medium: 0, low: 0 };
    for (const t of sum.tests) {
      if (filters.severity === SLICER_ALL || t.severity === filters.severity) counts[t.severity] += 1;
    }
    return counts;
  }, [sum, filters]);

  const bars = useMemo(() => {
    let rows = sum.tests;
    if (filters.severity !== SLICER_ALL) rows = rows.filter((t) => t.severity === filters.severity);
    if (filters.module !== SLICER_ALL) rows = rows.filter((t) => t.name === filters.module);
    return [...rows].sort((a, b) => b.count - a.count).slice(0, 5);
  }, [sum, filters]);

  const points = useMemo(() => {
    let rows = filtered;
    if (filters.dateRange !== "all") return trendBuckets(rows, 8);
    return trendBuckets(rows, 10);
  }, [filtered, filters]);

  const exportCsv = () => {
    const lines = ["module,severity,time"];
    for (const r of filtered) lines.push(`"${r.test_name || "unknown"}",${r.severity},"${r.timeLabel}"`);
    const blob = new Blob([lines.join("\n")], { type: "text/csv" });
    const url = URL.createObjectURL(blob);
    const a = document.createElement("a");
    a.href = url;
    a.download = "2Aether-failures.csv";
    a.click();
    URL.revokeObjectURL(url);
  };

  const systemHealth = overview?.system_health?.system_health_score ?? qaData.health?.health_score ?? null;
  const stability = qaData.stability?.stability_score ?? null;
  const liveIssues = analysis?.issues_detected ?? null;
  const totalEvents = qaData.events?.total_events ?? events.length;
  const trendDirection = overview?.failure_trends?.trend_direction;

  if (isFirstRun) {
    return (
      <div className="card" style={{ padding: "56px 40px", textAlign: "center" }}>
        <svg width="48" height="48" viewBox="0 0 24 24" fill="none" style={{ marginBottom: 12 }} aria-hidden="true">
          <circle cx="10.5" cy="10.5" r="6.5" stroke="#0d9488" strokeWidth="2.2" />
          <line x1="15.5" y1="15.5" x2="21" y2="21" stroke="#0d9488" strokeWidth="2.2" strokeLinecap="round" />
        </svg>
        <h2 style={{ fontSize: 26, fontWeight: 800, color: "#0f172a", marginBottom: 10 }}>Welcome to 2Aether</h2>
        <p style={{ maxWidth: 560, margin: "0 auto 8px", color: "#475569", fontSize: 15, lineHeight: 1.6 }}>
          This dashboard fills up after your first scan. 2Aether watches your test runs, flags failing tests,
          and grades your suite health, all on your machine.
        </p>
        <p className="card-note" style={{ marginBottom: 22 }}>Nothing has been scanned here yet, so there is nothing to show. That is normal on a fresh install.</p>
        <button className="btn btn-primary" onClick={runScan}>Run Analysis</button>
        <button className="btn btn-outline" style={{ marginLeft: 8 }} onClick={dismissWelcome}>Take a look around first</button>
      </div>
    );
  }

  if (isBlankCanvas) {
    return (
      <>
        <KpiCards systemHealth={null} stability={null} liveIssues={null} totalEvents={0} trendDirection={null} />
        <div className="grid-2">
          <div className="card">
            <h3 className="card-title">Issues by Severity</h3>
            <p className="card-note" style={{ padding: "28px 4px" }}>No data yet. Run your first scan to fill this in.</p>
          </div>
          <div className="card">
            <h3 className="card-title">Failure Rate Over Time</h3>
            <p className="card-note" style={{ padding: "28px 4px" }}>Your scan history will chart here.</p>
          </div>
        </div>
        <div className="grid-2">
          <div className="card">
            <h3 className="card-title">Top Failing Modules</h3>
            <p className="card-note" style={{ padding: "28px 4px" }}>Nothing to rank yet.</p>
          </div>
          <div className="card">
            <h3 className="card-title">Recent Failures</h3>
            <p className="card-note" style={{ padding: "28px 4px" }}>No failures recorded yet. Run Analysis to get started.</p>
          </div>
        </div>
        <div className="slicer-row" style={{ marginTop: 4 }}>
          <button className="btn btn-primary" onClick={runScan}>Run Analysis</button>
          <Link className="btn btn-outline" to="/projects">Add a project</Link>
        </div>
        <p className="card-note">This canvas stays blank until your first scan. Everything 2Aether shows comes from runs on this machine.</p>
      </>
    );
  }

  return (
    <>
      <SlicerRow filters={filters} onChange={setFilters} testNames={sum.tests.map((t) => t.name)} />
      <KpiCards systemHealth={systemHealth} stability={stability} liveIssues={liveIssues} totalEvents={totalEvents} trendDirection={trendDirection} />
      <div className="grid-2">
        <div className="card">
          <h3 className="card-title">Issues by Severity</h3>
          <DonutChart severityCounts={severityCounts} />
        </div>
        <div className="card">
          <h3 className="card-title">Failure Rate Over Time</h3>
          <TrendChart points={points} />
        </div>
      </div>
      <div className="grid-2">
        <div className="card">
          <h3 className="card-title">Top Failing Modules</h3>
          <ModuleBars items={bars} />
        </div>
        <div className="card">
          <h3 className="card-title">Recent Failures</h3>
          <RecentFailures rows={filtered.slice(-6).reverse()} />
        </div>
      </div>
      <div className="slicer-row" style={{ marginTop: 4 }}>
        <button className="btn btn-outline btn-sm" onClick={exportCsv}>Export Report</button>
        <button className="btn btn-outline btn-sm" onClick={() => window.location.reload()}>Refresh</button>
        <button className="btn btn-outline btn-sm" disabled title="Available after the alert layer ships">Schedule Email</button>
      </div>
      <p className="card-note">Live issues count comes from the last analysis run. Hit Run Analysis to refresh it.</p>
    </>
  );
}

export default DashboardPage;
