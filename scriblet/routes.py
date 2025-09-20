from flask import Blueprint, render_template, request, redirect, url_for, abort
from slugify import slugify
import markdown as md
from .db import get_db
from .tags import parse_tags, set_tags, get_tags
from .export import export_markdown
from .search import search_notes

bp = Blueprint("notes", __name__)

_MD = md.Markdown(extensions=["fenced_code", "tables", "nl2br"])


def render_md(text):
    _MD.reset()
    return _MD.convert(text or "")


def _unique_slug(db, base, ignore_id=None):
    slug = base
    i = 2
    while True:
        row = db.execute("SELECT id FROM notes WHERE slug = ?", (slug,)).fetchone()
        if not row or (ignore_id and row["id"] == ignore_id):
            return slug
        slug = f"{base}-{i}"
        i += 1


@bp.route("/")
def index():
    db = get_db()
    tag = request.args.get("tag")
    if tag:
        rows = db.execute(
            "SELECT n.id, n.title, n.slug, n.updated_at FROM notes n "
            "JOIN note_tags nt ON nt.note_id = n.id "
            "JOIN tags t ON t.id = nt.tag_id "
            "WHERE t.name = ? ORDER BY n.updated_at DESC",
            (tag,),
        ).fetchall()
    else:
        rows = db.execute(
            "SELECT id, title, slug, updated_at FROM notes ORDER BY updated_at DESC"
        ).fetchall()
    all_tags = db.execute("SELECT name FROM tags ORDER BY name").fetchall()
    return render_template("index.html", notes=rows, all_tags=all_tags, current_tag=tag)


@bp.route("/n/<slug>")
def show(slug):
    db = get_db()
    note = db.execute("SELECT * FROM notes WHERE slug = ?", (slug,)).fetchone()
    if not note:
        abort(404)
    body_html = render_md(note["body"])
    tags = get_tags(note["id"])
    return render_template("show.html", note=note, body_html=body_html, tags=tags)


@bp.route("/n/<slug>/export")
def export(slug):
    db = get_db()
    note = db.execute("SELECT id FROM notes WHERE slug = ?", (slug,)).fetchone()
    if not note:
        abort(404)
    resp = export_markdown(note["id"])
    if resp is None:
        abort(404)
    return resp


@bp.route("/preview", methods=("POST",))
def preview():
    return render_md(request.form.get("body", ""))


@bp.route("/new", methods=("GET", "POST"))
def new():
    if request.method == "POST":
        title = request.form.get("title", "").strip()
        body = request.form.get("body", "")
        tags_raw = request.form.get("tags", "")
        if not title:
            return render_template("edit.html", error="title required", note=None)
        db = get_db()
        slug = _unique_slug(db, slugify(title) or "note")
        cur = db.execute(
            "INSERT INTO notes (title, slug, body) VALUES (?, ?, ?)",
            (title, slug, body),
        )
        db.commit()
        set_tags(cur.lastrowid, parse_tags(tags_raw))
        return redirect(url_for("notes.show", slug=slug))
    return render_template("edit.html", note=None)


@bp.route("/n/<slug>/edit", methods=("GET", "POST"))
def edit(slug):
    db = get_db()
    note = db.execute("SELECT * FROM notes WHERE slug = ?", (slug,)).fetchone()
    if not note:
        abort(404)
    if request.method == "POST":
        title = request.form.get("title", "").strip()
        body = request.form.get("body", "")
        tags_raw = request.form.get("tags", "")
        if not title:
            return render_template("edit.html", note=note, error="title required")
        new_slug = _unique_slug(db, slugify(title) or "note", ignore_id=note["id"])
        db.execute(
            "UPDATE notes SET title=?, slug=?, body=?, updated_at=datetime('now') WHERE id=?",
            (title, new_slug, body, note["id"]),
        )
        db.commit()
        set_tags(note["id"], parse_tags(tags_raw))
        return redirect(url_for("notes.show", slug=new_slug))
    existing = ", ".join(get_tags(note["id"]))
    return render_template("edit.html", note=note, tags_str=existing)


@bp.route("/n/<slug>/delete", methods=("POST",))
def delete(slug):
    db = get_db()
    note = db.execute("SELECT id FROM notes WHERE slug = ?", (slug,)).fetchone()
    if not note:
        abort(404)
    db.execute("DELETE FROM notes WHERE id = ?", (note["id"],))
    db.commit()
    return redirect(url_for("notes.index"))


@bp.route("/search")
def search():
    q = request.args.get("q", "")
    results = search_notes(q)
    return render_template("search.html", q=q, results=results)
