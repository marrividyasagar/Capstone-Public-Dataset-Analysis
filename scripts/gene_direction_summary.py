
from pathlib import Path
import pandas as pd

PROJECT_DIR = Path(__file__).resolve().parent.parent

DATA_FILE = PROJECT_DIR / "results" / "annotated_significant_probes.csv"
OUTPUT_FILE = PROJECT_DIR / "results" / "gene_direction_summary.csv"

df = pd.read_csv(DATA_FILE)

annotated = df.dropna(subset=["Gene Symbol"]).copy()

# Count unique genes by expression direction
annotated["Direction"] = annotated["Log2_Fold_Change"].apply(
    lambda x: "Higher in diabetes" if x > 0
    else "Lower in diabetes" if x < 0
    else "No change"
)

gene_summary = (
    annotated.groupby("Gene Symbol")
    .agg(
        Gene_Title=("Gene Title", "first"),
        Probe_Count=("Probe_ID", "count"),
        Direction=("Direction", "first"),
        Probe_IDs=("Probe_ID", lambda x: "; ".join(x))
    )
    .reset_index()
)

gene_summary.to_csv(OUTPUT_FILE, index=False)

print("UNIQUE GENE DIRECTION SUMMARY")
print("-----------------------------")
print("Unique annotated genes:", len(gene_summary))
print(
    "Higher in diabetes:",
    (gene_summary["Direction"] == "Higher in diabetes").sum()
)
print(
    "Lower in diabetes:",
    (gene_summary["Direction"] == "Lower in diabetes").sum()
)

print("\nGENE SUMMARY")
print(gene_summary.to_string(index=False))

print("\nSaved:", OUTPUT_FILE)
