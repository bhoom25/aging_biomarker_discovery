import pandas as pd
import matplotlib.pyplot as plt

from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import roc_curve, auc

print("Libraries imported successfully!")

# Load data
expression = pd.read_csv("data/processed/filtered_expression.csv")
metadata = pd.read_csv("data/metadata/sample_metadata.csv")

# Keep Young and Aged samples
metadata = metadata[
    metadata["Experimental_Group"].isin(["Young", "Aged"])
]

sample_names = metadata["Sample"].tolist()
sample_names = [s for s in sample_names if s in expression.columns]

X = expression[sample_names].T

y = metadata.set_index("Sample").loc[sample_names]["Experimental_Group"]
y = y.map({"Young":0,"Aged":1})

# Train/Test split
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.30,
    random_state=42,
    stratify=y
)

# Train model
rf = RandomForestClassifier(
    n_estimators=200,
    random_state=42
)

rf.fit(X_train, y_train)

# Probability prediction
y_prob = rf.predict_proba(X_test)[:,1]

# ROC
fpr, tpr, thresholds = roc_curve(y_test, y_prob)

roc_auc = auc(fpr, tpr)

print("AUC =", roc_auc)

plt.figure(figsize=(6,6))

plt.plot(fpr, tpr, label=f"AUC = {roc_auc:.2f}")

plt.plot([0,1],[0,1],'--')

plt.xlabel("False Positive Rate")
plt.ylabel("True Positive Rate")
plt.title("ROC Curve")

plt.legend()

plt.tight_layout()

plt.savefig(
    "results/roc_curve.png",
    dpi=300
)

plt.close()

print("ROC curve saved successfully!")