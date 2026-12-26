import { useState, useEffect, useCallback } from "react";
import { Routes, Route } from "react-router-dom";

import Sidebar from "./components/Sidebar.jsx";
import AnalysisModal from "./components/AnalysisModal.jsx";
import BugReportModal from "./components/BugReportModal.jsx";
import { IconHamburger } from "./components/Icons.jsx";

import DashboardPage from "./pages/DashboardPage.jsx";
import ProjectsPage from "./pages/ProjectsPage.jsx";
import EventsPage from "./pages/EventsPage.jsx";
import BugReportsPage from "./pages/BugReportsPage.jsx";
import HealthScoresPage from "./pages/HealthScoresPage.jsx";
import AlertsPage from "./pages/AlertsPage.jsx";
import SettingsPage from "./pages/SettingsPage.jsx";
import ChatPage from "./pages/ChatPage.jsx";
import IssuePage from "./pages/IssuePage.jsx";

const API = import.meta.env.VITE_API_URL || (import.meta.env.DEV ? "http://127.0.0.1:8000" : "");

function App() {
  const [menuOpen, setMenuOpen] = useState(true);
  const [qaData, setQaData] = useState({
    health: null, stability: null, overview: null, events: null, analysis: null,
    loading: true, lastUpdated: null,
  });
  const [showAnalysis, setShowAnalysis] = useState(false);
  const [analysisReport, setAnalysisReport] = useState(null);
  const [showBugModal, setShowBugModal] = useState(false);
  const [bugReports, setBugReports] = useState([]);
  const [toast, setToast] = useState(null);

  const showToast = useCallback((msg) => {
    setToast(msg);
    window.clearTimeout(showToast._t);
    showToast._t = window.setTimeout(() => setToast(null), 2600);
  }, []);

  const fetchAllData = useCallback(async () => {
    try {
      const [healthRes, stabilityRes, overviewRes, eventsRes, analysisRes] = await Promise.all([
        fetch(`${API}/intelligence/test-suite-health`),
        fetch(`${API}/intelligence/build-stability`),
        fetch(`${API}/dashboard/overview`),
        fetch(`${API}/events`),
        fetch(`${API}/intelligence/analyze`),
      ]);
      const health = await healthRes.json();
      const stability = await stabilityRes.json();
      const overview = await overviewRes.json();
      const events = await eventsRes.json();
      const analysis = await analysisRes.json();
      setQaData((prev) => ({
        ...prev,
        health, stability, overview, events, analysis,
        loading: false,
        lastUpdated: new Date().toLocaleTimeString(),
      }));
    } catch (err) {
      console.error("Data fetch failed:", err);
      setQaData((prev) => ({ ...prev, loading: false }));
    }
  }, []);

  useEffect(() => { fetchAllData(); }, [fetchAllData]);

  const handleRunAnalysis = async () => {
    try { window.localStorage.setItem("aether_first_scan_done", "1"); } catch { /* private mode */ }
    try {
      const res = await fetch(`${API}/intelligence/analyze`);
      const data = await res.json();
      setAnalysisReport(data);
      setQaData((prev) => ({ ...prev, analysis: data }));
      setShowAnalysis(true);
      fetchAllData();
    } catch (err) {
      console.error("Analysis failed:", err);
      showToast("Analysis failed. Is the backend running?");
    }
  };

  const submitBugReport = ({ title, severity, steps }) => {
    setBugReports((prev) => [
      { id: Date.now(), title, severity, steps, createdAt: new Date().toLocaleTimeString() },
      ...prev,
    ]);
    setShowBugModal(false);
    showToast("Bug report saved locally");
  };

  return (
    <div className="app-shell">
      <Sidebar open={menuOpen} onClose={() => setMenuOpen(false)} onRunAnalysis={handleRunAnalysis} />
      <div className={`main ${menuOpen ? "shifted" : ""}`}>
        <header className="topbar">
          <button className="hamburger" onClick={() => setMenuOpen(!menuOpen)} aria-label="Toggle menu"><IconHamburger /></button>
          <h1 className="topbar-title">2Aether</h1>
          <button className="btn btn-primary" onClick={handleRunAnalysis}>Run Analysis</button>
          <button className="btn btn-outline" onClick={() => setShowBugModal(true)}>Submit Bug Report</button>
        </header>
        <div className="canvas">
          <Routes>
            <Route path="/" element={<DashboardPage qaData={qaData} onRunAnalysis={handleRunAnalysis} />} />
            <Route path="/projects" element={<ProjectsPage showToast={showToast} />} />
            <Route path="/events" element={<EventsPage qaData={qaData} onRefresh={fetchAllData} showToast={showToast} />} />
            <Route path="/bug-reports" element={<BugReportsPage bugReports={bugReports} onNew={() => setShowBugModal(true)} />} />
            <Route path="/health" element={<HealthScoresPage qaData={qaData} />} />
            <Route path="/alerts" element={<AlertsPage bugReports={bugReports} qaData={qaData} />} />
            <Route path="/chat" element={<ChatPage />} />
            <Route path="/settings" element={<SettingsPage qaData={qaData} />} />
            <Route path="/issue/:id" element={<IssuePage />} />
          </Routes>
        </div>
      </div>

      {showAnalysis && <AnalysisModal report={analysisReport} onClose={() => setShowAnalysis(false)} />}
      {showBugModal && <BugReportModal onClose={() => setShowBugModal(false)} onSubmit={submitBugReport} />}
      {toast && <div className="toast">{toast}</div>}
    </div>
  );
}

export default App;
