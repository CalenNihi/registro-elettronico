from flask import Blueprint, Flask, current_app, g, request
from flask_cors import CORS
from app.api.prova import bp as prova_bp
from main import init_db
from settings import Settings
from app.db import session as db_session
from uow import UnitOfWork

api_bp = Blueprint("api", __name__, url_prefix="/bio/api")


def create_app():
    if not Settings.DATABASE_URL:
        raise RuntimeError("DATABASE_URL non impostata (controlla .env).")
    if not Settings.JWT_SECRET_KEY or len(Settings.JWT_SECRET_KEY) < 32:
        raise RuntimeError(
            "JWT_SECRET_KEY mancante o troppo corta (min. 32 caratteri)."
        )

    app = Flask(__name__)
    CORS(
        app,
        resources={r"/bio/api/.*": {"origins": ["http://localhost:4200"]}},
        expose_headers=["Content-Disposition"],
        allow_headers=["Content-Type", "Authorization"],
        methods=["GET", "POST", "PATCH", "PUT", "DELETE", "OPTIONS"],
    )

    init_db(Settings.DATABASE_URL, echo=Settings.SQL_ECHO)

    api_bp.register_blueprint(prova_bp, url_prefix="/prova")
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
