# Browser Analysis Dataset

This directory contains the raw data collected during the 14-week capstone project.

## Data Drafts

- **Draft I:** Initial MobSF scan results for all 20 APKs
- **Draft II:** Deduplicated and screened results after JADX-GUI validation
- **Draft III:** Final validated results with false positives removed
- **Final:** Complete dataset with all findings mapped to OWASP MASVS and CWE

## Browser List (20 analyzed)

1. Avast Secure Browser
2. Brave Browser
3. BROWSER
4. Cake Browser
5. Chrome
6. Dolphin Browser
7. DuckDuckGo
8. Edge
9. Firefox
10. FOSS Browser
11. Opera
12. OrNet Browser
13. Phoenix Browser
14. Private Browser
15. Samsung Internet
16. UC Browser
17. Vivaldi Browser
18. Web Browser
19. Yandex Browser
20. Browser (additional)

## Data Fields

Each browser record includes:
- Package name
- Developer
- Version
- Google Play rating
- MobSF security score
- MobSF risk rating
- M4 findings count
- M5 findings count
- M6 findings count
- M8 findings count
- M9 findings count
- M10 findings count
- Total findings
- False positives eliminated
- Janus vulnerability (Y/N)
- Debuggable build (Y/N)
- Exported components count

## File Format

Raw data is stored as CSV and JSON files. See `data/raw/browsers.csv` for the complete dataset.