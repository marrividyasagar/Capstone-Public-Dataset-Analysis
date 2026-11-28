
from pathlib import Path

PROJECT_DIR = Path(__file__).resolve().parent.parent
DATA_FILE = PROJECT_DIR / "data" / "GSE20966_series_matrix.txt"

print("DATASET INSPECTION")
print("=" * 50)

if not DATA_FILE.exists():
    raise FileNotFoundError(f"Dataset not found: {DATA_FILE}")

print(f"File size: {DATA_FILE.stat().st_size / (1024 * 1024):.2f} MB")

with open(DATA_FILE, "r", encoding="utf-8", errors="replace") as file:
    for line in file:
        if line.startswith((
            "!Series_title",
            "!Series_summary",
            "!Sample_title",
            "!Sample_geo_accession",
            "!Sample_characteristics_ch1",
            "!Sample_source_name_ch1",
            "!Sample_platform_id",
            "!series_matrix_table_begin",
            "!series_matrix_table_end"
        )):
            print(line.strip())

print("\nEXPRESSION MATRIX PREVIEW")
print("=" * 50)

with open(DATA_FILE, "r", encoding="utf-8", errors="replace") as file:
    inside_table = False
    row_count = 0

    for line in file:
        line = line.strip()

        if line == "!series_matrix_table_begin":
            inside_table = True
            continue

        if line == "!series_matrix_table_end":
            break

        if inside_table and line:
            row_count += 1

            if row_count <= 6:
                print(line[:500])

print(f"\nTotal expression matrix rows: {row_count}")

print("\nInspection completed.")
