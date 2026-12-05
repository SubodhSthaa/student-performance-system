from flask import Blueprint, render_template, session, request, flash, redirect, url_for
from werkzeug.security import generate_password_hash
from utils.decorators import role_required
from models import db, Student, User
from services.student_service import create_student, update_student, delete_student
from services.analytics_service import get_risk_distribution
from utils.validators import validate_student_data

admin_bp = Blueprint('admin', __name__, url_prefix='/admin')

@admin_bp.route('/dashboard')
@role_required('admin')
def dashboard():
    student_count = Student.query.count()
    user_count = User.query.count()
    risk_data = get_risk_distribution()
    return render_template('admin/dashboard.html', 
                           student_count=student_count, 
                           user_count=user_count,
                           risk_data=risk_data)

@admin_bp.route('/students')
@role_required('admin')
def students():
    all_students = Student.query.order_by(Student.semester, Student.name).all()
    return render_template('admin/students.html', students=all_students)

@admin_bp.route('/students/add', methods=['GET', 'POST'])
@role_required('admin')
def add_student():
    if request.method == 'POST':
        errors = validate_student_data(request.form, is_edit=False)
        if errors:
            for error in errors:
                flash(error, 'danger')
            return render_template('admin/student_form.html', form_data=request.form, action="Add")

        success, message = create_student(request.form)
        if success:
            flash(message, 'success')
            return redirect(url_for('admin.students'))
        else:
            flash(message, 'danger')

    return render_template('admin/student_form.html', form_data={}, action="Add")

@admin_bp.route('/students/edit/<int:student_id>', methods=['GET', 'POST'])
@role_required('admin')
def edit_student(student_id):
    student = Student.query.get_or_404(student_id)
    
    if request.method == 'POST':
        errors = validate_student_data(request.form, is_edit=True, current_student_id=student_id)
        if errors:
            for error in errors:
                flash(error, 'danger')
            return render_template('admin/student_form.html', form_data=request.form, action="Edit", student=student)

        success, message = update_student(student_id, request.form)
        if success:
            flash(message, 'success')
            return redirect(url_for('admin.students'))
        else:
            flash(message, 'danger')

    form_data = {
        'name': student.name,
        'email': student.email,
        'program': student.program,
        'semester': student.semester,
        'username': student.user.username if student.user else ''
    }
    return render_template('admin/student_form.html', form_data=form_data, action="Edit", student=student)

@admin_bp.route('/students/delete/<int:student_id>', methods=['POST'])
@role_required('admin')
def delete_student_route(student_id):
    success, message = delete_student(student_id)
    if success:
        flash(message, 'success')
    else:
        flash(message, 'danger')
    return redirect(url_for('admin.students'))

# --- NEW ROUTES FOR MODULE 14 ---

@admin_bp.route('/users')
@role_required('admin')
def users():
    # Fetch all users, ordered by role then username
    all_users = User.query.order_by(User.role, User.username).all()
    return render_template('admin/users.html', users=all_users)

@admin_bp.route('/users/reset-password/<int:user_id>', methods=['POST'])
@role_required('admin')
def reset_password(user_id):
    user = User.query.get_or_404(user_id)
    
    # Default password reset value
    default_password = "password123"
    
    try:
        user.password_hash = generate_password_hash(default_password)
        db.session.commit()
        flash(f"Password for '{user.username}' has been reset to: {default_password}", 'success')
    except Exception as e:
        db.session.rollback()
        flash(f"Error resetting password: {str(e)}", 'danger')
        
    return redirect(url_for('admin.users'))