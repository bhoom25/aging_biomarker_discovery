import pandas as pd

df = pd.read_csv("results/top20_biomarkers_annotated.csv")

print(df.columns)
import pandas as pd

print("Libraries imported successfully!")

# Load annotated biomarkers
df = pd.read_csv("results/top20_biomarkers_annotated.csv")

print("Dataset loaded!")
print(df.shape)

# Create biomarker score
df["Score"] = df["Log2FC"].abs()

# Sort by score
df = df.sort_values(by="Score", ascending=False)

# Assign ranks
df["Rank"] = range(1, len(df) + 1)

# Select required columns
ranked_df = df[
    [
        "Rank",
        "Tracking_ID",
        "Gene_Name",
        "Young_Mean",
        "Aged_Mean",
        "Log2FC",
        "Score",
        "Function"
    ]
]

print("\nTop Ranked Biomarkers\n")
print(ranked_df)

# Save results
ranked_df.to_csv(
    "results/ranked_biomarkers.csv",
    index=False
)

print("\nRanking completed successfully!")
print("File saved as results/ranked_biomarkers.csv")