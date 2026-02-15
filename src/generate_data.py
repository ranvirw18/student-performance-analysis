import numpy as np
import pandas as pd

np.random.seed(42)

students = 200

study_hours = np.random.normal(4, 1.5, students)
sleep_hours = np.random.normal(7, 1, students)
screen_time = np.random.normal(3, 1, students)
attendance = np.random.normal(80, 10, students)

exam_score = (study_hours * 10 +
              sleep_hours * 5 -
              screen_time * 3 +
              attendance * 0.5 +
              np.random.normal(0, 5, students))

data = pd.DataFrame({
    "Study Hours": study_hours,
    "Sleep Hours": sleep_hours,
    "Screen Time": screen_time,
    "Attendance": attendance,
    "Exam Score": exam_score
})

data.to_csv("data/student_data.csv", index=False)
