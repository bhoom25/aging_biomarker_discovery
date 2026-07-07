import pandas as pd
import numpy as np
from scipy.stats import ttest_ind
from statsmodels.stats.multitest import multipletests

print("Libraries imported successfully!")

# Load filtered expression matrix
expression = pd.read_csv(
    "data/processed/filtered_expression.csv"
)

print("Expression matrix loaded!")
print(expression.shape)

# Load metadata
metadata = pd.read_csv(
    "data/metadata/sample_metadata.csv"
)

print("Metadata loaded!")
print(metadata.shape)

# Get Young sample names
young_samples = metadata[
    metadata["Experimental_Group"] == "Young"
]["Sample"].tolist()

# Get Aged sample names
aged_samples = metadata[
    metadata["Experimental_Group"] == "Aged"
]["Sample"].tolist()

print("\nYoung Samples:", len(young_samples))
print("Aged Samples:", len(aged_samples))

results = []

# Statistical testing for every gene
for index, row in expression.iterrows():

    gene = row["Tracking_ID"]

    young = row[young_samples].astype(float)

    aged = row[aged_samples].astype(float)

    young_mean = young.mean()

    aged_mean = aged.mean()

    # Log2 Fold Change
    log2fc = aged_mean - young_mean

    # Welch's t-test
    t_stat, p_value = ttest_ind(
        young,
        aged,
        equal_var=False
    )

    results.append([
        gene,
        young_mean,
        aged_mean,
        log2fc,
        p_value
    ])

# Convert to DataFrame
results_df = pd.DataFrame(
    results,
    columns=[
        "Tracking_ID",
        "Young_Mean",
        "Aged_Mean",
        "Log2FC",
        "P_Value"
    ]
)

# Calculate Adjusted P-value (Benjamini-Hochberg FDR)
results_df["Adjusted_P_Value"] = multipletests(
    results_df["P_Value"],
    method="fdr_bh"
)[1]

# Calculate -log10(P-value)
results_df["MinusLog10P"] = -np.log10(
    results_df["P_Value"] + 1e-300
)

print("\nFirst 5 Results:")
print(results_df.head())

# Save results
results_df.to_csv(
    "results/differential_expression_statistics.csv",
    index=False
)

print("\nStatistical testing completed successfully!")
print("Adjusted P-values (FDR) added successfully!")
print("File saved as:")
print("results/differential_expression_statistics.csv")
