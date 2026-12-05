# Student Academic Performance Prediction and Early Warning System

**BCA 6th Semester Project II**\
**Affiliated to Tribhuvan University (TU), Nepal**

![Python](https://img.shields.io/badge/Python-3.12-blue)
![Flask](https://img.shields.io/badge/Framework-Flask-green)
![Scikit-Learn](https://img.shields.io/badge/ML-Scikit--Learn-orange)
![SQLite](https://img.shields.io/badge/Database-SQLite-lightgrey)

## Abstract

This project addresses the critical need for early academic intervention
in educational institutions. Traditional systems are passive databases
that only store marks. By the time a teacher realizes a student is
failing, it is often too late for effective intervention.

This system is an active, machine-learning-powered web application that
predicts a student's final outcome (**PASS/FAIL**) based on attendance,
internal marks, quiz scores, and previous academic performance. It uses
a **Random Forest Classifier** to categorize students into **LOW**,
**MEDIUM**, and **HIGH** risk levels, empowering teachers and
administrators to provide targeted support to at-risk students.

## Key Features

-   **Role-Based Access Control:** Secure login for Admins, Teachers,
    and Students.
-   **Student Management:** Full CRUD (Create, Read, Update, Delete)
    capabilities for student profiles.
-   **Academic Records:** Management of continuous assessment data,
    including attendance, internal marks, and quizzes.
-   **Machine Learning Integration:** Real-time PASS/FAIL prediction
    with probability scores.
-   **Early Warning Dashboard:** Visual analytics using Chart.js to show
    the distribution of student risk levels.
-   **Performance Trends:** Interactive line charts that allow students
    to visualize their academic progress.
-   **Reports and CSV Export:** Teachers can generate class-wide reports
    and export data to Excel/CSV.
-   **Audit Trail:** Complete prediction history log.

## Technology Stack

-   **Backend:** Python 3.12, Flask (Application Factory Pattern,
    Blueprints)
-   **Database:** SQLite, Flask-SQLAlchemy (ORM)
-   **Machine Learning:** Scikit-Learn, Pandas, NumPy, Joblib
-   **Frontend:** HTML5, CSS3, JavaScript, Bootstrap 5, Chart.js
-   **Security:** Werkzeug (PBKDF2 Password Hashing), custom CSRF
    protection
-   **Testing:** Pytest

## Machine Learning Pipeline

The system experiments with four algorithms using **5-Fold Stratified
Cross-Validation**:

1.  Logistic Regression
2.  Decision Tree
3.  **Random Forest (Selected Model)**
4.  K-Nearest Neighbors (KNN)

### Why Random Forest?

Due to class imbalance in the dataset (more PASS than FAIL), the models
were optimized using the **F1-score of the FAIL class**. Random Forest
provided the best balance of precision and recall, achieving an F1-score
of approximately **84%** on unseen test data.

### Preventing Data Leakage

Preprocessing steps, including imputation and scaling, are wrapped
inside a Scikit-Learn `Pipeline`. This helps prevent data leakage during
model evaluation. The model is serialized using `joblib` together with
its preprocessing steps, ensuring that the Flask application applies the
same transformations during inference.

## Dataset Information

### Development Phase

The public **UCI Student Performance Dataset** was used to develop and
validate the machine-learning pipeline.

> **Important:** This dataset does not represent TU/BCA students. A
> conversion script (`scripts/convert_uci_dataset.py`) maps the UCI
> dataset into the application's canonical 9-column format.

### Production Phase

The application is designed to collect live data from the SQLite
database as teachers enter actual academic records.

## Installation and Setup

### 1. Clone the Repository

``` bash
git clone https://github.com/your-username/student-performance-system.git
cd student-performance-system
```

### 2. Create and Activate a Virtual Environment

**Windows (PowerShell):**

``` powershell
python -m venv venv
venv\Scripts\Activate.ps1
```

**macOS/Linux:**

``` bash
python3 -m venv venv
source venv/bin/activate
```

### 3. Install Dependencies

``` bash
pip install -r requirements.txt
```

### 4. Configure Environment Variables

Copy the example environment file:

``` bash
cp .env.example .env
```

Generate a secure `SECRET_KEY` and add it to the `.env` file:

``` bash
python -c "import secrets; print(secrets.token_hex(32))"
```

### 5. Initialize the Database and Seed Data

**Windows (PowerShell):**

``` powershell
$env:FLASK_APP = "app.py"
flask init-db
flask seed-db
```

### 6. Train and Evaluate the Machine-Learning Model

This step is optional if a trained model is already available. To
retrain the model from scratch:

``` bash
python scripts/convert_uci_dataset.py
python ml/train.py
python ml/evaluate.py
```

### 7. Run the Application

``` bash
python app.py
```

Open your browser and navigate to:

``` text
http://127.0.0.1:5000
```

## Default Login Credentials

  Role      Username     Password
  --------- ------------ --------------
  Admin     `admin`      `admin123`
  Teacher   `teacher1`   `teacher123`
  Student   `student1`   `student123`

> **Security note:** These are development credentials. Change the
> default passwords before deploying the application or using real
> student data.

## Project Structure

``` text
student-performance-system/
├── app.py                  # Application factory and entry point
├── config.py               # Configuration classes
├── requirements.txt        # Python dependencies
├── .env.example            # Environment variable template
├── models/                 # SQLAlchemy database models
├── routes/                 # Flask Blueprints (auth, admin, teacher, student)
├── services/               # Business logic and ML orchestration
├── ml/                     # Machine-learning pipeline (train, evaluate, predict)
├── utils/                  # Security, validators, and decorators
├── templates/              # Jinja2 HTML templates
├── static/                 # CSS, JavaScript, and generated images
├── tests/                  # Pytest automated test suite
├── trained_models/         # Saved .joblib models and evaluation charts
└── docs/                   # Academic documentation (schema, risk definitions)
```

## Screenshots

Add screenshots of the application before submission.

  Screen               Screenshot
  -------------------- --------------------------
  Login Page           *Insert screenshot here*
  Teacher Dashboard    *Insert screenshot here*
  Student Management   *Insert screenshot here*
  Prediction Result    *Insert screenshot here*
  At-Risk Analytics    *Insert screenshot here*

## Running Tests

To verify the authentication, database, and machine-learning risk logic,
run:

``` bash
pytest -v
```

**Expected output:** `6 passed`

## Ethical Disclaimer

The machine-learning predictions generated by this system are
probabilistic estimates, not guarantees. The system is designed to
assist teachers in identifying students who may need academic support,
not to label or stigmatize students.

Predictions are based solely on historical academic data and do not
account for psychological, socioeconomic, or personal factors.
Therefore, predictions should be treated as decision-support information
and should not be used as the sole basis for academic decisions.

## Author

**Subodh Shrestha**\
BCA 6th Semester\
Southwestern State College
