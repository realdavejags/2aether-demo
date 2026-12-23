const API_BASE = import.meta.env.VITE_API_URL || (import.meta.env.DEV ? "http://127.0.0.1:8000" : "");

// 🔹 Fetch analysis
export async function getAnalysis() {
  const res = await fetch(`${API_BASE}/intelligence/analyze`);
  return res.json();
}

// 🔹 Send event (FIXED)
export async function sendEvent(event) {
  const res = await fetch(`${API_BASE}/intelligence/ingest`, {
    method: "POST",
    headers: {
      "Content-Type": "application/json"
    },
    body: JSON.stringify(event)
  });

  return res.json();
}

// 🔹 Fix issue
export async function fixIssue(eventId) {
  const res = await fetch(`${API_BASE}/intelligence/fix/${eventId}`, {
    method: "POST"
  });

  return res.json();
}