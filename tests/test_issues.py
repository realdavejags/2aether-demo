from core.db.issues import create_issue, get_all_issues, mark_issue_resolved


def test_mark_issue_resolved():
    issue_id = create_issue("Resolve Test", "Testing resolve", 0.6)

    success = mark_issue_resolved(issue_id)
    assert success is True

    issues = get_all_issues()

    resolved_issue = None
    for issue in issues:
        if issue[0] == issue_id:
            resolved_issue = issue
            break

    assert resolved_issue is not None
    assert resolved_issue[3] == "resolved"