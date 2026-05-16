import os

from flask import Flask

from app.config import Config
from app.routes import main_bp


def create_app() -> Flask:
    app = Flask(__name__)
    app.config.from_object(Config)

    os.makedirs(app.config["UPLOAD_FOLDER"], exist_ok=True)
    os.makedirs(app.config["RESULT_FOLDER"], exist_ok=True)
    os.makedirs(app.config["PLOT_FOLDER"], exist_ok=True)

    app.register_blueprint(main_bp)

    return app