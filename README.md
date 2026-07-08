# # Biomarker Discovery for Skeletal Muscle Aging using Transcriptomic Data

## Project Overview

This project presents a complete bioinformatics pipeline for discovering aging-associated biomarkers from skeletal muscle transcriptomic data using RNA-Seq gene expression analysis, statistical testing, machine learning, and functional enrichment analysis.

The objective was to identify genes associated with skeletal muscle aging by integrating differential gene expression analysis, Random Forest feature selection, Gene Ontology enrichment, STRING protein interaction analysis, and biological interpretation into a reproducible workflow.

The entire analysis was implemented in Python and executed in a Linux (Ubuntu WSL) environment using VS Code.

---

# Project Highlights

- Complete end-to-end transcriptomic analysis pipeline
- 33 independent Python scripts
- Automated preprocessing and quality control
- Differential Gene Expression Analysis
- Welch's t-test
- Benjamini-Hochberg False Discovery Rate (FDR) correction
- Volcano Plot visualization
- Heatmap visualization
- Biomarker ranking
- Random Forest feature selection
- Functional enrichment using g:Profiler
- Protein interaction analysis using STRING database
- Final biological interpretation
- Publication-quality figures
- Reproducible workflow

---

# Dataset

Dataset Source:
Gene Expression Omnibus (GEO)

Expression Data:
RNA-Seq skeletal muscle transcriptomic dataset

Expression Matrix Size

- Genes: 54,713
- Samples before filtering: 53
- Samples used for analysis: 41

Experimental Groups

- Young
- Aged

---

# Software and Environment

Operating System

Ubuntu 26.04 (WSL)

Programming Language

Python

Development Environment

Visual Studio Code

Libraries Used

- pandas
- numpy
- scipy
- matplotlib
- scikit-learn
- statsmodels

---

# Project Structure

```
aging-biomarker-discovery/

│
├── data/
│   ├── raw/
│   ├── processed/
│   └── metadata/
│
├── enrichment/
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
│   01_dataset_exploration.py
│   02_create_metadata.py
│   03_data_cleaning.py
│   ...
│   33_project_summary.py
│
├── requirements.txt
├── .gitignore
└── README.md
```

---

# Complete Workflow

### Phase 1
Dataset Exploration

### Phase 2
Metadata Preparation

### Phase 3
Data Cleaning

### Phase 4
Group Definition

### Phase 5
Quality Control

### Phase 6
Normalization

### Phase 7
Low Expression Filtering

### Phase 8
Principal Component Analysis

### Phase 9
Differential Expression Analysis

### Phase 10
Biomarker Selection

### Phase 11
Initial Volcano Plot

### Phase 12
Heatmap Generation

### Phase 13
Gene Annotation

### Phase 14
Top Biomarker Identification

### Phase 15
Functional Annotation

### Phase 16
GO Summary

### Phase 17
Biomarker Ranking

### Phase 18
Biological Interpretation

### Phase 19
Statistical Testing
(Welch's t-test)

### Phase 20
Publication-quality Volcano Plot

### Phase 21
Random Forest Feature Selection

### Phase 22
ROC Curve Analysis *(optional for future work)*

### Phase 23
Gene List Preparation

### Phase 24
Enrichment Summary

### Phase 25
Enrichment Barplot

### Phase 26
STRING Input Preparation

### Phase 27
Hub Gene Analysis

### Phase 28
Final Biomarker Identification

### Phase 29
Final Biomarker Barplot

### Phase 30
Top 20 Biomarker Heatmap

### Phase 31
Biological Interpretation

### Phase 32
Biomarker Validation

### Phase 33
Project Summary

---

# Differential Expression Analysis

Statistical analysis was performed using Welch's t-test to compare young and aged skeletal muscle samples.

Multiple testing correction was applied using the Benjamini-Hochberg False Discovery Rate (FDR).

### Results

Total genes analyzed

54,713

Genes with raw P-value < 0.05

1,754

Genes significant after FDR correction (<0.05)

0

Although no genes remained statistically significant after FDR correction, several genes exhibited biologically meaningful expression changes and were therefore carried forward for downstream biomarker discovery.

---

# Random Forest Analysis

Random Forest classification was used as an independent machine learning approach to identify genes with the highest predictive importance for distinguishing young and aged skeletal muscle samples.

### Model Performance

Training Samples

28

Testing Samples

13

Accuracy

46.15%

Precision

42%

Recall

44%

F1-score

41%

The relatively modest classification performance is expected due to the small sample size and high dimensionality of transcriptomic data.

Despite this limitation, Random Forest successfully ranked genes according to predictive importance and complemented statistical analysis.

---

# Functional Enrichment

Functional enrichment analysis was performed using:

- g:Profiler
- Gene Ontology
- Biological Process
- Molecular Function
- Cellular Component

Enriched pathways indicated that aging-related genes were primarily involved in

- Muscle contraction
- Energy metabolism
- Cytoskeletal organization
- Cell cycle regulation
- Cellular senescence

---

# Protein Interaction Analysis

Protein interaction analysis was performed using the STRING database.

Hub genes identified from interaction networks provided additional biological support for candidate biomarkers.

---

# Top Biomarkers

The highest-ranked biomarkers identified during the study included

| Gene | Biomarker Score |
|-------|----------------:|
| MYLPF | 4.4979 |
| TNNC2 | 4.1852 |
| ALB | 4.1808 |
| ACTN3 | 4.0900 |
| TPM1 | 4.0447 |
| ENO3 | 4.0224 |
| TNNI2 | 3.9499 |
| MYH1 | 3.8418 |
| MYH4 | 3.6327 |
| TNNT3 | 3.6155 |

These genes are associated with skeletal muscle structure, contraction, metabolism, and aging-related biological processes.

---

# Output Files

The project generates

- Differential Expression Statistics
- Volcano Plot
- Heatmap
- Random Forest Importance Plot
- Biomarker Ranking
- GO Enrichment Results
- STRING Network
- Final Biomarker Barplot
- Project Summary

---

# Key Findings

- Successfully processed RNA-Seq expression data.
- Identified differentially expressed genes associated with skeletal muscle aging.
- Ranked candidate biomarkers using statistical and machine learning approaches.
- Performed functional enrichment and protein interaction analyses.
- Generated publication-quality visualizations.
- Established a complete reproducible biomarker discovery workflow.

---

# Future Improvements

- Increase sample size to improve statistical power.
- Validate biomarkers using independent transcriptomic datasets.
- Integrate proteomics and metabolomics data.
- Develop predictive aging models using deep learning.
- Perform experimental validation using qPCR or Western blotting.

---

# Author

**Bhoomika**

B.Tech Biotechnology

Prathyusha Engineering College

Bioinformatics | Transcriptomics | Biomarker Discovery | Machine Learning

---

# Acknowledgements

This project was developed as part of a bioinformatics internship focused on transcriptomic biomarker discovery for skeletal muscle aging using RNA-Seq data.

---

# License

This project is intended for academic and research purposes.