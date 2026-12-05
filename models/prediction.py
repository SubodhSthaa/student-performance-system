from datetime import datetime
from models import db

class Prediction(db.Model):
    __tablename__ = 'predictions'

    id = db.Column(db.Integer, primary_key=True)
    student_id = db.Column(db.Integer, db.ForeignKey('students.id'), nullable=False)
    
    prediction = db.Column(db.String(10), nullable=False) # 'PASS' or 'FAIL'
    risk_level = db.Column(db.String(20), nullable=False) # 'LOW', 'MEDIUM', 'HIGH'
    model_name = db.Column(db.String(50), nullable=False) # e.g., 'RandomForest'
    prediction_probability = db.Column(db.Float, nullable=True) # e.g., 0.85
    
    prediction_date = db.Column(db.DateTime, default=datetime.utcnow)

    def __repr__(self):
        return f"<Prediction Student:{self.student_id} Result:{self.prediction} Risk:{self.risk_level}>"