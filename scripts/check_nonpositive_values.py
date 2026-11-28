
from pathlib import Path
import pandas as pd

PROJECT_DIR = Path(__file__).resolve().parent.parent

DATA_FILE = PROJECT_DIR / "results" / "filtered_expression_matrix.csv"

expression = pd.read_csv(DATA_FILE, index_col=0)

nonpositive_mask = (expression <= 0).any(axis=1)

affected_probes = expression[nonpositive_mask]
valid_probes = expression[~nonpositive_mask]

print("Total probes:", len(expression))
print("Probes with zero or negative values:", len(affected_probes))
print("Probes with all positive values:", len(valid_probes))
print("Non-positive measurements:", int((expression <= 0).sum().sum()))

print("\nMinimum positive value:",
      expression[expression > 0].min().min())
