"""
Application entry point.
"""
import os
import click
from dotenv import load_dotenv
load_dotenv()

from flask import Flask, render_template, request, session, flash, redirect, url_for

from config import Config
from models import db
from routes.main import main_bp
from routes.auth import auth_bp
from routes.admin import admin_bp
from routes.teacher import teacher_bp
from routes.student import student_bp

def create_app(config_class=Config):
    app = Flask(__name__)
    app.config.from_object(config_class)

    os.makedirs(app.instance_path, exist_ok=True)

    if not app.config.get("SQLALCHEMY_DATABASE_URI"):
        app.config["SQLALCHEMY_DATABASE_URI"] = (
            f"sqlite:///{os.path.join(app.instance_path, 'app.db')}"
        )

    db.init_app(app)

    # Register blueprints
    app.register_blueprint(main_bp)
    app.register_blueprint(auth_bp)
    app.register_blueprint(admin_bp)
    app.register_blueprint(teacher_bp)
    app.register_blueprint(student_bp)

    # Make csrf_token available in all templates
    from utils.security import generate_csrf_token
    app.jinja_env.globals['csrf_token'] = generate_csrf_token

    # ---- Global CSRF Protection ----
    @app.before_request
    def csrf_protect():
        # Skip CSRF if we are in testing mode
        if request.method == "POST" and not app.config.get('TESTING'):
            token = session.get('_csrf_token')
            form_token = request.form.get('_csrf_token')
            if not token or token != form_token:
                flash('CSRF token missing or invalid.', 'danger')
                return redirect(request.url)

    # ---- Error handlers ----
    @app.errorhandler(404)
    def not_found_error(error):
        return render_template("errors/404.html"), 404

    @app.errorhandler(500)
    def internal_error(error):
        try:
            db.session.rollback()
        except Exception:
            pass
        return render_template("errors/500.html"), 500

    # ---- CLI Commands ----
    @app.cli.command("init-db")
    def init_db_command():
        db.create_all()
        click.echo("Initialized the database.")

    @app.cli.command("seed-db")
    def seed_db_command():
        from scripts.seed_db import seed_data
        seed_data()
        click.echo("Database seeded successfully.")

    return app

if __name__ == "__main__":
    app = create_app()
    app.run(debug=app.config["DEBUG"])