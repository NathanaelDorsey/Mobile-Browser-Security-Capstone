# PRISMA Flow Diagram

## Visual Flow

```
215 Initial Records
├── 120 from Google Play
└── 95 from APKPure
    ↓
160 After Deduplication
├── 40 duplicates removed
└── 15 removed (broken links, incomplete listings)
    ↓
50 Screened
├── 110 excluded (not security-focused)
└── Titles/descriptions checked for cybersecurity relevance
    ↓
40 Assessed for Eligibility
├── 10 not retrieved (download unavailable / limited info)
└── 50 reports sought for retrieval
    ↓
20 Included in Review
├── 15 excluded (not cybersecurity-focused enough)
└── 5 excluded (incomplete information)
```

## Data Summary

| Stage | Count | Change |
|-------|-------|--------|
| Initial records | 215 | — |
| After deduplication | 160 | −55 |
| After screening | 50 | −110 |
| After eligibility | 40 | −10 |
| **Final included** | **20** | **−20** |

## Image

The PRISMA flow diagram image is located at `docs/paper/images/Prisma.jpg`.