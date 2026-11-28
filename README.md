# Capstone Project: Public Dataset Analysis

## Differential Gene Expression Analysis in Type 2 Diabetes

### 1. Project Overview

This project investigates gene-expression differences between pancreatic beta-cell-enriched tissue samples from individuals with type 2 diabetes and non-diabetic controls.

The analysis uses the publicly available GSE20966 dataset from the NCBI Gene Expression Omnibus (GEO).

### 2. Biological Question

Which genes show statistically significant differences in expression between pancreatic beta-cell-enriched tissue samples from individuals with type 2 diabetes and non-diabetic controls?

### 3. Dataset Information

- **Dataset:** GSE20966
- **Platform:** GPL1352
- **Organism:** Homo sapiens
- **Total samples:** 20
- **Control samples:** 10
- **Diabetes samples:** 10
- **Original measurements:** Processed dCHIP microarray signal values

Dataset: https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE20966

### 4. Tools and Technologies

- Python
- Pandas
- NumPy
- SciPy
- Statsmodels
- Matplotlib
- VS Code
- NCBI GEO

### 5. Analysis Workflow

1. Dataset inspection and metadata review.
2. Sample identification and grouping.
3. Quality control and missing-value assessment.
4. Investigation of extreme measurements.
5. Exploratory probe filtering.
6. Log2 transformation of retained positive measurements.
7. Welch's t-test for differential expression.
8. Benjamini–Hochberg multiple-testing correction.
9. Volcano plot generation.
10. Probe annotation using GPL1352.
11. Gene-level summary and biological interpretation.
12. Documentation of limitations and confounding factors.

### 6. Key Results

- Probes tested: 60,953
- Statistically significant probes: 25
- Higher-expression probes: 11
- Lower-expression probes: 14
- Annotated significant probes: 19
- Unique annotated gene symbols: 18
- Unmatched probes: 6

The significance threshold was an adjusted p-value below 0.05.

### 7. Important Findings

Some annotated genes showing expression differences included:

- FXYD3
- MDFIC
- SOCS3
- SLC2A2
- ZKSCAN3
- PCOLCE2

These findings represent exploratory associations and require further biological validation.

### 8. Project Structure

```text
Capstone-Public-Dataset-Analysis/
│
├── data/
│   ├── GSE20966_series_matrix.txt
│   └── GPL1352_platform.txt
│
├── scripts/
│   ├── inspect_dataset.py
│   ├── run_analysis.py
│   ├── check_expression_distribution.py
│   ├── check_nonpositive_values.py
│   ├── transform_expression.py
│   ├── differential_expression.py
│   ├── plot_differential_expression.py
│   ├── summarize_differential_expression.py
│   ├── inspect_platform.py
│   ├── annotate_significant_probes.py
│   ├── gene_annotation_summary.py
│   └── gene_direction_summary.py
│
├── results/
│   ├── quality_control_report.csv
│   ├── cleaned_expression_matrix.csv
│   ├── filtered_expression_matrix.csv
│   ├── log2_expression_matrix.csv
│   ├── differential_expression_results.csv
│   ├── annotated_significant_probes.csv
│   ├── gene_direction_summary.csv
│   ├── expression_distribution.png
│   └── volcano_plot.png
│
├── report/
│   ├── biological_interpretation.md
│   └── limitations_and_confounders.md
│
└── README.md
```

### 9. Limitations

- Relatively small sample size.
- Exploratory filtering and transformation decisions.
- Potential age, gender and BMI confounding.
- Six significant probes could not be annotated.
- No covariate-adjusted statistical model was performed.
- Findings have not been independently validated.

### 10. Conclusion

This project demonstrates a Python-based exploratory bioinformatics workflow for analysing public gene-expression data.

The analysis identified 25 statistically significant probes and 18 unique annotated genes. The results provide candidates for further investigation into gene-expression differences associated with type 2 diabetes in pancreatic beta-cell-enriched tissue.

The findings should not be interpreted as evidence of causation.

### 11. Reproducibility

The analysis scripts and documented workflow are provided to support reproducibility. The original dataset and GPL1352 platform annotation are publicly available through NCBI GEO.

This is an exploratory analysis and is not a replacement for a complete standard microarray differential-expression workflow.
