from .db import get_db


def search_notes(query):
    if not query or not query.strip():
        return []
    q = f"%{query.strip()}%"
    db = get_db()
    rows = db.execute(
        "SELECT id, title, slug, updated_at FROM notes "
        "WHERE title LIKE ? OR body LIKE ? "
        "ORDER BY updated_at DESC",
        (q, q),
    ).fetchall()
    return rows
