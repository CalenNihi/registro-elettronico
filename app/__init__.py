from flask import Blueprint, Flask, current_app, g, request
from app.api.prova import bp as prova_bp
from app.api.student import bp as student_bp

from app.infrastructure.db import session as db_session
from app.infrastructure.db.settings import Settings
from app.infrastructure.db.uow import UnitOfWork
from app.infrastructure.db.session import init_db

api_bp = Blueprint("api", __name__, url_prefix="/re/api")


def create_app():
    if not Settings.DATABASE_URL:
        raise RuntimeError("DATABASE_URL non impostata (controlla .env).")

    app = Flask(__name__)

    init_db(Settings.DATABASE_URL, echo=Settings.SQL_ECHO)

    api_bp.register_blueprint(prova_bp, url_prefix="/prova")
    api_bp.register_blueprint(student_bp, url_prefix="/student")

    app.register_blueprint(api_bp)

    session = db_session.SessionFactory()

    @app.before_request
    def open_session():
        g.db = db_session.SessionFactory()
        g.uow = UnitOfWork(g.db)

    @app.teardown_request
    def close_session(exception=None):
        db = g.pop("db", None)
        if db is not None:
            try:
                if exception is not None:
                    db.rollback()
            finally:
                db.close()

    # register_error_handlers(app)
    return app
