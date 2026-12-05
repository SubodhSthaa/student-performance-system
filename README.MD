# Student Academic Performance Prediction and Early Warning System

**BCA 6th Semester Project II**  
**Affiliated to Tribhuvan University (TU), Nepal**

## 📌 Project Overview
This web-based system is designed to assist teachers and administrators in identifying students who are at risk of failing. It stores student academic information, uses Machine Learning to predict PASS/FAIL outcomes, and categorizes students into LOW, MEDIUM, and HIGH risk levels.

## 🚀 Technology Stack
* **Backend:** Python 3.11+, Flask
* **Database:** SQLite (via Flask-SQLAlchemy ORM)
* **Machine Learning:** Scikit-Learn, Pandas, NumPy, Joblib
* **Frontend:** HTML5, CSS3, JavaScript, Bootstrap 5, Chart.js
* **Testing:** Pytest

## 🧠 Machine Learning Pipeline
The system experiments with four algorithms: Logistic Regression, Decision Tree, Random Forest, and K-Nearest Neighbors. 
After 5-Fold Stratified Cross-Validation, **Random Forest** was selected as the final model due to its high F1-Score on the minority (FAIL) class. The model is saved as a `.joblib` pipeline (including the preprocessing scaler) to prevent data leakage.

## 🛠️ Local Setup Instructions

**1. Clone the repository:**
```bash
git clone https://github.com/your-username/student-performance-system.git
cd student-performance-system