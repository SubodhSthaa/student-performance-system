import pytest
from services.risk_service import calculate_risk
from services.prediction_service import generate_prediction
from models import db, Student, AcademicRecord, User

def test_risk_calculation():
    # Test our documented thresholds
    assert calculate_risk(0.85) == "LOW"
    assert calculate_risk(0.75) == "LOW"
    assert calculate_risk(0.60) == "MEDIUM"
    assert calculate_risk(0.40) == "MEDIUM"
    assert calculate_risk(0.39) == "HIGH"
    assert calculate_risk(0.10) == "HIGH"

def test_prediction_service_no_records(app):
    # Test that the service gracefully handles a student with no records
    with app.app_context():
        # Create a student without any AcademicRecords
        user = User(username='norecords', password_hash='x', role='student')
        db.session.add(user)
        db.session.flush()
        student = Student(user_id=user.id, name='No Records', email='nr@test.com', semester=1)
        db.session.add(student)
        db.session.commit()
        
        success, message, pred = generate_prediction(student.id)
        
        assert success is False
        assert "No academic records found" in message
        assert pred is None

def test_prediction_service_with_records(app):
    # Test a valid prediction
    with app.app_context():
        user = User(username='withrecords', password_hash='x', role='student')
        db.session.add(user)
        db.session.flush()
        student = Student(user_id=user.id, name='With Records', email='wr@test.com', semester=1)
        db.session.add(student)
        db.session.flush()
        
        # Add a strong academic record (should predict PASS/LOW)
        record = AcademicRecord(
            student_id=student.id,
            attendance=95.0, internal_marks=90.0, assignment_marks=90.0,
            quiz_marks=90.0, previous_gpa=3.8, study_hours=20.0,
            previous_result='PASS', assignment_completion=100.0
        )
        db.session.add(record)
        db.session.commit()

        success, message, pred = generate_prediction(student.id)
        
        assert success is True
        assert pred is not None
        assert pred.prediction == "PASS"
        assert pred.risk_level == "LOW"