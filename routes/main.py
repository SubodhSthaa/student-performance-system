from flask import Blueprint, jsonify, render_template, session, redirect, url_for

main_bp = Blueprint("main", __name__)

@main_bp.route("/")
def index():
    """Redirects users to their respective dashboards based on role."""
    if 'user_id' not in session:
        # Not logged in — show a landing page with a login button
        return render_template("main/index.html")
        
    role = session.get('role')
    if role == 'admin':
        return redirect(url_for('admin.dashboard'))
    elif role == 'teacher':
        return redirect(url_for('teacher.dashboard'))
    elif role == 'student':
        return redirect(url_for('student.dashboard'))
    
    return render_template("main/index.html")

@main_bp.route("/health")
def health():
    return jsonify(status="ok", service="student-performance-system")