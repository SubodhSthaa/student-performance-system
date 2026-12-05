"""
SQLAlchemy extension instance and model registry.
Importing the models here ensures `db.create_all()` finds them.
"""
from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()

# Import models so they are registered with SQLAlchemy
from models.user import User
from models.student import Student
from models.academic_record import AcademicRecord
from models.prediction import Prediction