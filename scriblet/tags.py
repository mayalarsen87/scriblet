from .db import get_db


def parse_tags(raw):
    if not raw:
        return []
    seen = []
    parts = [p.strip().lower() for p in raw.replace(",", " ").split()]
    for p in parts:
        if p and p not in seen:
            seen.append(p)
    return seen


def set_tags(note_id, tag_names):
    db = get_db()
    db.execute("DELETE FROM note_tags WHERE note_id = ?", (note_id,))
    for name in tag_names:
        row = db.execute("SELECT id FROM tags WHERE name = ?", (name,)).fetchone()
        if row:
            tag_id = row["id"]
        else:
            cur = db.execute("INSERT INTO tags (name) VALUES (?)", (name,))
            tag_id = cur.lastrowid
        db.execute(
            "INSERT OR IGNORE INTO note_tags (note_id, tag_id) VALUES (?, ?)",
            (note_id, tag_id),
        )
    db.commit()


def get_tags(note_id):
    db = get_db()
    rows = db.execute(
        "SELECT t.name FROM tags t JOIN note_tags nt ON nt.tag_id = t.id "
        "WHERE nt.note_id = ? ORDER BY t.name",
        (note_id,),
    ).fetchall()
    return [r["name"] for r in rows]
