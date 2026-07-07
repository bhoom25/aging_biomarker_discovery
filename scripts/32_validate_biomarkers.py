import pandas as pd

print("Libraries imported successfully!")

# ======================================
# Load final biomarkers
# ======================================

df = pd.read_csv(
    "results/final_biomarkers.csv"
)

print("Final biomarkers loaded!")
print(df.shape)

# ======================================
# Differential Expression Evidence
# ======================================

df["Differential_Expression"] = "Yes"

# ======================================
# Random Forest Evidence
# ======================================

df["Random_Forest"] = df["Importance"].apply(
    lambda x: "Yes" if x > 0 else "No"
)

# ======================================
# STRING Evidence
# ======================================

df["STRING_Hub"] = df["Interaction_Count"].apply(
    lambda x: "Yes" if x >= 5 else "No"
)

# ======================================
# Validation Score
# ======================================

score = []

for _, row in df.iterrows():

    s = 1

    if row["Random_Forest"] == "Yes":
        s += 1

    if row["STRING_Hub"] == "Yes":
        s += 1

    score.append(s)

df["Validation_Score"] = score

# ======================================
# Confidence Level
# ======================================

def confidence(x):

    if x == 3:
        return "High"

    elif x == 2:
        return "Medium"

    else:
        return "Low"

df["Confidence"] = df["Validation_Score"].apply(confidence)

# ======================================
# Display Results
# ======================================

print("\nTop Validated Biomarkers\n")

print(df[
    [
        "Gene_Name",
        "Differential_Expression",
        "Random_Forest",
        "STRING_Hub",
        "Validation_Score",
        "Confidence"
    ]
].head(20))

# ======================================
# Save
# ======================================

df.to_csv(
    "results/validated_biomarkers.csv",
    index=False
)

print("\nValidation completed successfully!")
print("File saved as results/validated_biomarkers.csv")