"""
Central configuration for the Student Performance System.

All secrets are read from environment variables (loaded from .env by app.py).
Nothing sensitive is hardcoded here.
"""
import os


class Config:
    # Flask session signing key. MUST be set in .env in a real deployment.
    # The fallback value is only for convenience during first-run debugging.
    SECRET_KEY = os.environ.get("SECRET_KEY", "dev-only-insecure-key-change-me")

    # SQLAlchemy: don't emit a warning for every ORM operation
    SQLALCHEMY_TRACK_MODIFICATIONS = False

    # Debug mode (never leave True in production)
    DEBUG = os.environ.get("FLASK_DEBUG", "True").lower() == "true"