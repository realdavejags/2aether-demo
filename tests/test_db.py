from core.db.issues import create_issue, get_all_issues

def test_create_issue():
    issue_id = create_issue("Test Issue", "Testing DB", 0.5)

    assert issue_id is not None

    issues = get_all_issues()
    assert len(issues) > 0

    print("✅ DB test passed")