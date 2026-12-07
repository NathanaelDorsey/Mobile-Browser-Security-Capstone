# Mobile Browser Security Capstone

A 14-week, 6-person capstone project evaluating the security and privacy posture of 20 Android web browsers.

## Overview

This repository contains all artifacts from a mobile web browser security research project conducted at St. John's University, New York. The project evaluated 20 Android web browsers using static analysis via MobSF, dynamic analysis via Burp Suite, and manual validation via JADX-GUI. Findings were mapped to OWASP Mobile Top 10 (M4, M5, M6, M8, M9, M10) and MASVS controls with CWE mapping.

## Repository Structure

```
Mobile-Browser-Security-Capstone/
├── README.md                      # This file
├── docs/
│   ├── paper/                     # LaTeX research paper (IEEE/Springer style)
│   │   ├── main.tex               # Main paper file
│   │   ├── references.bib         # 40 references
│   │   ├── svproc.cls             # Springer proceedings class
│   │   ├── sections/              # Paper sections (abstract, intro, methodology, findings, etc.)
│   │   └── images/                # Paper figures and charts
│   ├── slides/                    # Team presentation slides
│   ├── prisma/                    # PRISMA flow diagram and methodology
│   ├── methodology/               # Detailed methodology documentation
│   └── findings/                  # Findings summaries and visualizations
├── data/
│   ├── raw/                       # Raw data collection (Drafts I-III)
│   ├── mobsf-reports/             # MobSF static analysis reports for all 20 APKs
│   ├── jadx-validation/           # JADX-GUI false positive reduction logs
│   ├── burp-captures/             # Burp Suite traffic interception captures
│   └── charts/                    # M8/M9/M10 results tables and visualizations
├── src/
│   ├── analysis-scripts/          # Data processing and analysis scripts
│   ├── mobsf-pipeline/            # MobSF pipeline setup and automation
│   └── validation-tools/          # JADX-GUI validation helper tools
├── specs/
│   ├── epics/                     # Epic capsules and task definitions
│   ├── requirements/              # Requirements documentation
│   ├── adr/                       # Architecture decision records
│   ├── tech-architecture/         # Technical architecture documents
│   └── bugs/                      # Bug registry
└── .github/
    └── workflows/                 # CI/CD workflows
```

## Key Findings

| OWASP Category | Finding | Affected Browsers |
|---------------|---------|-------------------|
| M8 – Security Misconfigurations | 95% affected (19/20); Chrome only clean; Yandex highest (72 findings); Janus in 35% | 19/20 |
| M9 – Insecure Storage | 126 findings across all 20 browsers; logs, external storage, hardcoded secrets, temp files, unencrypted SQLite | 20/20 |
| M10 – Weak Cryptography | SHA-1/MD5 in Avast; CBC padding oracle risk in Opera | All |
| M6 – Excessive Permissions | Trackers, clipboard access, IP disclosure across all browsers | 20/20 |
| M5 – Network Security | Cleartext HTTP, cert validation gaps; validated via Burp Suite | Multiple |
| M4 – Code Injection | SQLi via raw SQLite (Dolphin Browser); WebView addJavascriptInterface risks; 22 false positives eliminated | Multiple |

## Recommendations

- Chrome & Firefox Focus as most secure browsers for Android
- MASVS-STORAGE baseline in CI/CD pipelines
- Parameterized queries for all database operations
- Encrypted SQLite (SQLCipher) for sensitive data
- Logging sanitization to prevent PII/secret leakage
- Regular MobSF scanning in release pipeline

## Deliverables

- 34-page IEEE-style research paper (40 references) — `docs/paper/main.tex`
- Raw data collection with charts (Drafts I-III → Final) — `data/raw/`
- M8/M9/M10 results tables and visualizations — `data/charts/`
- PRISMA flow diagram — `docs/prisma/`
- Team presentation slides — `docs/slides/`
- GitHub repository with all artifacts — this repo

## Methodology

**PRISMA 2020 systematic review framework:**
- Search terms: "private browser", "chromium browser" on Google Play & APKPure
- 215 initial records → 160 after deduplication → 50 screened → 20 final

**Static analysis:** MobSF on all 20 APKs; generated reports documenting package name, version, ratings, MobSF score

**Dynamic analysis:** Burp Suite traffic interception

**Manual false-positive reduction:** JADX-GUI source code validation; eliminated 22 spurious SQLi findings (execSQL/rawQuery with hardcoded/local variables)

## Building the Paper

The paper is written in LaTeX using the Springer `svproc` class. A compiled PDF is committed to `docs/paper/main.pdf` for easy viewing on GitHub.

### Compile locally

From the repository root:

```bash
cd docs/paper
pdflatex -interaction=nonstopmode main.tex
bibtex main.aux
pdflatex -interaction=nonstopmode main.tex
pdflatex -interaction=nonstopmode main.tex
```

This produces `docs/paper/main.pdf` (34 pages, IEEE/Springer style).

**On Bazzite/Kinoite in a distrobox** (optional):

```bash
distrobox enter <box-name> -- bash -c "
cd /run/host/var/home/viper/Mobile-Browser-Security-Capstone/docs/paper
pdflatex -interaction=nonstopmode main.tex
bibtex main.aux
pdflatex -interaction=nonstopmode main.tex
pdflatex -interaction=nonstopmode main.tex
"
```

### Required LaTeX packages

Install in your distrobox:

```bash
sudo apt-get install -y \
  texlive-base \
  texlive-latex-base \
  texlive-latex-recommended \
  texlive-latex-extra \
  texlive-bibtex-extra
```

- `svproc.cls` — included in `docs/paper/`
- `references.bib` — 40 references, included in `docs/paper/`

## License

Academic research project — St. John's University