import { IconArrowUp, IconArrowDown, IconWarn } from "./Icons.jsx";

function Kpi({ label, value, trend }) {
  return (
    <div className="kpi">
      <div className="kpi-label">{label}</div>
      <div className="kpi-value">
        {value === null || value === undefined ? "—" : value}
        {trend === "up" && <span className="kpi-arrow"><IconArrowUp /></span>}
        {trend === "down" && <span className="kpi-arrow"><IconArrowDown color="#16a34a" /></span>}
        {trend === "warn" && <span className="kpi-arrow"><IconWarn /></span>}
        {trend === "flat" && <span className="kpi-arrow"><IconArrowDown color="#94a3b8" /></span>}
      </div>
    </div>
  );
}

export default function KpiCards({ systemHealth, stability, liveIssues, totalEvents, trendDirection }) {
  return (
    <div className="kpi-row">
      <Kpi label="System Health" value={systemHealth} trend={systemHealth === null || systemHealth === undefined ? null : (systemHealth >= 90 ? "up" : "warn")} />
      <Kpi label="Build Stability" value={stability} trend={stability === null || stability === undefined ? null : (stability >= 90 ? "up" : "warn")} />
      <Kpi label="Live Issues" value={liveIssues} trend={liveIssues === null || liveIssues === undefined ? null : (liveIssues > 0 ? "warn" : "up")} />
      <Kpi label="Events" value={totalEvents} trend={totalEvents > 0 ? (trendDirection === "worsening" ? "warn" : "flat") : null} />
    </div>
  );
}
