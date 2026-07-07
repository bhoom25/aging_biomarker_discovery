# Biomarker Discovery for Aging using Trancriptomic Data

## Project Overview

This project presents a complete end-to-end bioinformatics pipeline for identifying potential biomarkers associated with aging using publicly available transcriptomic datasets.

The workflow integrates gene expression analysis, statistical testing, machine learning, functional enrichment analysis, protein-protein interaction analysis, and biological interpretation to prioritize candidate aging biomarkers.

Unlike traditional differential expression analysis alone, this project combines multiple computational approaches including Random Forest feature importance, Gene Ontology enrichment, KEGG pathway analysis, STRING protein interaction networks, and hub gene analysis to obtain biologically meaningful biomarker candidates.

The entire workflow was implemented in Python using 33 modular scripts to ensure reproducibility and scalability.

---

# Objectives

- Process raw transcriptomic expression data
- Compare young and aged samples
- Identify differentially expressed genes
- Perform statistical validation
- Rank candidate biomarkers
- Apply machine learning for feature importance
- Perform functional enrichment analysis
- Construct protein-protein interaction networks
- Identify hub genes
- Integrate all evidence to prioritize final aging biomarkers

---

# Dataset

**Species**
- Homo sapiens

**Data Type**
- Transcriptomic Gene Expression Dataset

**Platform**
- Microarray

**Groups**
- Young
- Aged

The dataset was preprocessed and organized into metadata before downstream analysis.

---

# Project Workflow

```
Raw Expression Dataset
        │
        ▼
Metadata Preparation
        │
        ▼
Data Cleaning
        │
        ▼
Quality Control
        │
        ▼
Normalization
        │
        ▼
Low Expression Filtering
        │
        ▼
Principal Component Analysis
        │
        ▼
Differential Expression Analysis
        │
        ▼
Statistical Testing
        │
        ▼
Volcano Plot
        │
        ▼
Heatmap
        │
        ▼
Gene Annotation
        │
        ▼
Biomarker Selection
        │
        ▼
Functional Annotation
        │
        ▼
GO Summary
        │
        ▼
Biomarker Ranking
        │
        ▼
Biological Interpretation
        │
        ▼
Machine Learning (Random Forest)
        │
        ▼
ROC Curve Analysis
        │
        ▼
Gene List Preparation
        │
        ▼
g:Profiler Functional Enrichment
        │
        ▼
STRING Protein Interaction Network
        │
        ▼
Hub Gene Analysis
        │
        ▼
Final Biomarker Identification
        │
        ▼
Top Biomarker Visualization
        │
        ▼
Top 20 Biomarker Heatmap
        │
        ▼
Biological Validation
        │
        ▼
Project Summary
```

---

# Project Structure

```
aging-biomarker-discovery/

│
├── data/
│   ├── raw/
│   ├── metadata/
│   └── processed/
│
├── enrichment/
│   ├── gene_list.txt
│   ├── gprofiler_results.csv
│   ├── significant_genes_annotated.csv
│   ├── string_gene_list.txt
│   ├── string_interactions.tsv
│   └── string_network_image.png
│
├── figures/
│
├── notebooks/
│
├── report/
│
├── results/
│
├── scripts/
│   ├── 01_dataset_exploration.py
│   ├── 02_create_metadata.py
│   ├── 03_data_cleaning.py
│   ├── 04_define_groups.py
│   ├── 05_quality_control.py
│   ├── 06_normalization.py
│   ├── 07_filter_low_expression.py
│   ├── 08_pca_analysis.py
│   ├── 09_differential_expression.py
│   ├── 10_select_biomarkers.py
│   ├── 11_volcano_plot.py
│   ├── 12_heatmap.py
│   ├── 13_gene_annotation.py
│   ├── 14_top_biomarkers.py
│   ├── 15_functional_annotation.py
│   ├── 16_go_summary.py
│   ├── 17_rank_biomarkers.py
│   ├── 18_biomarker_interpretation.py
│   ├── 19_statistical_testing.py
│   ├── 20_true_volcano_plot.py
│   ├── 21_random_forest.py
│   ├── 22_roc_curve.py
│   ├── 23_prepare_gene_list.py
│   ├── 24_enrichment_summary.py
│   ├── 25_enrichment_barplot.py
│   ├── 26_prepare_string_input.py
│   ├── 27_hub_gene_analysis.py
│   ├── 28_final_biomarker_identification.py
│   ├── 29_final_biomarker_barplot.py
│   ├── 30_top20_heatmap.py
│   ├── 31_biological_interpretation.py
│   ├── 32_validate_biomarkers.py
│   └── 33_project_summary.py
│
├── README.md
└── requirements.txt
```

---

# Technologies Used

Programming

- Python

Libraries

- Pandas
- NumPy
- SciPy
- Matplotlib
- Seaborn
- Scikit-learn

Bioinformatics Resources

- g:Profiler
- STRING Database
- Gene Ontology
- KEGG Pathway
- Reactome

Machine Learning

- Random Forest Classifier
- ROC Curve Analysis

---

# Statistical Analysis

The project includes

- Mean expression comparison
- Log2 Fold Change calculation
- Student's t-test
- Benjamini-Hochberg False Discovery Rate correction
- Differential expression filtering

---

# Functional Enrichment Analysis

Functional enrichment was performed using g:Profiler.

The enriched biological categories included

- Gene Ontology Biological Process (GO:BP)
- Gene Ontology Cellular Component (GO:CC)
- KEGG Pathways
- Reactome Pathways
- WikiPathways
- Transcription Factor enrichment
- CORUM Protein Complexes

---

# Protein Interaction Analysis

Protein-protein interaction analysis was performed using STRING Database.

Outputs include

- STRING interaction network
- Interaction table
- Hub gene identification
- Interaction count ranking

---

# Machine Learning Analysis

Random Forest classification was used to evaluate gene importance.

The importance scores were integrated with

- Differential expression
- Statistical significance
- Hub gene interaction counts

to calculate the final biomarker score.

---

# Final Biomarker Ranking Strategy

Each candidate biomarker was prioritized using

- Expression difference
- Fold Change
- Statistical significance
- Machine Learning Importance
- STRING Hub Score
- Biological Annotation

These metrics were integrated into a unified Biomarker Score.

---

# Top Biomarkers Identified

Examples of highly ranked biomarkers include

- MYLPF
- TNNC2
- ALB
- ACTN3
- TPM1
- ENO3
- TNNI2
- MYH1
- MYH4
- TNNT3
- PVALB
- CKB
- LDHA
- TPI1
- CDK1
- TAC1

---

# Output Files

The pipeline generates

- Differential Expression Results
- Volcano Plot
- Heatmap
- PCA Plot
- Gene Annotation Table
- Biomarker Ranking
- Functional Annotation
- Random Forest Feature Importance
- ROC Curve
- g:Profiler Enrichment Results
- Enrichment Summary
- STRING Interaction Network
- Hub Gene Table
- Final Biomarker Table
- Final Biomarker Bar Plot
- Top 20 Biomarker Heatmap
- Biological Interpretation Report
- Project Summary

---

# Reproducibility

Install required packages

```bash
pip install -r requirements.txt
```

Run the scripts sequentially

```bash
python scripts/01_dataset_exploration.py
...
python scripts/33_project_summary.py
```

---

# Author

**Bhoomika**

B.Tech Biotechnology

Bioinformatics | Transcriptomics | Biomarker Discovery | Machine Learning

---

# Future Improvements

- RNA-Seq implementation
- External dataset validation
- Survival analysis
- Multi-omics integration
- Deep Learning-based biomarker prediction
- Clinical validation using independent cohorts

---

# License

This project is intended for academic and research purposes.
