# Analysis Methodology

## Static Analysis (MobSF)

All 20 Android browser APKs were analyzed using the Mobile Security Framework (MobSF).

### Pipeline
1. APK files obtained for each of the 20 selected browsers
2. Each APK uploaded to MobSF platform for static analysis
3. Results documented in a spreadsheet containing:
   - Package name
   - Developer information
   - Version
   - Ratings
   - MobSF report rating and score
4. High-risk categories targeted for focused validation

### Tools
- MobSF (Mobile Security Framework)
- JADX-GUI (for manual code inspection and false positive reduction)
- Burp Suite Proxy (for dynamic traffic interception)

## Category Breakdown

Six OWASP Mobile Top 10 categories were analyzed:

| Category | OWASP ID | Focus | Lead |
|----------|----------|-------|------|
| Category #1 | M10 | Insufficient Cryptography | Monique Crowther |
| Category #2 | M6 | Inadequate Privacy Controls | Samuel Thamrin |
| Category #3 | M8 | Security Misconfigurations | Nathanael Dorsey |
| Category #4 | M5 | Insecure Communication | Joeal James |
| Category #5 | M4 | Insufficient Input/Output Validation | Augustine Ibeh |
| Category #6 | M9 | Insecure Data Storage | Oscar Xu |

## False Positive Reduction

MobSF generates many false positives, particularly:
- SQL injection via execSQL/rawQuery with hardcoded/local variables (22 eliminated)
- Network permissions flagged as insecure but needed for browser functionality
- Cleartext traffic flags for HTTP fallback

Manual validation using JADX-GUI:
- Traced findings back to source code
- Confirmed whether flagged code paths were actually used in security-sensitive contexts
- Distinguished between benign implementations and actual vulnerabilities

## Dynamic Analysis

Burp Suite Proxy was used to intercept app traffic during runtime to confirm:
- Whether sensitive data is sent in clear text
- Certificate validation issues
- Insecure API endpoints

## MASVS Controls

Each finding was mapped to MASVS controls:
- MASVS-CRYPTO-1 (M10)
- MASVS-PRIVACY (M6)
- MASVS-PLATFORM-2 (M8)
- MASVS-NETWORK-1 (M5)
- MASVS-CODE-4 (M4)
- MASVS-STORAGE-1 (M9)

## CWE Mapping

| CWE | Description | Category |
|-----|-------------|----------|
| CWE-89 | SQL Injection | M4 |
| CWE-276 | Incorrect Default Permissions | M9 |
| CWE-295 | Improper Certificate Validation | M5 |
| CWE-312 | Cleartext Storage of Sensitive Information | M9 |
| CWE-319 | Cleartext Transmission of Sensitive Information | M5 |
| CWE-327 | Use of Broken/Risky Cryptographic Algorithm | M10 |
| CWE-328 | Use of Weak Hash | M10 |
| CWE-494 | Janus Vulnerability | M8 |
| CWE-532 | Insertion of Sensitive Information into Log File | M9 |
| CWE-749 | Exposed Dangerous Method or Function | M4, M8 |
| CWE-922 | Insecure Storage of Sensitive Information | M9 |
| CWE-926 | Improper Export of Android Application Components | M8 |