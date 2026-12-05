"""Form validation helpers."""
from models import User, Student

def validate_student_data(form_data, is_edit=False, current_student_id=None):
    """
    Validates the student creation/edit form.
    Returns a list of error strings. If empty, validation passed.
    """
    errors = []
    
    username = form_data.get('username', '').strip()
    email = form_data.get('email', '').strip()
    name = form_data.get('name', '').strip()
    semester = form_data.get('semester', '').strip()
    password = form_data.get('password', '')

    # Required fields
    if not name: errors.append("Name is required.")
    if not email: errors.append("Email is required.")
    if not semester: errors.append("Semester is required.")
    
    # Check semester is a number
    if semester:
        try:
            sem_int = int(semester)
            if sem_int < 1 or sem_int > 8:
                errors.append("Semester must be between 1 and 8.")
        except ValueError:
            errors.append("Semester must be a valid number.")

    # If creating a new student, username and password are required
    if not is_edit:
        if not username: errors.append("Username is required.")
        if not password: errors.append("Password is required.")
        if len(password) < 6: errors.append("Password must be at least 6 characters.")

    # Uniqueness checks (Database level)
    if username:
        user_exists = User.query.filter_by(username=username).first()
        if user_exists:
            # If editing, ensure the username belongs to THIS student
            if is_edit and current_student_id:
                student = Student.query.get(current_student_id)
                if student and student.user and student.user.id != user_exists.id:
                    errors.append("Username is already taken.")
            elif not is_edit:
                errors.append("Username is already taken.")

    if email:
        email_exists = Student.query.filter_by(email=email).first()
        if email_exists:
            if is_edit and email_exists.id != current_student_id:
                errors.append("Email is already registered to another student.")
            elif not is_edit:
                errors.append("Email is already registered to another student.")

    return errors

def validate_academic_record(form_data):
    """Validates the academic record entry form."""
    errors = []
    
    def get_float(field_name, label, min_val=0.0, max_val=100.0):
        val = form_data.get(field_name, '').strip()
        if not val:
            errors.append(f"{label} is required.")
            return None
        try:
            num = float(val)
            if num < min_val or num > max_val:
                errors.append(f"{label} must be between {min_val} and {max_val}.")
            return num
        except ValueError:
            errors.append(f"{label} must be a valid number.")
            return None

    # Validate inputs with sensible bounds
    get_float('attendance', 'Attendance', 0, 100)
    get_float('internal_marks', 'Internal Marks', 0, 100)
    get_float('assignment_marks', 'Assignment Marks', 0, 100)
    get_float('quiz_marks', 'Quiz Marks', 0, 100)
    get_float('previous_gpa', 'Previous GPA', 0.0, 4.0)
    get_float('study_hours', 'Study Hours', 0, 168) # Max hours in a week
    get_float('assignment_completion', 'Assignment Completion', 0, 100)

    previous_result = form_data.get('previous_result')
    if previous_result not in ['PASS', 'FAIL']:
        errors.append("Previous Result must be PASS or FAIL.")

    final_result = form_data.get('final_result')
    if final_result and final_result not in ['PASS', 'FAIL']:
        errors.append("Final Result must be PASS, FAIL, or left blank.")

    return errors