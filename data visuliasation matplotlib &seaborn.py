fig, axes = plt.subplots(1, 3, figsize=(18, 5))

# Plot 1: Distribution of Final Scores (Histogram + KDE)
sns.histplot(
    df["final_score"], bins=15, kde=True, color="#0f766e", ax=axes[0]
)
axes[0].axvline(
    df["final_score"].mean(),
    color="#dc2626",
    linestyle="--",
    label=f"Mean: {df['final_score'].mean():.1f}",
)
axes[0].set_title("Distribution of Final Scores")
axes[0].set_xlabel("Final Score")
axes[0].legend()

# Plot 2: Study Hours vs. Final Score by Track (Regression Scatter)
sns.scatterplot(
    data=df,
    x="study_hours_weekly",
    y="final_score",
    hue="track",
    palette="viridis",
    alpha=0.8,
    ax=axes[1],
)
axes[1].set_title("Study Hours vs. Final Score")
axes[1].set_xlabel("Weekly Study Hours")
axes[1].set_ylabel("Final Score")

# Plot 3: Score Comparison Across Tracks (Boxplot)
sns.boxplot(
    data=df, x="track", y="final_score", palette="Set2", ax=axes[2]
)
axes[2].set_title("Score Distribution by Track")
axes[2].set_xlabel("Learning Track")
axes[2].set_ylabel("Final Score")
axes[2].tick_params(axis="x", rotation=15)

plt.tight_layout()
plt.show()