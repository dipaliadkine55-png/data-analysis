import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import seaborn as sns

# Set visual style and random seed for reproducibility
sns.set_theme(style="whitegrid")
np.random.seed(42)

# 1. Create a realistic sample dataset (100 student records)
n = 100
df = pd.DataFrame({
    "student_id": range(1001, 1001 + n),
    "track": np.random.choice(
        ["Web Development", "Data Science", "AI Engineering"],
        size=n,
        p=[0.45, 0.35, 0.20],
    ),
    "study_hours_weekly": np.round(np.random.normal(14, 4, size=n), 1),
    "projects_completed": np.random.randint(1, 8, size=n),
    "attendance_pct": np.round(np.random.uniform(65, 100, size=n), 1),
})

# Simulate final exam score correlated with study hours and projects, plus noise
df["final_score"] = np.clip(
    40
    + (df["study_hours_weekly"] * 2.1)
    + (df["projects_completed"] * 2.5)
    + np.random.normal(0, 5, size=n),
    0,
    100,
).round(1)

# Inject a few missing values to practice cleaning
df.loc[[4, 19, 42], "study_hours_weekly"] = np.nan

# 2. Data Cleaning & Feature Engineering
print("Missing values before cleaning:\n", df.isnull().sum(), "\n")

# Impute missing study hours using track-specific medians
df["study_hours_weekly"] = df["study_hours_weekly"].fillna(
    df.groupby("track")["study_hours_weekly"].transform("median")
)

# Create a performance tier column
df["performance_tier"] = pd.cut(
    df["final_score"],
    bins=[0, 69.9, 84.9, 100],
    labels=["Needs Support", "Proficient", "Distinction"],
)

print("Cleaned Dataset Preview:")
display(df.head())