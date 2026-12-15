Python
# 1. Overall descriptive statistics
print("--- Descriptive Statistics ---")
display(df.describe().round(2))

# 2. Group-by aggregation across tracks
track_summary = (
    df.groupby("track")
    .agg(
        student_count=("student_id", "count"),
        avg_study_hours=("study_hours_weekly", "mean"),
        median_score=("final_score", "median"),
        avg_projects=("projects_completed", "mean"),
    )
    .round(2)
)

print("\n--- Performance by Track ---")
display(track_summary)

# 3. Correlation matrix for numeric variables
numeric_cols = [
    "study_hours_weekly",
    "projects_completed",
    "attendance_pct",
    "final_score",
]
corr_matrix = df[numeric_cols].corr().round(2)
print("\n--- Correlation Matrix ---")
display(corr_matrix)
Exercis