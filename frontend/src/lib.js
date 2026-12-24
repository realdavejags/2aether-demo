export const SEVERITY_COLORS = {
  critical: "#db2777",
  high: "#d97706",
  medium: "#0d9488",
  low: "#94a3b8",
};

export const SEVERITY_ORDER = ["critical", "high", "medium", "low"];

export function severityForCount(n) {
  if (n >= 7) return "critical";
  if (n >= 4) return "high";
  if (n >= 2) return "medium";
  return "low";
}

// Derive the whole failure picture from raw events.
export function summarizeFailures(events) {
  const fails = (events || []).filter((e) => (e.status || "").toLowerCase() === "failed");
  const byTest = {};
  for (const f of fails) {
    const key = f.test_name || "unknown";
    byTest[key] = (byTest[key] || 0) + 1;
  }
  const tests = Object.entries(byTest).map(([name, count]) => ({
    name,
    count,
    severity: severityForCount(count),
  }));
  const severityCounts = { critical: 0, high: 0, medium: 0, low: 0 };
  for (const t of tests) severityCounts[t.severity] += 1;

  const sortedFails = [...fails].sort((a, b) =>
    String(a.timestamp || "").localeCompare(String(b.timestamp || ""))
  );
  return { fails, tests, severityCounts, sortedFails };
}

// Buckets of failures over time (per bucket of ~10 minutes of data span).
export function trendBuckets(sortedFails, targetBuckets = 10) {
  if (!sortedFails.length) return [];
  const times = sortedFails.map((f) => new Date(f.timestamp).getTime()).filter((t) => !isNaN(t));
  if (!times.length) return [];
  const min = Math.min(...times);
  const max = Math.max(...times);
  const span = Math.max(max - min, 1);
  const bucketMs = Math.max(span / targetBuckets, 1);
  const buckets = [];
  const n = Math.min(targetBuckets, Math.max(2, Math.ceil(span / bucketMs)));
  for (let i = 0; i < n; i++) buckets.push(0);
  for (const t of times) {
    const idx = Math.min(n - 1, Math.floor((t - min) / bucketMs));
    buckets[idx] += 1;
  }
  const fmt = (t) => {
    const d = new Date(t);
    return d.toLocaleTimeString([], { hour: "2-digit", minute: "2-digit" });
  };
  return buckets.map((value, i) => ({
    label: fmt(min + i * bucketMs),
    value,
  }));
}

export function formatTime(ts) {
  if (!ts) return "—";
  const d = new Date(ts);
  if (isNaN(d)) return String(ts);
  return d.toLocaleString([], { month: "short", day: "numeric", hour: "2-digit", minute: "2-digit" });
}
