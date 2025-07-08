from flask import Blueprint, render_template, request, redirect, url_for, abort
from .db import get_db

bp = Blueprint("notes", __name__)


@bp.route("/")
def index():
    db = get_db()
    rows = db.execute(
        "SELECT id, title, slug, updated_at FROM notes ORDER BY updated_at DESC"
    ).fetchall()
    return render_template("index.html", notes=rows)
