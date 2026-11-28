# Student Performance Analysis Project

# 1. Import libraries
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import plotly.express as px

# 2. Load dataset
df = pd.read_csv("student_performance.csv")

# 3. Explore dataset
print(df.head())
print(df.info())
print(df.describe())
print("Missing Values:\n", df.isnull().sum())

# 4. Calculate total and average marks
subjects = ["math score", "reading score", "writing score"]

df["Total"] = df[subjects].sum(axis=1)
df["Average"] = df[subjects].mean(axis=1)
df["Percentage"] = df["Total"] / 300 * 100

# 5. NumPy analysis
marks = df["Average"].to_numpy()

print("\nMean:", np.mean(marks))
print("Median:", np.median(marks))
print("Standard Deviation:", np.std(marks))

# 6. Top 5 students
print("\nTop 5 Students:")
print(df.nlargest(5, "Percentage")[["Total", "Percentage"]])

# 7. Subject-wise average
print("\nSubject Averages:")
print(df[subjects].mean())

# 8. Gender-wise analysis
print("\nGender Analysis:")
print(df.groupby("gender")[subjects].mean())

# 9. Matplotlib - Subject average chart
df[subjects].mean().plot(kind="bar", title="Subject Average Marks")
plt.ylabel("Average Marks")
plt.tight_layout()
plt.show()

# 10. Seaborn - Correlation heatmap
sns.heatmap(df[subjects].corr(), annot=True, cmap="coolwarm")
plt.title("Student Marks Correlation")
plt.tight_layout()
plt.show()

# 11. Plotly - Interactive chart
fig = px.scatter(
    df,
    x="math score",
    y="reading score",
    color="gender",
    title="Math vs Reading Performance"
)
fig.show()

# 12. Save analyzed dataset
df.to_csv("Student_Analysis_Result.csv", index=False)

print("\nProject Completed Successfully!")