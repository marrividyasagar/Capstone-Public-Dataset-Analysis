
from pathlib import Path
import pandas as pd

PROJECT_DIR = Path(__file__).resolve().parent.parent

DATA_FILE = PROJECT_DIR / "results" / "annotated_significant_probes.csv"

df = pd.read_csv(DATA_FILE)

annotated = df.dropna(subset=["Gene Symbol"])

print("GENE ANNOTATION SUMMARY")
print("-----------------------")

print("Significant probes:", len(df))
print("Annotated probes:", len(annotated))
print("Unique gene symbols:", annotated["Gene Symbol"].nunique())

print("\nGENES WITH MULTIPLE PROBES")

counts = annotated["Gene Symbol"].value_counts()

print(counts[counts > 1].to_string())

print("\nUNMATCHED PROBES")

unmatched = df[df["Gene Symbol"].isna()]

print(unmatched["Probe_ID"].to_string(index=False))

print("\nSummary completed.")
