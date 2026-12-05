"""Business logic for managing students."""
from models import db, User, Student
from werkzeug.security import generate_password_hash

def create_student(form_data):
    """Creates a User and a Student profile simultaneously."""
    try:
        # 1. Create the User account
        user = User(
            username=form_data.get('username').strip(),
            password_hash=generate_password_hash(form_data.get('password')),
            role='student'
        )
        db.session.add(user)
        db.session.flush() # Flush to generate the user.id before committing

        # 2. Create the Student profile
        student = Student(
            user_id=user.id,
            name=form_data.get('name').strip(),
            email=form_data.get('email').strip(),
            program=form_data.get('program', 'BCA').strip(),
            semester=int(form_data.get('semester'))
        )
        db.session.add(student)
        
        # Commit both together
        db.session.commit()
        return True, "Student created successfully."
    except Exception as e:
        db.session.rollback()
        return False, f"Database error: {str(e)}"

def update_student(student_id, form_data):
    """Updates an existing student's profile and optionally their user info."""
    student = Student.query.get(student_id)
    if not student:
        return False, "Student not found."

    try:
        student.name = form_data.get('name').strip()
        student.email = form_data.get('email').strip()
        student.program = form_data.get('program', 'BCA').strip()
        student.semester = int(form_data.get('semester'))

        # Update User credentials if they exist and username changed
        if student.user:
            new_username = form_data.get('username', '').strip()
            if new_username and new_username != student.user.username:
                student.user.username = new_username

            # Only update password if a new one was provided
            new_password = form_data.get('password', '')
            if new_password:
                student.user.password_hash = generate_password_hash(new_password)

        db.session.commit()
        return True, "Student updated successfully."
    except Exception as e:
        db.session.rollback()
        return False, f"Database error: {str(e)}"

def delete_student(student_id):
    """Deletes a student and their associated user account."""
    student = Student.query.get(student_id)
    if not student:
        return False, "Student not found."

    try:
        # Because of the relationship cascade we set up in Module 2,
        # deleting the user will delete the student profile, academic records, and predictions.
        user = student.user
        if user:
            db.session.delete(user)
        else:
            db.session.delete(student) # Edge case: student without a user account
        db.session.commit()
        return True, "Student deleted successfully."
    except Exception as e:
        db.session.rollback()
        return False, f"Database error: {str(e)}"