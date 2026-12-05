import csv
import io
from flask import Blueprint, render_template, request, flash, redirect, url_for, Response
from utils.decorators import role_required
from models import db, Student, AcademicRecord, Prediction
from services.record_service import create_record, update_record
from services.prediction_service import generate_prediction
from services.analytics_service import get_risk_distribution, get_class_summary
from utils.validators import validate_academic_record

teacher_bp = Blueprint('teacher', __name__, url_prefix='/teacher')

@teacher_bp.route('/dashboard')
@role_required(['teacher', 'admin'])
def dashboard():
    student_count = Student.query.count()
    risk_data = get_risk_distribution()
    return render_template('teacher/dashboard.html', 
                           student_count=student_count,
                           risk_data=risk_data)

@teacher_bp.route('/students')
@role_required(['teacher', 'admin'])
def students():
    all_students = Student.query.order_by(Student.semester, Student.name).all()
    return render_template('teacher/students.html', students=all_students)

@teacher_bp.route('/students/<int:student_id>/records')
@role_required(['teacher', 'admin'])
def student_records(student_id):
    student = Student.query.get_or_404(student_id)
    records = AcademicRecord.query.filter_by(student_id=student_id).order_by(AcademicRecord.created_at.desc()).all()
    latest_prediction = Prediction.query.filter_by(student_id=student_id)\
        .order_by(Prediction.prediction_date.desc()).first()
        
    return render_template('teacher/student_records.html', 
                           student=student, 
                           records=records, 
                           latest_prediction=latest_prediction)

@teacher_bp.route('/students/<int:student_id>/predict', methods=['POST'])
@role_required(['teacher', 'admin'])
def run_prediction(student_id):
    student = Student.query.get_or_404(student_id)
    success, message, pred = generate_prediction(student_id)
    
    if success:
        flash(f"Prediction generated: {pred.prediction} (Risk: {pred.risk_level})", 'success')
    else:
        flash(message, 'danger')
        
    return redirect(url_for('teacher.student_records', student_id=student_id))

@teacher_bp.route('/students/<int:student_id>/records/add', methods=['GET', 'POST'])
@role_required(['teacher', 'admin'])
def add_record(student_id):
    student = Student.query.get_or_404(student_id)
    
    if request.method == 'POST':
        errors = validate_academic_record(request.form)
        if errors:
            for error in errors:
                flash(error, 'danger')
            return render_template('teacher/record_form.html', student=student, form_data=request.form, action="Add")

        success, message = create_record(student_id, request.form)
        if success:
            flash(message, 'success')
            return redirect(url_for('teacher.student_records', student_id=student_id))
        else:
            flash(message, 'danger')

    return render_template('teacher/record_form.html', student=student, form_data={}, action="Add")

@teacher_bp.route('/records/edit/<int:record_id>', methods=['GET', 'POST'])
@role_required(['teacher', 'admin'])
def edit_record(record_id):
    record = AcademicRecord.query.get_or_404(record_id)
    student = record.student
    
    if request.method == 'POST':
        errors = validate_academic_record(request.form)
        if errors:
            for error in errors:
                flash(error, 'danger')
            return render_template('teacher/record_form.html', student=student, form_data=request.form, action="Edit", record=record)

        success, message = update_record(record_id, request.form)
        if success:
            flash(message, 'success')
            return redirect(url_for('teacher.student_records', student_id=student.id))
        else:
            flash(message, 'danger')

    form_data = {
        'attendance': record.attendance,
        'internal_marks': record.internal_marks,
        'assignment_marks': record.assignment_marks,
        'quiz_marks': record.quiz_marks,
        'previous_gpa': record.previous_gpa,
        'study_hours': record.study_hours,
        'previous_result': record.previous_result,
        'assignment_completion': record.assignment_completion,
        'final_result': record.final_result
    }
    return render_template('teacher/record_form.html', student=student, form_data=form_data, action="Edit", record=record)

@teacher_bp.route('/at-risk')
@role_required(['teacher', 'admin'])
def at_risk():
    subq = db.session.query(
        Prediction.student_id, 
        db.func.max(Prediction.prediction_date).label('max_date')
    ).group_by(Prediction.student_id).subquery()

    latest_predictions = db.session.query(Prediction).join(
        subq, 
        db.and_(
            Prediction.student_id == subq.c.student_id,
            Prediction.prediction_date == subq.c.max_date
        )
    ).filter(Prediction.risk_level == 'HIGH').all()

    return render_template('teacher/at_risk.html', predictions=latest_predictions)

@teacher_bp.route('/reports')
@role_required(['teacher', 'admin'])
def reports():
    summary = get_class_summary()
    risk_data = get_risk_distribution()
    all_students = Student.query.order_by(Student.name).all()
    
    student_data = []
    for s in all_students:
        latest_pred = Prediction.query.filter_by(student_id=s.id)\
            .order_by(Prediction.prediction_date.desc()).first()
        student_data.append({'student': s, 'prediction': latest_pred})

    return render_template('teacher/reports.html', 
                           summary=summary, 
                           risk_data=risk_data, 
                           student_data=student_data)

@teacher_bp.route('/reports/export')
@role_required(['teacher', 'admin'])
def export_csv():
    all_students = Student.query.order_by(Student.name).all()
    output = io.StringIO()
    writer = csv.writer(output)
    
    writer.writerow(['Student ID', 'Name', 'Email', 'Semester', 'Latest Prediction', 'Risk Level', 'Probability of Pass'])
    
    for s in all_students:
        latest_pred = Prediction.query.filter_by(student_id=s.id)\
            .order_by(Prediction.prediction_date.desc()).first()
            
        pred_str = latest_pred.prediction if latest_pred else "No Prediction"
        risk_str = latest_pred.risk_level if latest_pred else "N/A"
        prob_str = f"{latest_pred.prediction_probability * 100:.2f}%" if latest_pred else "N/A"
        
        writer.writerow([s.id, s.name, s.email, s.semester, pred_str, risk_str, prob_str])
    
    output.seek(0)
    return Response(
        output.getvalue(),
        mimetype="text/csv",
        headers={"Content-Disposition": "attachment; filename=class_report.csv"}
    )

# --- NEW ROUTE FOR MODULE 14 ---

@teacher_bp.route('/predictions/history')
@role_required(['teacher', 'admin'])
def prediction_history():
    # Fetch all predictions, newest first
    predictions = Prediction.query.order_by(Prediction.prediction_date.desc()).all()
    return render_template('teacher/prediction_history.html', predictions=predictions)