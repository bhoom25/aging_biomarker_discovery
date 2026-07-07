import pandas as pd

print("Libraries imported successfully!")

# Load g:Profiler results
df = pd.read_csv("enrichment/gprofiler_results.csv")

print("g:Profiler results loaded!")
print(df.shape)

print("\nColumns:")
print(df.columns)

# Keep only significant pathways
summary = df[df["adjusted_p_value"] < 0.05].copy()

print("\nSignificant enriched terms:")
print(summary.shape)

# Keep only useful columns
summary = summary[
    [
        "source",
        "term_id",
        "term_name",
        "adjusted_p_value",
        "intersection_size",
        "term_size"
    ]
]

# Sort by significance
summary = summary.sort_values(
    by="adjusted_p_value"
)

print("\nEnrichment Summary")
print(summary)

# Save results
summary.to_csv(
    "results/enrichment_summary.csv",
    index=False
)

print("\nEnrichment summary saved successfully!")
print("File saved as results/enrichment_summary.csv")