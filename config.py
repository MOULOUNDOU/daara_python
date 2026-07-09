import os


class BaseConfig:
    SECRET_KEY = os.getenv("SECRET_KEY", "daara-secret-key")

    SQLALCHEMY_TRACK_MODIFICATIONS = False


class DevelopmentConfig(BaseConfig):
    DEBUG = True

    SQLALCHEMY_DATABASE_URI ="postgresql+psycopg2://postgres:admin123@localhost:5432/daara"


class ProductionConfig(BaseConfig):
    DEBUG = False

    SQLALCHEMY_DATABASE_URI = os.getenv(
        "DATABASE_URL"
    )