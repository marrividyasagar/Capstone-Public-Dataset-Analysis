
from pathlib import Path
import pandas as pd
import numpy as np

PROJECT_DIR = Path(__file__).resolve().parent.parent

DATA_FILE = PROJECT_DIR / "results" / "filtered_expression_matrix.csv"
RESULTS_DIR = PROJECT_DIR / "results"

expression = pd.read_csv(DATA_FILE, index_col=0)

# Keep probes with positive measurements in every sample
positive_mask = (expression > 0).all(axis=1)
positive_expression = expression.loc[positive_mask].copy()

# Apply log2 transformation
log_expression = np.log2(positive_expression)

# Save transformed matrix
log_expression.to_csv(
    RESULTS_DIR / "log2_expression_matrix.csv"
)

print("Original probes:", len(expression))
print("Probes retained:", len(log_expression))
print("Probes excluded:", len(expression) - len(log_expression))
print("Log2 transformation completed.")

print("\nTransformed expression summary:")
print(log_expression.describe().round(3))
