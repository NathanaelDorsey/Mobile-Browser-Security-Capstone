# Bug Registry

This directory tracks bugs and issues identified during the project.

## Format

Each bug is tracked as a YAML file: `specs/bugs/BUG-XXX.md`

## Bug Categories

- Analysis bugs (data collection, processing)
- False positive classification errors
- Paper writing issues
- Tooling issues (MobSF, JADX-GUI, Burp Suite)

## Example Entry

```
Bug ID: BUG-001
Title: MobSF false positive - execSQL with hardcoded query
Category: Analysis
Severity: Medium
Status: Resolved
Resolution: Validated with JADX-GUI, classified as false positive
Browser: Dolphin Browser
Date Resolved: Week 9