# Key Findings Summary

## M8 — Security Misconfigurations

**95% of browsers affected (19/20)**

### Findings
- Google Chrome: 0 findings (only clean browser)
- Yandex Browser: 72 findings (highest)
- Phoenix, Microsoft Edge, Samsung Internet, Opera, UC Browser: multiple findings each
- Vivaldi Browser: 1 finding

### Issue Types
- Exported activities/services/receivers without permission enforcement
- Janus vulnerability: 35% (7 of 20 browsers)
- Debuggable builds enabled in production
- Unsafe WebView settings (setJavaScriptEnabled, setAllowFileAccess)

### CWEs
- CWE-926: Improper Export of Android Application Components
- CWE-749: Exposed Dangerous Method or Function
- CWE-494: Janus Vulnerability

### MASVS
- MASVS-PLATFORM-2

---

## M9 — Insecure Data Storage

**126 findings across all 20 browsers**

### Findings by Browser
- Cake, Opera, Phoenix, UC Browser: 8 findings each (highest)
- DuckDuckGo, Edge, OrNet, Samsung, Web, Yandex: 7 findings each
- Avast Secure Browser, BROWSER, Private Browser, Browser: 6 findings each
- Brave, Vivaldi, FOSS, Dolphin, Firefox: 5 findings each
- Chrome: 4 findings (lowest)

### Issue Types
- Sensitive data in system logs (all browsers)
- Data on external storage (all browsers)
- Hardcoded secrets in files (17-18 browsers)
- Sensitive data in temp files (17-18 browsers)
- Unencrypted SQLite (all browsers)
- World-readable storage (7 browsers)
- World-writable storage (5 browsers)

### CWEs
- CWE-922: Insecure Storage of Sensitive Information
- CWE-312: Cleartext Storage of Sensitive Information
- CWE-532: Insertion of Sensitive Information into Log File
- CWE-276: Incorrect Default Permissions

### MASVS
- MASVS-STORAGE-1, MASVS-STORAGE-2, MASVS-STORAGE-3

---

## M10 — Weak Cryptography

### Findings
- Avast Secure Browser: SHA-1 and MD5 hashing (collision vulnerabilities)
- Opera Web Browser: CBC mode with PKCS5 padding (padding oracle risk)

### Validation
- Cipher.getInstance() — checked for weak cipher modes
- MessageDigest — checked for SHA-1/MD5 usage
- SecureRandom — checked for insecure random number generation

### CWEs
- CWE-327: Use of Broken or Risky Cryptographic Algorithm
- CWE-328: Use of Weak Hash

### MASVS
- MASVS-CRYPTO-1

---

## M6 — Inadequate Privacy Controls

**All 20 browsers affected**

### Findings
- Excessive permissions: cameras, microphones, location, external storage
- Trackers and advertising identifiers (including privacy-focused browsers)
- Clipboard access: passwords, auth tokens, PII
- Cleartext HTTP traffic exposing IP addresses
- Insecure storage: world-readable files, sensitive logging, enabled backups
- Exported components without access controls

### CWEs
- Mapped to MASVS-PRIVACY requirements

---

## M5 — Insecure Communication

### Findings
- Cleartext HTTP traffic
- Certificate validation gaps
- "Full Internet Access" permission flagged (false positive — needed for browser function)
- "Permits Cleartext Traffic to All Domains" flagged (false positive — HTTP fallback)
- 2 apps allow cleartext to specific domains (avast.com and CDN domains)

### Validation
- Burp Suite traffic interception confirmed cleartext transmission
- JADX-GUI validated SSL pinning and certificate handling

### CWEs
- CWE-319: Cleartext Transmission of Sensitive Information
- CWE-295: Improper Certificate Validation

### MASVS
- MASVS-NETWORK-1

---

## M4 — Insufficient Input/Output Validation

### Findings
- Dolphin Browser: SQL injection via raw SQLite (CWE-89)
- WebView addJavascriptInterface risks (CWE-749)
- 22 false positives eliminated (execSQL/rawQuery with hardcoded/local variables)

### Validation
- JADX-GUI manual source code review
- Distinguished benign hardcoded queries from user-controlled injection

### CWEs
- CWE-89: Improper Neutralization of Special Elements in SQL Command
- CWE-749: Exposed Dangerous Method or Function

### MASVS
- MASVS-CODE-4