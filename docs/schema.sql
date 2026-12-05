-- Reference SQL Schema for Documentation (ER Diagram)
-- The app generates this automatically via SQLAlchemy.

CREATE TABLE users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    username VARCHAR(80) UNIQUE NOT NULL,
    password_hash VARCHAR(255) NOT NULL,
    role VARCHAR(20) NOT NULL,
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE students (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    user_id INTEGER UNIQUE,
    name VARCHAR(100) NOT NULL,
    email VARCHAR(120) UNIQUE NOT NULL,
    program VARCHAR(50) NOT NULL,
    semester INTEGER NOT NULL,
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (user_id) REFERENCES users (id) ON DELETE CASCADE
);

CREATE TABLE academic_records (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    student_id INTEGER NOT NULL,
    attendance FLOAT NOT NULL,
    internal_marks FLOAT NOT NULL,
    assignment_marks FLOAT NOT NULL,
    quiz_marks FLOAT NOT NULL,
    previous_gpa FLOAT NOT NULL,
    study_hours FLOAT NOT NULL,
    previous_result VARCHAR(10) NOT NULL,
    assignment_completion FLOAT NOT NULL,
    final_result VARCHAR(10),
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (student_id) REFERENCES students (id) ON DELETE CASCADE
);

CREATE TABLE predictions (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    student_id INTEGER NOT NULL,
    prediction VARCHAR(10) NOT NULL,
    risk_level VARCHAR(20) NOT NULL,
    model_name VARCHAR(50) NOT NULL,
    prediction_probability FLOAT,
    prediction_date DATETIME DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (student_id) REFERENCES students (id) ON DELETE CASCADE
);