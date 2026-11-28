
from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt

PROJECT_DIR = Path(__file__).resolve().parent.parent

DATA_FILE = PROJECT_DIR / "results" / "filtered_expression_matrix.csv"
RESULTS_DIR = PROJECT_DIR / "results"

expression = pd.read_csv(DATA_FILE, index_col=0)

# Calculate sample-wise medians and ranges
summary = pd.DataFrame({
    "Median": expression.median(),
    "Mean": expression.mean(),
    "Minimum": expression.min(),
    "Maximum": expression.max()
})

print("\nEXPRESSION DISTRIBUTION SUMMARY")
print(summary.to_string())

# Plot expression distributions
plt.figure(figsize=(12, 6))

plt.boxplot(
    [expression[column].dropna() for column in expression.columns],
    labels=expression.columns,
    showfliers=False
)

plt.xticks(rotation=90)
plt.ylabel("Expression intensity")
plt.xlabel("Samples")
plt.title("Expression Distribution Across GSE20966 Samples")
plt.tight_layout()

plt.savefig(
    RESULTS_DIR / "expression_distribution.png",
    dpi=300
)

plt.close()

print("\nExpression distribution plot saved!")
