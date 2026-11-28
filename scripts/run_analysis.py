
from pathlib import Path
import pandas as pd
import numpy as np

# ==========================================
# PROJECT SETTINGS
# ==========================================

PROJECT_DIR = Path(__file__).resolve().parent.parent

DATA_FILE = PROJECT_DIR / "data" / "GSE20966_series_matrix.txt"
RESULTS_DIR = PROJECT_DIR / "results"

RESULTS_DIR.mkdir(exist_ok=True)

CONTROL_SAMPLES = [f"GSM524{number}" for number in range(151, 161)]
DIABETES_SAMPLES = [f"GSM524{number}" for number in range(161, 171)]

# ==========================================
# LOAD EXPRESSION MATRIX
# ==========================================

print("Loading GSE20966 expression dataset...")

expression = pd.read_csv(
    DATA_FILE,
    sep="\t",
    comment="!",
    dtype=str
)

# Remove quotation marks from column names and probe IDs
expression.columns = expression.columns.str.replace('"', '', regex=False)
expression.iloc[:, 0] = expression.iloc[:, 0].str.replace('"', '', regex=False)

# Set probe IDs as index
expression = expression.set_index(expression.columns[0])

# Select sample columns
sample_columns = CONTROL_SAMPLES + DIABETES_SAMPLES

missing = [sample for sample in sample_columns if sample not in expression.columns]

if missing:
    raise ValueError(f"Missing sample columns: {missing}")

# Convert expression measurements to numeric
expression = expression[sample_columns].apply(
    pd.to_numeric,
    errors="coerce"
)

# ==========================================
# DATA QUALITY CHECKS
# ==========================================

print("Checking data quality...")

quality_report = {
    "Number_of_probes": len(expression),
    "Number_of_samples": len(sample_columns),
    "Control_samples": len(CONTROL_SAMPLES),
    "Diabetes_samples": len(DIABETES_SAMPLES),
    "Missing_values": int(expression.isna().sum().sum()),
    "Duplicate_probe_IDs": int(expression.index.duplicated().sum()),
    "Negative_values": int((expression < 0).sum().sum()),
    "Zero_values": int((expression == 0).sum().sum()),
    "Minimum_expression": float(expression.min().min()),
    "Maximum_expression": float(expression.max().max())
}

quality_df = pd.DataFrame(
    list(quality_report.items()),
    columns=["Metric", "Value"]
)

quality_df.to_csv(
    RESULTS_DIR / "quality_control_report.csv",
    index=False
)

# Save a clean numeric expression matrix
expression.to_csv(
    RESULTS_DIR / "cleaned_expression_matrix.csv"
)

# ==========================================
# DESCRIPTIVE STATISTICS
# ==========================================

sample_summary = pd.DataFrame({
    "Sample": sample_columns,
    "Group": (
        ["Control"] * len(CONTROL_SAMPLES)
        + ["Diabetes"] * len(DIABETES_SAMPLES)
    ),
    "Mean_Expression": expression.mean().values,
    "Median_Expression": expression.median().values,
    "Standard_Deviation": expression.std().values,
    "Missing_Values": expression.isna().sum().values
})

sample_summary.to_csv(
    RESULTS_DIR / "sample_statistics.csv",
    index=False
)

print("\nDATA QUALITY SUMMARY")
print(quality_df.to_string(index=False))

print("\nSample statistics saved.")
print("Expression matrix saved.")
print("\nInitial data inspection completed!")


# ==========================================
# INVESTIGATE EXTREME EXPRESSION VALUES
# ==========================================

print("\nSAMPLE-WISE EXPRESSION RANGE")

sample_ranges = pd.DataFrame({
    "Minimum": expression.min(),
    "Maximum": expression.max(),
    "Median": expression.median()
})

print(sample_ranges.to_string())

print("\nLOWEST 10 EXPRESSION VALUES")

lowest_values = expression.stack().sort_values().head(10)
print(lowest_values.to_string())

print("\nHIGHEST 10 EXPRESSION VALUES")

highest_values = expression.stack().sort_values(ascending=False).head(10)
print(highest_values.to_string())

print("\nNEGATIVE VALUES BY SAMPLE")

negative_counts = (expression < 0).sum()
print(negative_counts.to_string())

print("\nNEGATIVE VALUES BY PROBE")

negative_probes = expression[(expression < 0).any(axis=1)]
print(negative_probes.head(10).to_string())

print("\nExtreme-value investigation completed!")


# Verify suspicious probe in original GEO file

print("\nORIGINAL DATA ROW FOR SUSPICIOUS PROBE")

with open(DATA_FILE, "r", encoding="utf-8") as file:
    for line in file:
        if "g13544062_3p_at" in line:
            print(line)
            break

# ==========================================
# IDENTIFY EXTREME PROBES
# ==========================================

print("\nEXTREME PROBE INVESTIGATION")

extreme_mask = (
    (expression < -1000000) |
    (expression > 100000000)
)

extreme_probes = expression[extreme_mask.any(axis=1)]

print("Number of probes with extreme values:",
      len(extreme_probes))

print("\nExtreme probes:")
print(extreme_probes.to_string())

extreme_probes.to_csv(
    RESULTS_DIR / "extreme_probes.csv"
)

print("\nExtreme probe report saved!")

# ==========================================
# CREATE FILTERED ANALYSIS MATRIX
# ==========================================

print("\nCREATING FILTERED EXPRESSION MATRIX")

# Exclude only the probe identified with extreme values
filtered_expression = expression.drop(
    index=["g13544062_3p_at"],
    errors="ignore"
)

filtered_expression.to_csv(
    RESULTS_DIR / "filtered_expression_matrix.csv"
)

print("Original probe count:", len(expression))
print("Filtered probe count:", len(filtered_expression))
print("Excluded probes:", len(expression) - len(filtered_expression))

print("\nFiltered expression matrix saved!")
