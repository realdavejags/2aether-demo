from fastapi import APIRouter
from pydantic import BaseModel
from typing import Optional

from core.db.issues import (
    create_issue,
    get_all_issues,
    get_issue_by_id,
    mark_issue_resolved,
)

router = APIRouter()


def _row_to_dict(row):
    return {
        "id": row[0],
        "title": row[1],
        "description": row[2],
        "status": row[3],
        "risk_score": row[4],
        "created_at": row[5],
    }


@router.get("/issues")
def list_issues():
    rows = get_all_issues()
    return {"total_issues": len(rows), "issues": [_row_to_dict(r) for r in rows]}


@router.get("/issues/{issue_id}")
def read_issue(issue_id: int):
    issue = get_issue_by_id(issue_id)
    if issue is None:
        return {"detail": "Issue not found"}
    return issue


@router.patch("/issues/{issue_id}/resolve")
def resolve_issue(issue_id: int):
    updated = mark_issue_resolved(issue_id)
    if not updated:
        return {"detail": "Issue not found", "resolved": False}
    return {"status": "resolved", "resolved": True, "issue": get_issue_by_id(issue_id)}
