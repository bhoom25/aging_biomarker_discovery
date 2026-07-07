import pandas as pd

# Load expression matrix
expression = pd.read_csv("data/processed/expression_matrix.csv")

print("Expression matrix loaded successfully!")

print("\nShape of expression matrix:")
print(expression.shape)
print("\nChecking for missing values...")

missing = expression.isnull().sum().sum()

print("Total missing values:", missing)
print("\nChecking duplicate gene IDs...")

duplicates = expression["Tracking_ID"].duplicated().sum()

print("Duplicate gene IDs:", duplicates)
print("\nChecking genes with zero expression...")

sample_columns = expression.columns[1:]

zero_expression = (expression[sample_columns].sum(axis=1) == 0).sum()

print("Genes with zero expression:", zero_expression)
with open("results/QC_report.txt", "w") as report:
    report.write("Quality Control Report\n")
    report.write("======================\n\n")
    report.write(f"Expression matrix shape: {expression.shape}\n")
    report.write(f"Missing values: {missing}\n")
    report.write(f"Duplicate gene IDs: {duplicates}\n")
    report.write(f"Genes with zero expression: {zero_expression}\n")

print("\nQC report saved successfully!")