from core.db.database import get_connection


def create_issue(title, description, risk_score):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO issues (title, description, status, risk_score)
        VALUES (?, ?, 'open', ?)
    """, (title, description, risk_score))

    conn.commit()
    issue_id = cursor.lastrowid
    conn.close()

    return issue_id


def get_all_issues():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM issues")
    rows = cursor.fetchall()

    conn.close()
    return rows


def get_issue_by_id(issue_id):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM issues WHERE id = ?", (issue_id,))
    row = cursor.fetchone()

    conn.close()

    if not row:
        return None

    return {
        "id": row[0],
        "title": row[1],
        "description": row[2],
        "status": row[3],
        "risk_score": row[4],
        "created_at": row[5],
    }


def mark_issue_resolved(issue_id):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        UPDATE issues
        SET status = 'resolved'
        WHERE id = ?
    """, (issue_id,))

    conn.commit()
    updated_rows = cursor.rowcount
    conn.close()

    return updated_rows > 0