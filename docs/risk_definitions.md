# Early Warning Risk Definitions

The Machine Learning model outputs a **probability of passing** the final exam. 
To make this actionable for teachers, we map this probability to three risk categories:

| Risk Level | Probability of Passing | Interpretation | Recommended Action |
| :--- | :--- | :--- | :--- |
| **LOW** | >= 75% | The student is highly likely to pass. | Maintain current performance. |
| **MEDIUM** | 40% - 74.9% | The student is borderline and could fail if not monitored. | Check in with the student, review recent assignments. |
| **HIGH** | < 40% | The student is at severe risk of failing. | Immediate intervention required. Arrange remedial classes or counseling. |

## Important Disclaimer
These predictions are statistical estimates based on historical data (the UCI Student Performance dataset). They are **not guarantees** of future outcomes. The system is designed to assist teachers in identifying students who may need support, not to label or stigmatize students.