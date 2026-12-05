"""Orchestrates the prediction process."""
from models import db, AcademicRecord, Prediction
from ml.predict import predict_one
from services.risk_service import calculate_risk

def generate_prediction(student_id):
    # 1. Get the most recent academic record for the student
    latest_record = AcademicRecord.query.filter_by(student_id=student_id)\
        .order_by(AcademicRecord.created_at.desc()).first()
    
    if not latest_record:
        return False, "No academic records found for this student. Cannot predict.", None

    # 2. Format features for the ML model
    features = {
        'attendance': latest_record.attendance,
        'internal_marks': latest_record.internal_marks,
        'assignment_marks': latest_record.assignment_marks,
        'quiz_marks': latest_record.quiz_marks,
        'previous_gpa': latest_record.previous_gpa,
        'study_hours': latest_record.study_hours,
        'previous_result': latest_record.previous_result,
        'assignment_completion': latest_record.assignment_completion
    }

    try:
        # 3. Get prediction from ML model
        predicted_result, prob_pass = predict_one(features)
        
        # 4. Calculate Risk Level
        risk_level = calculate_risk(prob_pass)
        
        # 5. Save to Database
        new_prediction = Prediction(
            student_id=student_id,
            prediction=predicted_result,
            risk_level=risk_level,
            model_name="RandomForest",
            prediction_probability=round(prob_pass, 4)
        )
        db.session.add(new_prediction)
        db.session.commit()
        
        return True, "Prediction generated successfully.", new_prediction
        
    except Exception as e:
        db.session.rollback()
        return False, f"Prediction Error: {str(e)}", None