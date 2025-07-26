from flask import Blueprint, render_template, request, redirect, url_for, abort
from slugify import slugify
import markdown as md
from .db import get_db

bp = Blueprint("notes", __name__)

_MD = md.Markdown(extensions=["fenced_code", "tables", "nl2br"])


def render_md(text):
    _MD.reset()
    return _MD.convert(text or "")


def _unique_slug(db, base):
    slug = base
    i = 2
    while db.execute("SELECT 1 FROM notes WHERE slug = ?", (slug,)).fetchone():
        slug = f"{base}-{i}"
        i += 1
    return slug


@bp.route("/")
def index():
    db = get_db()
    rows = db.execute(
        "SELECT id, title, slug, updated_at FROM notes ORDER BY updated_at DESC"
    ).fetchall()
    return render_template("index.html", notes=rows)


@bp.route("/n/<slug>")
def show(slug):
    db = get_db()
    note = db.execute("SELECT * FROM notes WHERE slug = ?", (slug,)).fetchone()
    if not note:
        abort(404)
    body_html = render_md(note["body"])
    return render_template("show.html", note=note, body_html=body_html)


@bp.route("/new", methods=("GET", "POST"))
def new():
    if request.method == "POST":
        title = request.form.get("title", "").strip()
        body = request.form.get("body", "")
        if not title:
            return render_template("edit.html", error="title required", note=None)
        db = get_db()
        slug = _unique_slug(db, slugify(title) or "note")
        db.execute(
            "INSERT INTO notes (title, slug, body) VALUES (?, ?, ?)",
            (title, slug, body),
        )
        db.commit()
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
        if not title:
            return render_template("edit.html", note=note, error="title required")
        db.execute(
            "UPDATE notes SET title=?, body=?, updated_at=datetime('now') WHERE id=?",
            (title, body, note["id"]),
        )
        db.commit()
        return redirect(url_for("notes.show", slug=slug))
    return render_template("edit.html", note=note)


@bp.route("/n/<slug>/delete", methods=("POST",))
def delete(slug):
    db = get_db()
    note = db.execute("SELECT id FROM notes WHERE slug = ?", (slug,)).fetchone()
    if not note:
        abort(404)
    db.execute("DELETE FROM notes WHERE id = ?", (note["id"],))
    db.commit()
    return redirect(url_for("notes.index"))
