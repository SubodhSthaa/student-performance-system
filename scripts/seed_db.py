from werkzeug.security import generate_password_hash
from models import db, User, Student, AcademicRecord, Prediction

def seed_data():
    # Optional: Clear existing data so re-seeding doesn't cause unique constraint errors
    db.drop_all()
    db.create_all()

    # 1. Create Users with REAL hashed passwords
    admin = User(username='admin', password_hash=generate_password_hash('admin123'), role='admin')
    teacher = User(username='teacher1', password_hash=generate_password_hash('teacher123'), role='teacher')
    student_user = User(username='student1', password_hash=generate_password_hash('student123'), role='student')
    
    db.session.add_all([admin, teacher, student_user])
    db.session.commit()

    # 2. Create Student Profile
    student = Student(
        user_id=student_user.id,
        name='Ram Bahadur',
        email='ram@example.com',
        program='BCA',
        semester=6
    )
    db.session.add(student)
    db.session.commit()

    # 3. Create Academic Record
    record = AcademicRecord(
        student_id=student.id,
        attendance=85.0,
        internal_marks=75.5,
        assignment_marks=80.0,
        quiz_marks=70.0,
        previous_gpa=3.2,
        study_hours=15.0,
        previous_result='PASS',
        assignment_completion=90.0,
        final_result='PASS'
    )
    db.session.add(record)

    # 4. Create Prediction
    pred = Prediction(
        student_id=student.id,
        prediction='PASS',
        risk_level='LOW',
        model_name='PlaceholderModel',
        prediction_probability=0.95
    )
    db.session.add(pred)
    
    db.session.commit()