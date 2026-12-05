"""Aggregates prediction and academic data for dashboards and reports."""
from models import db, Prediction, AcademicRecord, Student

def get_risk_distribution():
    """Finds the latest prediction for every student and counts risk levels."""
    subq = db.session.query(
        Prediction.student_id, 
        db.func.max(Prediction.prediction_date).label('max_date')
    ).group_by(Prediction.student_id).subquery()

    latest_preds = db.session.query(Prediction).join(
        subq, 
        db.and_(
            Prediction.student_id == subq.c.student_id,
            Prediction.prediction_date == subq.c.max_date
        )
    ).all()

    counts = {'LOW': 0, 'MEDIUM': 0, 'HIGH': 0, 'total_predicted': len(latest_preds)}

    for pred in latest_preds:
        if pred.risk_level in counts:
            counts[pred.risk_level] += 1

    return counts

def get_class_summary():
    """Calculates class-wide averages for the reports page."""
    # Get total students
    total_students = Student.query.count()
    
    # Calculate averages from academic records using SQLAlchemy func
    averages = db.session.query(
        db.func.avg(AcademicRecord.attendance).label('avg_attendance'),
        db.func.avg(AcademicRecord.internal_marks).label('avg_internal'),
        db.func.avg(AcademicRecord.previous_gpa).label('avg_gpa')
    ).first()

    return {
        'total_students': total_students,
        'avg_attendance': round(averages.avg_attendance, 2) if averages.avg_attendance else 0.0,
        'avg_internal': round(averages.avg_internal, 2) if averages.avg_internal else 0.0,
        'avg_gpa': round(averages.avg_gpa, 2) if averages.avg_gpa else 0.0
    }