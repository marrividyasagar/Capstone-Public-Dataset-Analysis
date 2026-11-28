from pathlib import Path
import pandas as pd

PROJECT_DIR = Path(__file__).resolve().parent.parent

DATA_FILE = PROJECT_DIR / "data" / "GPL1352_platform.txt"

platform = pd.read_csv(
    DATA_FILE,
    sep="\t",
    comment="#",
    dtype=str,
    low_memory=False
)

print("PLATFORM DATA SUMMARY")
print("---------------------")

print("Total probes:", len(platform))

print("\nAvailable columns:")
print(platform.columns.tolist())

print("\nFirst 5 annotation records:")
print(
    platform[
        ["ID", "Gene Symbol", "Gene Title", "ENTREZ_GENE_ID"]
    ].head().to_string(index=False)
)