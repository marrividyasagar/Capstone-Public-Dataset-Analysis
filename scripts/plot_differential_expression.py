from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

PROJECT_DIR = Path(__file__).resolve().parent.parent

DATA_FILE = PROJECT_DIR / "results" / "differential_expression_results.csv"
OUTPUT_FILE = PROJECT_DIR / "results" / "volcano_plot.png"

df = pd.read_csv(DATA_FILE)

df["Negative_Log10_P"] = -np.log10(
    df["Adjusted_P_Value"].clip(lower=1e-300)
)

plt.figure(figsize=(10, 7))

plt.scatter(
    df["Log2_Fold_Change"],
    df["Negative_Log10_P"],
    alpha=0.5
)

significant = df["Significant"]

plt.scatter(
    df.loc[significant, "Log2_Fold_Change"],
    df.loc[significant, "Negative_Log10_P"],
    label="FDR < 0.05"
)

plt.axhline(
    -np.log10(0.05),
    linestyle="--",
    label="FDR threshold"
)

plt.axvline(0, linestyle=":")

plt.xlabel("Log2 Fold Change")
plt.ylabel("-Log10 Adjusted P-value")
plt.title("Volcano Plot: Diabetes vs Control")
plt.legend()
plt.tight_layout()

plt.savefig(OUTPUT_FILE, dpi=300)
plt.close()

print("Volcano plot saved:", OUTPUT_FILE)