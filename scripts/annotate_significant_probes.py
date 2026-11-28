
from pathlib import Path
import pandas as pd

PROJECT_DIR = Path(__file__).resolve().parent.parent

RESULTS_FILE = PROJECT_DIR / "results" / "differential_expression_results.csv"
PLATFORM_FILE = PROJECT_DIR / "data" / "GPL1352_platform.txt"
OUTPUT_FILE = PROJECT_DIR / "results" / "annotated_significant_probes.csv"

# Load differential expression results
results = pd.read_csv(RESULTS_FILE)

# Keep only statistically significant probes
significant = results[results["Significant"] == True].copy()

# Load platform annotation
platform = pd.read_csv(
    PLATFORM_FILE,
    sep="\t",
    comment="#",
    dtype=str,
    low_memory=False
)

# Select relevant annotation columns
annotation = platform[
    ["ID", "Gene Symbol", "Gene Title", "ENTREZ_GENE_ID"]
].copy()

# Check for duplicate platform probe IDs
print("Duplicate platform IDs:", annotation["ID"].duplicated().sum())

# Keep one annotation record per probe ID
annotation = annotation.drop_duplicates(subset="ID")

# Match significant probes with platform annotations
annotated = significant.merge(
    annotation,
    left_on="Probe_ID",
    right_on="ID",
    how="left"
)

# Remove the extra ID column
annotated = annotated.drop(columns=["ID"])

# Save annotated results
annotated.to_csv(OUTPUT_FILE, index=False)

# Display summary
matched = annotated["Gene Symbol"].notna().sum()
unmatched = len(annotated) - matched

print("\nANNOTATION SUMMARY")
print("------------------")
print("Significant probes:", len(significant))
print("Successfully annotated:", matched)
print("Unmatched probes:", unmatched)

print("\nANNOTATED SIGNIFICANT PROBES")
print(
    annotated[
        ["Probe_ID", "Gene Symbol", "Gene Title",
         "Log2_Fold_Change", "Adjusted_P_Value"]
    ].to_string(index=False)
)

print("\nSaved:", OUTPUT_FILE)
