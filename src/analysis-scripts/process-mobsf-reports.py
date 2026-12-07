#!/usr/bin/env python3
"""
MobSF Pipeline Analysis Script

Processes MobSF JSON reports for all 20 Android browser APKs,
categorizes findings by OWASP Mobile Top 10, and generates summary CSV.
"""

import json
import csv
import os
import sys
from pathlib import Path
from typing import Dict, List, Any

REPORTS_DIR = Path("data/mobsf-reports")
OUTPUT_CSV = Path("data/charts/browser-findings-summary.csv")

# OWASP category keyword mappings
CATEGORY_KEYWORDS = {
    "M4": ["sql injection", "execsql", "rawquery", "javascriptinterface", "input validation"],
    "M5": ["cleartext", "http", "certificate", "ssl", "tls", "network", "hostnameverifier"],
    "M6": ["tracker", "clipboard", "permission", "location", "pii", "privacy"],
    "M8": ["exported", "debuggable", "webview", "janus", "component", "manifest"],
    "M9": ["external storage", "sqlite", "hardcoded", "secret", "log", "temp file", "world-readable"],
    "M10": ["sha-1", "md5", "cbc", "ecb", "cipher", "message digest", "securerandom", "cryptography"],
}


def categorize_finding(finding: str) -> List[str]:
    """Categorize a finding into OWASP Mobile Top 10 categories."""
    finding_lower = finding.lower()
    categories = []
    for cat, keywords in CATEGORY_KEYWORDS.items():
        if any(kw in finding_lower for kw in keywords):
            categories.append(cat)
    return categories


def process_report(report_path: Path) -> Dict[str, Any]:
    """Process a single MobSF JSON report."""
    with open(report_path) as f:
        data = json.load(f)

    result = {
        "browser": report_path.parent.name,
        "package_name": data.get("package_name", ""),
        "version": data.get("version_name", ""),
        "mobsf_score": data.get("score", 0),
        "risk_rating": data.get("risk_rating", "Unknown"),
        "findings": [],
    }

    # Extract findings and categorize
    for finding in data.get("findings", []):
        finding_text = finding.get("title", "") + " " + finding.get("description", "")
        cats = categorize_finding(finding_text)
        result["findings"].append({
            "title": finding.get("title", ""),
            "categories": cats,
            "severity": finding.get("severity", "Unknown"),
        })

    # Count findings per category
    for cat in ["M4", "M5", "M6", "M8", "M9", "M10"]:
        result[f"{cat.lower()}_count"] = sum(
            1 for f in result["findings"] if cat in f["categories"]
        )

    return result


def main():
    results = []

    for report_dir in sorted(REPORTS_DIR.iterdir()):
        report_file = report_dir / "mobsf-report.json"
        if report_file.exists():
            try:
                result = process_report(report_file)
                results.append(result)
                print(f"Processed: {result['browser']}")
            except Exception as e:
                print(f"Error processing {report_dir}: {e}", file=sys.stderr)

    # Write CSV
    if results:
        fieldnames = [
            "browser", "package_name", "version", "mobsf_score", "risk_rating",
            "m4_count", "m5_count", "m6_count", "m8_count", "m9_count", "m10_count",
        ]
        with open(OUTPUT_CSV, "w", newline="") as f:
            writer = csv.DictWriter(f, fieldnames=fieldnames)
            writer.writeheader()
            for r in results:
                writer.writerow({k: r.get(k, "") for k in fieldnames})

        print(f"\nSummary written to {OUTPUT_CSV}")
        print(f"Total browsers processed: {len(results)}")


if __name__ == "__main__":
    main()