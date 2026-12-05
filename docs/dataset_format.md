# Canonical Dataset Format

This system expects a CSV file with exactly the following 9 columns.
The `final_result` is the target variable (what we are predicting).

| Column Name | Data Type | Description | Valid Range |
| :--- | :--- | :--- | :--- |
| `attendance` | Float | Attendance percentage | 0 to 100 |
| `internal_marks` | Float | Internal assessment marks | 0 to 100 |
| `assignment_marks` | Float | Assignment marks | 0 to 100 |
| `quiz_marks` | Float | Quiz marks | 0 to 100 |
| `previous_gpa` | Float | Previous GPA | 0.0 to 4.0 |
| `study_hours` | Float | Self-study hours per week | 0 to 168 |
| `previous_result` | String | Result of previous exam | 'PASS' or 'FAIL' |
| `assignment_completion` | Float | Assignment completion percentage | 0 to 100 |
| `final_result` | String | Final result (Target Variable) | 'PASS' or 'FAIL' |

## UCI Dataset Mapping (For Development)
The public UCI dataset (`student-mat.csv`) is mapped to this format using the following logic:
- `attendance`: `100 - (absences / max_absences * 100)`
- `internal_marks`: `((G1 + G2) / 2) * 5`
- `assignment_marks`: `G2 * 5`
- `quiz_marks`: `G1 * 5`
- `previous_gpa`: `4.0 - failures` (clipped 0-4)
- `study_hours`: mapped from `studytime` (1->2, 2->5, 3->10, 4->15)
- `previous_result`: 'PASS' if `failures == 0` else 'FAIL'
- `assignment_completion`: `(studytime * 20 - failures * 10)` (clipped 0-100)
- `final_result`: 'PASS' if `G3 >= 10` else 'FAIL'