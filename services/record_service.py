"""Business logic for managing academic records."""
from models import db, AcademicRecord

def _extract_data(form_data):
    """Helper to convert form strings to correct types."""
    final_result = form_data.get('final_result', '').strip()
    return {
        'attendance': float(form_data.get('attendance')),
        'internal_marks': float(form_data.get('internal_marks')),
        'assignment_marks': float(form_data.get('assignment_marks')),
        'quiz_marks': float(form_data.get('quiz_marks')),
        'previous_gpa': float(form_data.get('previous_gpa')),
        'study_hours': float(form_data.get('study_hours')),
        'previous_result': form_data.get('previous_result').strip(),
        'assignment_completion': float(form_data.get('assignment_completion')),
        'final_result': final_result if final_result else None
    }

def create_record(student_id, form_data):
    try:
        data = _extract_data(form_data)
        record = AcademicRecord(student_id=student_id, **data)
        db.session.add(record)
        db.session.commit()
        return True, "Academic record added successfully."
    except Exception as e:
        db.session.rollback()
        return False, f"Database error: {str(e)}"

def update_record(record_id, form_data):
    record = AcademicRecord.query.get(record_id)
    if not record:
        return False, "Record not found."
    
    try:
        data = _extract_data(form_data)
        for key, value in data.items():
            setattr(record, key, value)
        db.session.commit()
        return True, "Academic record updated successfully."
    except Exception as e:
        db.session.rollback()
        return False, f"Database error: {str(e)}"