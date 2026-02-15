import pandas as pd
import matplotlib.pyplot as plt

data = pd.read_csv("data/student_data.csv")

print("Summary Statistics:\n")
print(data.describe())

print("\nCorrelation Matrix:\n")
print(data.corr())

plt.scatter(data["Study Hours"], data["Exam Score"])
plt.xlabel("Study Hours")
plt.ylabel("Exam Score")
plt.title("Study Hours vs Exam Score")
plt.show()
