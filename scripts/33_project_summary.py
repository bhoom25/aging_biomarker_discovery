import pandas as pd

print("Generating project summary...")

# Load files
expression = pd.read_csv("data/processed/filtered_expression.csv")
significant = pd.read_csv("results/significant_genes.csv")
up = pd.read_csv("results/upregulated_genes.csv")
down = pd.read_csv("results/downregulated_genes.csv")
hub = pd.read_csv("results/hub_genes.csv")
final = pd.read_csv("results/final_biomarkers.csv")
enrichment = pd.read_csv("results/enrichment_summary.csv")

# Random Forest Accuracy
rf_accuracy = 0.4615

summary = f"""
AGING BIOMARKER DISCOVERY PROJECT SUMMARY
========================================

Dataset Summary
---------------
Total genes analyzed          : {expression.shape[0]}
Total samples                 : {expression.shape[1]-1}

Differential Expression
-----------------------
Significant genes             : {len(significant)}
Upregulated genes             : {len(up)}
Downregulated genes           : {len(down)}

Machine Learning
----------------
Random Forest Accuracy        : {rf_accuracy:.4f}

Functional Enrichment
---------------------
Significant pathways          : {len(enrichment)}

Protein Interaction
-------------------
Hub genes identified          : {len(hub)}

Final Biomarkers
----------------
Final biomarkers identified   : {len(final)}

Top Biomarker
-------------
Gene                         : {final.iloc[0]['Gene_Name']}
Biomarker Score              : {final.iloc[0]['Biomarker_Score']:.3f}

Project completed successfully.
"""

print(summary)

with open("results/project_summary.txt", "w") as f:
    f.write(summary)

print("Project summary saved successfully!")
print("results/project_summary.txt")