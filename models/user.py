from datetime import datetime
from models import db

class User(db.Model):
    __tablename__ = 'users'

    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(80), unique=True, nullable=False, index=True)
    password_hash = db.Column(db.String(255), nullable=False)
    role = db.Column(db.String(20), nullable=False, default='student') # admin, teacher, student
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    # Relationship: A user might have a student profile (if role == 'student')
    # uselist=False means one-to-one relationship
    student_profile = db.relationship('Student', backref='user', uselist=False, cascade="all, delete-orphan")

    def __repr__(self):
        return f"<User {self.username} ({self.role})>"