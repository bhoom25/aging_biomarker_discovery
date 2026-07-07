import pandas as pd

print("Libraries imported successfully!")

# Load final biomarkers
df = pd.read_csv(
    "results/final_biomarkers.csv"
)

print("Final biomarkers loaded!")
print(df.shape)

# Biological interpretation dictionary
biology = {

    "ACTN3": (
        "Muscle contraction",
        "Associated with skeletal muscle strength and age-related muscle decline."
    ),

    "CKB": (
        "Energy metabolism",
        "Maintains ATP balance in skeletal muscle; altered during aging."
    ),

    "MYLPF": (
        "Muscle contraction",
        "Fast skeletal muscle protein involved in muscle fiber function."
    ),

    "TNNC2": (
        "Calcium signaling",
        "Regulates skeletal muscle contraction through calcium binding."
    ),

    "TPM1": (
        "Actin filament organization",
        "Essential for muscle contraction and sarcomere stability."
    ),

    "ENO3": (
        "Glycolysis",
        "Muscle-specific glycolytic enzyme involved in energy production."
    ),

    "TNNI2": (
        "Muscle contraction",
        "Troponin complex component controlling contraction."
    ),

    "MYH1": (
        "Muscle structure",
        "Myosin heavy chain involved in fast skeletal muscle."
    ),

    "MYH4": (
        "Muscle structure",
        "Contributes to fast muscle fibers."
    ),

    "TNNT3": (
        "Muscle contraction",
        "Troponin complex component regulating contraction."
    ),

    "PVALB": (
        "Calcium homeostasis",
        "Buffers intracellular calcium in muscle cells."
    ),

    "LDHA": (
        "Energy metabolism",
        "Catalyzes anaerobic glycolysis."
    ),

    "TPI1": (
        "Glycolysis",
        "Essential glycolytic enzyme."
    ),

    "CDK1": (
        "Cell cycle",
        "Controls cell division and proliferation."
    ),

    "TAC1": (
        "Neuropeptide signaling",
        "Associated with neuronal communication."
    ),

    "MYLK4": (
        "Muscle regulation",
        "May regulate muscle contraction."
    ),

    "PRL": (
        "Hormone signaling",
        "Hormonal regulation with roles in tissue maintenance."
    ),

    "CDKN2B": (
        "Cell cycle inhibition",
        "Known marker of cellular senescence and aging."
    ),

    "TFRC": (
        "Iron metabolism",
        "Regulates cellular iron uptake."
    ),

    "ALB": (
        "Transport protein",
        "Major plasma protein involved in transport and homeostasis."
    )
}

functions = []
importance = []

for gene in df["Gene_Name"]:

    if gene in biology:

        functions.append(biology[gene][0])
        importance.append(biology[gene][1])

    else:

        functions.append("Unknown")
        importance.append("Requires further biological validation.")

df["Function"] = functions
df["Biological_Importance"] = importance

print("\nTop Biomarkers\n")

print(df[[
    "Gene_Name",
    "Function",
    "Biological_Importance"
]].head(20))

df.to_csv(
    "results/biomarker_interpretation.csv",
    index=False
)

print("\nBiological interpretation completed successfully!")

print("Saved as:")

print("results/biomarker_interpretation.csv")