from pathlib import Path
import pandas as pd

PROJECT_DIR = Path(__file__).resolve().parent.parent

DATA_FILE = PROJECT_DIR / "results" / "differential_expression_results.csv"

df = pd.read_csv(DATA_FILE)

significant = df[df["Significant"] == True]

upregulated = significant[
    significant["Log2_Fold_Change"] > 0
]

downregulated = significant[
    significant["Log2_Fold_Change"] < 0
]

print("DIFFERENTIAL EXPRESSION SUMMARY")
print("--------------------------------")
print("Total probes tested:", len(df))
print("Significant probes:", len(significant))
print("Higher expression in diabetes:", len(upregulated))
print("Lower expression in diabetes:", len(downregulated))

print("\nTOP 5 HIGHER-EXPRESSION PROBES")
print(
    upregulated.sort_values(
        "Adjusted_P_Value"
    ).head(5).to_string(index=False)
)

print("\nTOP 5 LOWER-EXPRESSION PROBES")
print(
    downregulated.sort_values(
        "Adjusted_P_Value"
    ).head(5).to_string(index=False)
)