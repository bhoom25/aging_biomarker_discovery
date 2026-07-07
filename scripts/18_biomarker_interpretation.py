import pandas as pd

print("Libraries imported successfully!")

# Load ranked biomarkers
df = pd.read_csv("results/ranked_biomarkers.csv")

print("Ranked biomarkers loaded!")
print(df.head())

interpretation = {
    "CKB":"Involved in muscle energy metabolism. Reduced or altered expression indicates age-related decline in muscle function.",
    "BMP3":"Regulates bone and muscle development and tissue remodeling.",
    "ADAMTSL4":"Associated with extracellular matrix organization and tissue integrity.",
    "RBMY1HP":"RNA-binding protein involved in gene regulation.",
    "RBMY1J":"RNA-binding protein involved in RNA processing.",
    "RBMY1F":"RNA-binding protein involved in RNA processing.",
    "RBMY1B":"RNA-binding protein involved in RNA processing.",
    "DAZ3":"Associated with germ cell development.",
    "BEND4":"DNA-binding protein involved in transcription regulation.",
    "LINC00616":"Long non-coding RNA that may regulate gene expression."
}

df["Biological_Importance"] = df["Gene_Name"].map(interpretation)

df["Biological_Importance"] = df["Biological_Importance"].fillna(
    "Requires further biological validation."
)

print(df[["Gene_Name","Biological_Importance"]])

df.to_csv(
    "results/final_biomarkers.csv",
    index=False
)

print("\nFinal biomarker interpretation saved successfully!")