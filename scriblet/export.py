from flask import Response
from .db import get_db
from .tags import get_tags


def export_markdown(note_id):
    db = get_db()
    note = db.execute("SELECT * FROM notes WHERE id = ?", (note_id,)).fetchone()
    if not note:
        return None
    tags = get_tags(note_id)
    lines = [f"# {note['title']}", ""]
    if tags:
        lines.append("tags: " + ", ".join(tags))
        lines.append("")
    lines.append(note["body"] or "")
    content = "\n".join(lines)
    return Response(
        content,
        mimetype="text/markdown",
        headers={
            "Content-Disposition": f"attachment; filename={note['slug']}.md"
        },
    )
