from datetime import datetime
from models import db

class AcademicRecord(db.Model):
    __tablename__ = 'academic_records'

    id = db.Column(db.Integer, primary_key=True)
    student_id = db.Column(db.Integer, db.ForeignKey('students.id'), nullable=False)
    
    # Input features for ML (using float to allow decimals like 85.5)
    attendance = db.Column(db.Float, nullable=False)
    internal_marks = db.Column(db.Float, nullable=False)
    assignment_marks = db.Column(db.Float, nullable=False)
    quiz_marks = db.Column(db.Float, nullable=False)
    previous_gpa = db.Column(db.Float, nullable=False)
    study_hours = db.Column(db.Float, nullable=False)
    previous_result = db.Column(db.String(10), nullable=False) # 'PASS' or 'FAIL'
    assignment_completion = db.Column(db.Float, nullable=False) # Percentage 0-100
    
    # Target variable (known after exams, used for retraining later)
    final_result = db.Column(db.String(10), nullable=True) # 'PASS', 'FAIL', or NULL if ongoing
    
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    def __repr__(self):
        return f"<AcademicRecord Student:{self.student_id} Att:{self.attendance}%>"