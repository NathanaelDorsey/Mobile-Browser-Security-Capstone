# JADX-GUI False Positive Reduction

## Overview

MobSF generated numerous false positives that required manual validation using JADX-GUI.

## Results

- **Total false positives eliminated:** 22
- **Primary category:** M4 (SQL Injection via execSQL/rawQuery)
- **Method:** Manual source code validation of flagged findings

## False Positive Categories

1. **execSQL with hardcoded SQL strings** — Queries using string literals, not user input
2. **rawQuery with locally defined variables** — Variables not derived from user input
3. **Network permissions** — "Full Internet Access" flagged but required for browser function
4. **Cleartext traffic** — HTTP fallback flagged but necessary for general web browsing

## Validation Process

1. MobSF flags potential vulnerability
2. JADX-GUI used to decompile APK and inspect Java/Smali source
3. Trace flagged method calls to determine if user-controlled input reaches them
4. Classify as true positive or false positive
5. Document decision in validation log

## Validation Log

See `data/jadx-validation/validation-log.csv` for the complete validation log.