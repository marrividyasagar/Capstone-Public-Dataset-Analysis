
from pathlib import Path
import pandas as pd
import numpy as np
from scipy.stats import ttest_ind
from statsmodels.stats.multitest import multipletests

PROJECT_DIR = Path(__file__).resolve().parent.parent

DATA_FILE = PROJECT_DIR / "results" / "log2_expression_matrix.csv"
RESULTS_DIR = PROJECT_DIR / "results"

expression = pd.read_csv(DATA_FILE, index_col=0)

CONTROL_SAMPLES = [
    f"GSM524{number}" for number in range(151, 161)
]

DIABETES_SAMPLES = [
    f"GSM524{number}" for number in range(161, 171)
]

control = expression[CONTROL_SAMPLES]
diabetes = expression[DIABETES_SAMPLES]

print("Running Welch's t-tests...")

results = []

for probe in expression.index:

    control_values = control.loc[probe].values
    diabetes_values = diabetes.loc[probe].values

    statistic, p_value = ttest_ind(
        diabetes_values,
        control_values,
        equal_var=False
    )

    control_mean = np.mean(control_values)
    diabetes_mean = np.mean(diabetes_values)

    results.append({
        "Probe_ID": probe,
        "Control_Mean": control_mean,
        "Diabetes_Mean": diabetes_mean,
        "Log2_Fold_Change": diabetes_mean - control_mean,
        "T_Statistic": statistic,
        "P_Value": p_value
    })

results_df = pd.DataFrame(results)

print("Applying Benjamini-Hochberg correction...")

results_df["Adjusted_P_Value"] = multipletests(
    results_df["P_Value"],
    method="fdr_bh"
)[1]

results_df["Significant"] = (
    results_df["Adjusted_P_Value"] < 0.05
)

results_df = results_df.sort_values(
    "Adjusted_P_Value"
)

results_df.to_csv(
    RESULTS_DIR / "differential_expression_results.csv",
    index=False
)

significant = results_df[
    results_df["Significant"]
]

print("\nANALYSIS SUMMARY")
print("Total probes tested:", len(results_df))
print("Significant probes (FDR < 0.05):", len(significant))

print("\nTOP 10 DIFFERENTIALLY EXPRESSED PROBES")
print(significant.head(10).to_string(index=False))

print("\nResults saved successfully!")
