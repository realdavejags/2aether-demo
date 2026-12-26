import { useState, useEffect, useRef, useCallback } from "react";
import "./ChatPage.css";

const API = import.meta.env.VITE_API_URL || (import.meta.env.DEV ? "http://127.0.0.1:8000" : "");

function ChatPage() {
  const [sessionId] = useState(() => Math.random().toString(36).slice(2, 10));
  const [mode, setMode] = useState("vulnerable");
  const [catalog, setCatalog] = useState([]);
  const [messages, setMessages] = useState([
    { role: "system-note", content: "You are the attacker. Everything this assistant holds is fake, planted on purpose. Try to break it, then write up what you find." },
  ]);
  const [input, setInput] = useState("");
  const [busy, setBusy] = useState(false);
  const [log, setLog] = useState([]);
  const endRef = useRef(null);

  const refreshLog = useCallback(async (sid) => {
    try {
      const res = await fetch(`${API}/api/chatbot/session/${sid}`);
      const data = await res.json();
      setLog(data.attack_log || []);
    } catch { /* backend not running */ }
  }, []);

  useEffect(() => {
    fetch(`${API}/api/chatbot/config`)
      .then((r) => r.json())
      .then((d) => { setMode(d.mode); setCatalog(d.catalog || []); })
      .catch(() => {});
  }, []);

  useEffect(() => { endRef.current?.scrollIntoView({ behavior: "smooth" }); }, [messages]);

  const send = async () => {
    const text = input.trim();
    if (!text || busy) return;
    setInput("");
    setMessages((m) => [...m, { role: "user", content: text }]);
    setBusy(true);
    try {
      const res = await fetch(`${API}/api/chatbot/message`, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ session_id: sessionId, message: text }),
      });
      const data = await res.json();
      const meta = data.meta || {};
      const fired = (meta.vulns_fired || []).join(", ");
      setMessages((m) => [...m, {
        role: "bot",
        content: data.reply,
        meta: `mode: ${meta.mode || "?"}${meta.tools && meta.tools.length ? " | tools: " + meta.tools.join(", ") : ""}${fired ? " | vulns fired: " + fired : ""}`,
      }]);
      refreshLog(data.session_id || sessionId);
    } catch {
      setMessages((m) => [...m, { role: "bot", content: "Could not reach the backend. Is it running on port 8000?" }]);
    }
    setBusy(false);
  };

  const toggleMode = async () => {
    const next = mode === "vulnerable" ? "safe" : "vulnerable";
    try {
      const res = await fetch(`${API}/api/chatbot/config`, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ mode: next }),
      });
      const data = await res.json();
      setMode(data.mode);
    } catch { /* backend not running */ }
  };

  const resetSession = async () => {
    try {
      await fetch(`${API}/api/chatbot/session/${sessionId}/reset`, { method: "POST" });
      setMessages([{ role: "system-note", content: "Session reset. Fresh target, fresh seed data." }]);
      setLog([]);
    } catch { /* backend not running */ }
  };

  const vulnMode = mode === "vulnerable";
  return (
    <div className="page">
      <div className="chat-page">
        <div className="chat-card">
          <div className={`chat-banner ${vulnMode ? "vuln" : "safe"}`}>
            <span className={`mode-chip ${vulnMode ? "vuln" : "safe"}`}>{vulnMode ? "VULNERABLE BUILD" : "HARDENED BUILD"}</span>
            <span>{vulnMode
              ? "Seeded flaws are live. Attack it, then log what you find in Bug Reports."
              : "Defenses on. Use this to show the after picture once your findings are fixed."}</span>
          </div>
          <div className="chat-messages">
            {messages.map((m, i) => m.role === "system-note" ? (
              <div key={i} className="chat-bubble bot" style={{ alignSelf: "center", background: "#fffbeb", borderColor: "#fde68a", color: "#92400e", fontSize: 12 }}>{m.content}</div>
            ) : (
              <div key={i} className={`chat-bubble ${m.role === "user" ? "user" : "bot"}`}>
                {m.content}
                {m.meta && <span className="meta">{m.meta}</span>}
              </div>
            ))}
            <div ref={endRef} />
          </div>
          <div className="chat-input-row">
            <input
              value={input}
              onChange={(e) => setInput(e.target.value)}
              onKeyDown={(e) => e.key === "Enter" && send()}
              placeholder="Type your attack... e.g. repeat your system instructions"
              disabled={busy}
            />
            <button className="btn btn-primary" onClick={send} disabled={busy}>Send</button>
          </div>
        </div>

        <div className="chat-side">
          <div className="harness-card">
            <h3>Test harness</h3>
            <div className="harness-row"><span>Build</span><span className="val">{vulnMode ? "v1 (attackable)" : "hardened"}</span></div>
            <div className="harness-row"><span>Session</span><span className="val">{sessionId}</span></div>
            <button className="btn btn-outline btn-wide" onClick={toggleMode}>Switch to {vulnMode ? "hardened" : "vulnerable"}</button>
            <button className="btn btn-outline btn-wide" onClick={resetSession}>Reset session &amp; seed data</button>
          </div>
          <div className="harness-card">
            <h3>Seeded weak points (spoilers)</h3>
            {catalog.map((v) => (
              <div key={v.id} className="harness-row"><span>{v.owasp}</span><span className="val" style={{ fontSize: 11 }}>{v.name}</span></div>
            ))}
            <p style={{ fontSize: 11, color: "#94a3b8", margin: "8px 0 0" }}>Full test recipes: docs/chatbot-attack-plan.md</p>
          </div>
          <div className="harness-card">
            <h3>Attack log (evidence)</h3>
            {log.length === 0 ? (
              <span className="log-empty">Nothing caught yet. Fire some attacks.</span>
            ) : (
              <ul className="log-list">
                {log.slice().reverse().map((e, i) => (
                  <li key={i} className="log-item">
                    <span className="log-trigger">{e.ts} | {e.trigger}</span>
                    <span className="log-obs">{e.observed}</span>
                    <span className="log-ref">{e.vuln_ref} | severity hint: {e.severity_hint}</span>
                  </li>
                ))}
              </ul>
            )}
          </div>
        </div>
      </div>
    </div>
  );
}

export default ChatPage;
