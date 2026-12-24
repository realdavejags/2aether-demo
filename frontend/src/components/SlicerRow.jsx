const NONE = "__all__";

function SlicerRow({ filters, onChange, testNames }) {
  const set = (key) => (e) => onChange({ ...filters, [key]: e.target.value });
  return (
    <div className="slicer-row">
      <select className="slicer" value={filters.dateRange} onChange={set("dateRange")} aria-label="Date range">
        <option value="all">Date Range: All time</option>
        <option value="30d">Last 30 days</option>
        <option value="7d">Last 7 days</option>
      </select>
      <select className="slicer" value={filters.severity} onChange={set("severity")} aria-label="Severity">
        <option value={NONE}>Severity: All</option>
        <option value="critical">Critical</option>
        <option value="high">High</option>
        <option value="medium">Medium</option>
        <option value="low">Low</option>
      </select>
      <select className="slicer" value={filters.module} onChange={set("module")} aria-label="Module">
        <option value={NONE}>Module: All</option>
        {testNames.map((n) => <option key={n} value={n}>{n}</option>)}
      </select>
      <select className="slicer" value={filters.environment} onChange={set("environment")} aria-label="Environment">
        <option value={NONE}>Environment: All</option>
      </select>
    </div>
  );
}

export default SlicerRow;
export { NONE as SLICER_ALL };
