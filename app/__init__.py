from flask import Flask
from app.views.main import bp_main

def create_app():
    app = Flask(__name__)

    app.register_blueprint(bp_main)

    return app