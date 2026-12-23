import { useEffect, useState } from "react";
import { useParams, useNavigate } from "react-router-dom";

function IssuePage() {
  const { id } = useParams();
  const navigate = useNavigate();

  const [issue, setIssue] = useState(null);
  const [loading, setLoading] = useState(true);

  // 🔥 Fetch single issue
  const loadIssue = async () => {
    try {
      const res = await fetch(`${import.meta.env.VITE_API_URL || (import.meta.env.DEV ? "http://127.0.0.1:8000" : "")}/issues/${id}`);
      const data = await res.json();

      setIssue(data);
    } catch (err) {
      console.error("Failed to load issue:", err);
    } finally {
      setLoading(false);
    }
  };

  useEffect(() => {
    loadIssue();
  }, [id]);

  // 🔥 Mark as resolved
  const handleResolve = async () => {
    try {
      await fetch(`${import.meta.env.VITE_API_URL || (import.meta.env.DEV ? "http://127.0.0.1:8000" : "")}/issues/${id}/resolve`, {
        method: "PATCH",
      });

      // Reload updated issue
      await loadIssue();
    } catch (err) {
      console.error("Failed to resolve issue:", err);
    }
  };

  if (loading) {
    return <div className="card">Loading Issue...</div>;
  }

  if (!issue) {
    return <div className="card">Issue not found</div>;
  }

  return (
    <div className="card">

      {/* 🔙 BACK BUTTON */}
      <button onClick={() => navigate(-1)} style={{ marginBottom: "15px" }}>
        ← Back
      </button>

      <h2>🧠 Issue Details</h2>

      <div style={{ marginTop: "15px" }}>
        <strong>Title</strong>
        <p>{issue.title}</p>
      </div>

      <div style={{ marginTop: "15px" }}>
        <strong>Description</strong>
        <p>{issue.description || "No description provided"}</p>
      </div>

      <div style={{ marginTop: "15px" }}>
        <strong>Status</strong>
        <p>{issue.status}</p>
      </div>

      <div style={{ marginTop: "15px" }}>
        <strong>Risk Score</strong>
        <p>{issue.risk_score}</p>
      </div>

      <div style={{ marginTop: "15px" }}>
        <strong>Created At</strong>
        <p>{issue.created_at}</p>
      </div>

      {/* 🔥 RESOLVE BUTTON */}
      {issue.status !== "resolved" && (
        <button
          onClick={handleResolve}
          style={{
            marginTop: "20px",
            backgroundColor: "#4CAF50",
            color: "white",
            padding: "10px",
            borderRadius: "6px",
            border: "none",
            cursor: "pointer"
          }}
        >
          Mark as Resolved
        </button>
      )}

    </div>
  );
}

export default IssuePage;