import os


class Settings:
    DATABASE_URL = os.environ.get("DATABASE_URL")
    SQL_ECHO = os.environ.get("SQL_ECHO", "0") == "1"
    ENV = os.environ.get("ENV", "dev")
