# MobSF Pipeline Setup

## Overview

This directory contains scripts and configuration for the MobSF static analysis pipeline
used to analyze all 20 Android browser APKs.

## Pipeline Steps

1. **APK Collection** — Obtain APK files for all 20 browsers
2. **MobSF Upload** — Upload each APK to MobSF for static analysis
3. **Report Generation** — Generate JSON and HTML reports
4. **Data Extraction** — Extract package name, version, ratings, MobSF score
5. **False Positive Reduction** — JADX-GUI manual validation
6. **Categorization** — Map findings to OWASP Mobile Top 10 categories

## Running the Pipeline

```bash
# Process all MobSF reports
python3 src/analysis-scripts/process-mobsf-reports.py

# Validate false positives with JADX-GUI
python3 src/validation-tools/jadx-validate.py
```

## Output

- `data/charts/browser-findings-summary.csv` — Summary of all findings by browser and category
- `data/jadx-validation/validation-log.csv` — False positive validation log