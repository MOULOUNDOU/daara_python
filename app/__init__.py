from flask import Flask

from config import DevelopmentConfig

from app.extension import db, migrate, csrf
from app.views.main import bp_main
from app.views.maitre import bp_maitres
from app.views.classe import bp_classes
from app.views.talibe import bp_talibes
from app.views.progression import bp_progressions


def create_app():
    app = Flask(__name__)

    app.config.from_object(DevelopmentConfig)

    db.init_app(app)
    migrate.init_app(app, db)
    csrf.init_app(app)

    app.register_blueprint(bp_main)
    app.register_blueprint(bp_maitres)
    app.register_blueprint(bp_classes)
    app.register_blueprint(bp_talibes)
    app.register_blueprint(bp_progressions)

    return app