import os
from flask import Flask
from .db import init_db, close_db


def create_app(test_config=None):
    app = Flask(__name__, instance_relative_config=True)
    app.config.from_mapping(
        SECRET_KEY=os.environ.get("SCRIBLET_SECRET", "dev-secret-change-me"),
        DATABASE=os.path.join(app.instance_path, "scriblet.sqlite"),
    )
    if test_config:
        app.config.update(test_config)

    try:
        os.makedirs(app.instance_path, exist_ok=True)
    except OSError:
        pass

    app.teardown_appcontext(close_db)
    init_db(app)

    from . import routes
    app.register_blueprint(routes.bp)
    return app
