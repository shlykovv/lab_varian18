import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))


class Config:
    SECRET_KEY = os.getenv("SECRET_KEY", default="secret_key")

    UPLOAD_FOLDER = os.path.join(BASE_DIR, "static", "uploads")
    RESULT_FOLDER = os.path.join(BASE_DIR, "static", "results")
    PLOT_FOLDER = os.path.join(BASE_DIR, "static", "plots")

    ALLOWED_EXTENSIONS = {"png", "jpg", "jpeg", "webp"}