# MobSF Static Analysis Reports

This directory contains MobSF static analysis reports for all 20 Android browser APKs.

## Report Structure

Each browser has a corresponding report directory containing:
- `mobsf-report.json` — Raw MobSF JSON output
- `mobsf-summary.md` — Human-readable summary
- `findings.csv` — Categorized findings by OWASP category

## Browser Reports

| Browser | Package Name | MobSF Score | Risk Rating |
|---------|-------------|-------------|-------------|
| Chrome | com.android.chrome | TBD | Low |
| Firefox | org.mozilla.firefox | TBD | Low |
| Brave | com.brave.browser | TBD | Low |
| ... | ... | ... | ... |

## Running MobSF

See `src/mobsf-pipeline/README.md` for pipeline setup and automation instructions.

## False Positive Reduction

22 spurious SQLi findings were eliminated through JADX-GUI manual validation.
See `data/jadx-validation/README.md` for details.