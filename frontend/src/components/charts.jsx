import { SEVERITY_COLORS } from "../lib.js";

export function DonutChart({ severityCounts }) {
  const data = Object.entries(severityCounts)
    .map(([label, value]) => ({ label, value, color: SEVERITY_COLORS[label] }))
    .filter((d) => d.value > 0);
  const total = data.reduce((s, d) => s + d.value, 0);
  if (!total) return <div className="empty">No issues detected. All clear.</div>;

  const r = 56;
  const c = 2 * Math.PI * r;
  let acc = 0;
  return (
    <div className="donut-wrap">
      <div className="donut-box">
        <svg viewBox="0 0 160 160" width="160" height="160">
          <circle cx="80" cy="80" r={r} fill="none" stroke="#eef2f7" strokeWidth="22" />
          {data.map((d, i) => {
            const frac = d.value / total;
            const seg = (
              <circle key={i} cx="80" cy="80" r={r} fill="none" stroke={d.color} strokeWidth="22"
                strokeDasharray={`${Math.max(frac * c - 2, 0.5)} ${c}`}
                strokeDashoffset={-acc * c} transform="rotate(-90 80 80)" />
            );
            acc += frac;
            return seg;
          })}
        </svg>
        <div className="donut-center"><strong>{total}</strong><span>tests failing</span></div>
      </div>
      <ul className="legend">
        {data.map((d) => (
          <li key={d.label}>
            <span className="legend-dot" style={{ background: d.color }} />
            {d.label[0].toUpperCase() + d.label.slice(1)} · {d.value}
          </li>
        ))}
      </ul>
    </div>
  );
}

export function TrendChart({ points }) {
  if (!points.length) return <div className="empty">Not enough failure data yet to draw a trend.</div>;
  const w = 520, h = 190, p = 26;
  const max = Math.max(...points.map((q) => q.value), 1);
  const xs = (i) => p + (i * (w - 2 * p)) / Math.max(points.length - 1, 1);
  const ys = (v) => h - p - (v / max) * (h - 2 * p);
  const line = points.map((q, i) => `${i === 0 ? "M" : "L"}${xs(i)},${ys(q.value)}`).join(" ");
  const area = `${line} L${xs(points.length - 1)},${h - p} L${xs(0)},${h - p} Z`;
  return (
    <svg viewBox={`0 0 ${w} ${h}`} width="100%" style={{ display: "block" }}>
      <path d={area} fill="rgba(13,148,136,.14)" />
      <path d={line} fill="none" stroke="#0d9488" strokeWidth="2.4" strokeLinejoin="round" strokeLinecap="round" />
      {points.map((q, i) => (
        <circle key={i} cx={xs(i)} cy={ys(q.value)} r="3" fill="#0d9488" />
      ))}
      <text x={p} y={h - 6} fontSize="11" fill="#64748b">{points[0].label}</text>
      <text x={w - p} y={h - 6} fontSize="11" fill="#64748b" textAnchor="end">{points[points.length - 1].label}</text>
    </svg>
  );
}

export function ModuleBars({ items }) {
  if (!items.length) return <div className="empty">No failing modules to rank yet.</div>;
  const max = Math.max(...items.map((i) => i.count), 1);
  return (
    <div>
      {items.map((it) => (
        <div className="bar-row" key={it.name}>
          <span className="bar-name" title={it.name}>{it.name}</span>
          <div className="bar-track">
            <div className="bar-fill" style={{ width: `${(it.count / max) * 100}%`, background: SEVERITY_COLORS[it.severity] }} />
          </div>
          <span className="bar-count">{it.count}</span>
        </div>
      ))}
    </div>
  );
}
