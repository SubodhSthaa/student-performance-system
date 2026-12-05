from flask import Blueprint, render_template, session, flash, redirect, url_for
from utils.decorators import role_required
from models import Student, AcademicRecord, Prediction

student_bp = Blueprint('student', __name__, url_prefix='/student')

@student_bp.route('/dashboard')
@role_required('student')
def dashboard():
    # 1. Get the logged-in user's ID from the session
    user_id = session.get('user_id')
    
    # 2. Find the Student profile linked to this user
    student = Student.query.filter_by(user_id=user_id).first()
    
    # If no student profile exists (e.g., data issue), log them out safely
    if not student:
        flash('Student profile not found. Please contact administration.', 'danger')
        return redirect(url_for('auth.logout'))

    # 3. Fetch the latest prediction for this student
    latest_prediction = Prediction.query.filter_by(student_id=student.id)\
        .order_by(Prediction.prediction_date.desc()).first()

    # 4. Fetch all academic records (ordered from oldest to newest for the chart)
    records_ascending = AcademicRecord.query.filter_by(student_id=student.id)\
        .order_by(AcademicRecord.created_at.asc()).all()

    # 5. Prepare data for the Chart.js trend chart
    chart_dates = [r.created_at.strftime('%Y-%m-%d') for r in records_ascending]
    chart_internal_marks = [r.internal_marks for r in records_ascending]
    chart_attendance = [r.attendance for r in records_ascending]

    # 6. Prepare records for the table (newest first)
    # We wrap reversed() in list() so Jinja can count the length
    records_descending = list(reversed(records_ascending))

    return render_template(
        'student/dashboard.html', 
        student=student, 
        latest_prediction=latest_prediction,
        records=records_descending,
        chart_dates=chart_dates,
        chart_internal_marks=chart_internal_marks,
        chart_attendance=chart_attendance
    )