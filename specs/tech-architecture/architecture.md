# Technical Architecture

## Analysis Pipeline

```
APK Files → MobSF Static Analysis → JSON Reports → Data Extraction → Categorization → Findings
                                                          ↓
                                                  JADX-GUI Validation → False Positive Removal
                                                          ↓
                                                  Burp Suite Dynamic Analysis → Network Validation
```

## Tool Stack

| Tool | Purpose |
|------|---------|
| MobSF | Static analysis of Android APKs |
| JADX-GUI | Decompilation and manual code inspection |
| Burp Suite | Dynamic traffic interception |
| LaTeX (Overleaf) | Research paper authoring |
| Git/GitHub | Version control and collaboration |

## Data Flow

1. APKs collected from Google Play and APKPure
2. MobSF performs static analysis on each APK
3. Findings extracted and categorized by OWASP Mobile Top 10
4. JADX-GUI used for manual validation and false positive reduction
5. Burp Suite used for dynamic network traffic analysis
6. Results compiled into research paper and visualizations

## Security Controls Mapping

| OWASP Category | MASVS Control | CWE References |
|---------------|---------------|----------------|
| M4 | MASVS-CODE-4 | CWE-89, CWE-749 |
| M5 | MASVS-NETWORK-1 | CWE-319, CWE-295 |
| M6 | MASVS-PRIVACY | Various |
| M8 | MASVS-PLATFORM-2 | CWE-926, CWE-749, CWE-494 |
| M9 | MASVS-STORAGE-1/2/3 | CWE-922, CWE-312, CWE-532, CWE-276 |
| M10 | MASVS-CRYPTO-1 | CWE-327, CWE-328 |