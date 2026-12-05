"""
Seeds 4 test students with varying academic records to test the ML model.
Run this from the root directory: python scripts/seed_test_students.py
"""
import sys
import os

# Add the project root to sys.path so we can import from 'models' and 'app'
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from app import create_app
from models import db, User, Student, AcademicRecord
from werkzeug.security import generate_password_hash

def seed_test_data():
    app = create_app()
    with app.app_context():
        # The 4 scenarios: [Name, Att, Int, Asg, Qz, GPA, Hrs, Prev, Comp]
        
        students_data = [
            {
                "name": "Aarav Sharma",
                "email": "aarav@example.com",
                "username": "aarav",
                "attendance": 95.0,
                "internal_marks": 88.0,
                "assignment_marks": 92.0,
                "quiz_marks": 85.0,
                "previous_gpa": 3.8,
                "study_hours": 20.0,
                "previous_result": "PASS",
                "assignment_completion": 100.0,
                "expected": "PASS, LOW Risk (Model should be very confident)"
            },
            {
                "name": "Sita Thapa",
                "email": "sita@example.com",
                "username": "sita",
                "attendance": 65.0,
                "internal_marks": 45.0,
                "assignment_marks": 50.0,
                "quiz_marks": 40.0,
                "previous_gpa": 2.1,
                "study_hours": 5.0,
                "previous_result": "PASS",
                "assignment_completion": 60.0,
                "expected": "MEDIUM Risk (Probability to pass should be around 40-70%)"
            },
            {
                "name": "Hari Bahadur",
                "email": "hari@example.com",
                "username": "hari",
                "attendance": 40.0,
                "internal_marks": 25.0,
                "assignment_marks": 30.0,
                "quiz_marks": 20.0,
                "previous_gpa": 1.2,
                "study_hours": 2.0,
                "previous_result": "FAIL",
                "assignment_completion": 25.0,
                "expected": "FAIL, HIGH Risk (Probability to pass should be < 40%)"
            },
            {
                "name": "Bikash Yadav",
                "email": "bikash@example.com",
                "username": "bikash",
                "attendance": 10.0,
                "internal_marks": 5.0,
                "assignment_marks": 0.0,
                "quiz_marks": 0.0,
                "previous_gpa": 0.5,
                "study_hours": 0.0,
                "previous_result": "FAIL",
                "assignment_completion": 0.0,
                "expected": "FAIL, HIGH Risk (Extreme case)"
            }
        ]

        print("Seeding test students...")
        
        for data in students_data:
            # Check if user already exists to prevent duplicate errors
            if User.query.filter_by(username=data['username']).first():
                print(f"[-] Skipping {data['name']}: Username '{data['username']}' already exists.")
                continue

            # 1. Create User
            user = User(
                username=data['username'],
                password_hash=generate_password_hash('password123'),
                role='student'
            )
            db.session.add(user)
            db.session.flush()

            # 2. Create Student Profile
            student = Student(
                user_id=user.id,
                name=data['name'],
                email=data['email'],
                program='BCA',
                semester=6
            )
            db.session.add(student)
            db.session.flush()

            # 3. Create Academic Record
            record = AcademicRecord(
                student_id=student.id,
                attendance=data['attendance'],
                internal_marks=data['internal_marks'],
                assignment_marks=data['assignment_marks'],
                quiz_marks=data['quiz_marks'],
                previous_gpa=data['previous_gpa'],
                study_hours=data['study_hours'],
                previous_result=data['previous_result'],
                assignment_completion=data['assignment_completion'],
                final_result=None # Unknown until exams
            )
            db.session.add(record)
            
            print(f"[+] Added {data['name']} (Expected: {data['expected']})")

        db.session.commit()
        print("\n[+] Successfully seeded all test students. Password for all is: password123")

if __name__ == "__main__":
    seed_test_data()