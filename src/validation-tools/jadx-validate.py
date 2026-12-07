#!/usr/bin/env python3
"""
JADX-GUI False Positive Validation Script

Validates MobSF findings by checking if flagged code paths
use user-controlled input or hardcoded/local variables.
"""

import json
import csv
import sys
from pathlib import Path
from typing import Dict, List

VALIDATION_LOG = Path("data/jadx-validation/validation-log.csv")

# Patterns that indicate false positives
FALSE_POSITIVE_PATTERNS = [
    r"execSQL\s*\(\s*[\"']",  # execSQL with string literal
    r"rawQuery\s*\(\s*[\"']",  # rawQuery with string literal
    r"String\s+\w+\s*=\s*[\"']",  # Local string variable
]


def validate_finding(finding: Dict, jadx_output: str) -> Dict:
    """Validate a single finding using JADX-GUI output."""
    is_false_positive = False
    reason = ""

    # Check if finding uses hardcoded/local variables
    for pattern in FALSE_POSITIVE_PATTERNS:
        import re
        if re.search(pattern, jadx_output, re.IGNORECASE):
            is_false_positive = True
            reason = f"Hardcoded/local variable detected: {pattern}"
            break

    return {
        "finding_id": finding.get("id", ""),
        "title": finding.get("title", ""),
        "is_false_positive": is_false_positive,
        "validation_reason": reason,
        "validated_with": "JADX-GUI",
    }


def main():
    # This script is a template - actual JADX-GUI integration
    # requires the JADX-GUI CLI or API
    print("JADX-GUI Validation Script")
    print("Run JADX-GUI manually on each APK and record results in validation-log.csv")
    print(f"Validation log template: {VALIDATION_LOG}")


if __name__ == "__main__":
    main()