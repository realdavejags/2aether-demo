import { useState, useEffect } from "react";
import { Routes, Route } from "react-router-dom";

import HealthPanel from "./components/HealthPanel";
import StabilityPanel from "./components/StabilityPanel";
import IntelligencePanel from "./components/IntelligencePanel";
import EventsPanel from "./components/EventsPanel";

import IssuePage from "./pages/IssuePage";

const API = import.meta.env.VITE_API_URL || (import.meta.env.DEV ? "http://127.0.0.1:8000" : "");

function App() {
  const [qaData, setQaData] = useState({
    health: null,
    stability: null,
    intelligence: null,
    events: null,
    loading: true,
    lastUpdated: null,
  });

  const [report, setReport] = useState(null);
  const [showModal, setShowModal] = useState(false);

  // 🔥 RUN ANALYSIS (FIXED)
  const handleRunAnalysis = async () => {
    try {
      const res = await fetch(`${API}/intelligence/analyze`);
      const data = await res.json();

      setReport(data); // ✅ FIXED
      setShowModal(true);

      fetchAllData();
    } catch (err) {
      console.error("Analysis failed:", err);
    }
  };

  // 🔥 FETCH DASHBOARD DATA
  const fetchAllData = async () => {
    try {
      const [
        healthRes,
        stabilityRes,
        intelligenceRes,
        eventsRes
      ] = await Promise.all([
        fetch(`${API}/intelligence/test-suite-health`),
        fetch(`${API}/intelligence/build-stability`),
        fetch(`${API}/dashboard/overview`),
        fetch(`${API}/events`),
      ]);

      const health = await healthRes.json();
      const stability = await stabilityRes.json();
      const intelligence = await intelligenceRes.json();
      const events = await eventsRes.json();

      setQaData({
        health: health.data || health,
        stability: stability.data || stability,
        intelligence: intelligence.dashboard || intelligence,
        events: events,
        loading: false,
        lastUpdated: new Date().toLocaleTimeString(),
      });

    } catch (err) {
      console.error("Data fetch failed:", err);
    }
  };

  useEffect(() => {
    fetchAllData();
  }, []);

  return (
    <Routes>

      {/* 🟢 DASHBOARD */}
      <Route path="/" element={
        <div style={{
          padding: "30px",
          background: "#0b1220",
          minHeight: "100vh",
          color: "white",
          display: "flex",
          flexDirection: "column",
          alignItems: "center"
        }}>

          {/* HEADER */}
          <h1 style={{ color: "#38bdf8" }}>
            2Aether QA Intelligence
          </h1>

          {/* CONTROL PANEL */}
          <div className="card" style={{
            marginBottom: "25px",
            width: "100%",
            maxWidth: "700px",
            textAlign: "center"
          }}>
            <button onClick={handleRunAnalysis}>
              Run Analysis
            </button>
          </div>

          {/* INTELLIGENCE */}
          <div style={{
            width: "100%",
            maxWidth: "700px",
            marginBottom: "25px"
          }}>
            <IntelligencePanel
              intelligence={qaData.intelligence}
              loading={qaData.loading}
              lastUpdated={qaData.lastUpdated}
            />
          </div>

          {/* OTHER PANELS */}
          <div style={{
            width: "100%",
            maxWidth: "700px",
            display: "flex",
            flexDirection: "column",
            gap: "25px"
          }}>
            <HealthPanel
              health={qaData.health}
              loading={qaData.loading}
              lastUpdated={qaData.lastUpdated}
            />

            <StabilityPanel
              stability={qaData.stability}
              loading={qaData.loading}
              lastUpdated={qaData.lastUpdated}
            />

            <EventsPanel
              events={qaData.events}
              loading={qaData.loading}
              lastUpdated={qaData.lastUpdated}
            />
          </div>

          {/* 🔥 MODAL (FIXED) */}
          {showModal && report && (
            <div style={{
              position: "fixed",
              top: 0,
              left: 0,
              width: "100%",
              height: "100%",
              background: "rgba(0,0,0,0.6)",
              display: "flex",
              justifyContent: "center",
              alignItems: "center"
            }}>
              <div style={{
                background: "#1e293b",
                padding: "30px",
                borderRadius: "12px",
                width: "420px",
                textAlign: "center"
              }}>
                <h2>📄 Analysis Report</h2>

                <p><strong>Total Events:</strong> {report.total_events}</p>
                <p><strong>Issues Detected:</strong> {report.issues_detected}</p>

                <h3>Findings</h3>
                {report.findings.map((i, idx) => (
                  <p key={idx}>
                    {i.severity.toUpperCase()} - {i.issue}
                  </p>
                ))}

                <br />

                <button onClick={() => setShowModal(false)}>
                  Close
                </button>
              </div>
            </div>
          )}

        </div>
      } />

      {/* 🔵 ISSUE PAGE */}
      <Route path="/issue/:id" element={<IssuePage />} />

    </Routes>
  );
}

export default App;