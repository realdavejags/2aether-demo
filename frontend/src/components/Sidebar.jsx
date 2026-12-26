import { NavLink } from "react-router-dom";
import { IconDashboard, IconProjects, IconBug, IconRun, IconEvents, IconHealth, IconAlerts, IconSettings, IconX, IconChat } from "./Icons.jsx";

const items = [
  { to: "/", label: "Dashboard", Icon: IconDashboard },
  { to: "/projects", label: "Projects", Icon: IconProjects },
  { to: "/bug-reports", label: "Bug Reports", Icon: IconBug },
  { to: "/events", label: "Events", Icon: IconEvents },
  { to: "/health", label: "Health Scores", Icon: IconHealth },
  { to: "/alerts", label: "Alerts", Icon: IconAlerts },
  { to: "/chat", label: "AI Chat", Icon: IconChat },
  { to: "/settings", label: "Settings", Icon: IconSettings },
];

function Sidebar({ open, onClose, onRunAnalysis }) {
  return (
    <aside className={`sidebar ${open ? "open" : ""}`}>
      <div className="sidebar-head">
        <span className="sidebar-title">2Aether</span>
        <button className="sidebar-close" onClick={onClose} aria-label="Close menu"><IconX /></button>
      </div>
      <nav>
        {items.map(({ to, label, Icon }) => (
          <NavLink key={to} to={to} end={to === "/"} className={({ isActive }) => `nav-item ${isActive ? "active" : ""}`} onClick={onClose}>
            <Icon /> {label}
          </NavLink>
        ))}
        <div className="sidebar-sep" />
        <button className="nav-item" onClick={() => { onRunAnalysis(); onClose(); }}>
          <IconRun /> Run Analysis
        </button>
      </nav>
    </aside>
  );
}

export default Sidebar;
