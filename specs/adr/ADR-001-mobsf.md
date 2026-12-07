# Architecture Decision Records

## ADR-001: Use MobSF for Static Analysis

### Status
Accepted

### Context
We needed a tool to perform static analysis on 20 Android APKs. Options included MobSF, APKLeaks, AndroGuard, and QARK.

### Decision
Use MobSF (Mobile Security Framework) for static analysis.

### Rationale
- Comprehensive coverage of OWASP Mobile Top 10
- Generates structured JSON and HTML reports
- Active community and regular updates
- Easy to integrate into CI/CD pipelines
- Provides risk scoring for each application

### Consequences
- Generated many false positives requiring manual JADX-GUI validation
- Limited remediation guidance
- Static analysis only (no runtime behavior)

---

## ADR-002: Use JADX-GUI for False Positive Reduction

### Status
Accepted

### Context
MobSF generated 22+ spurious SQL injection findings. We needed a way to manually validate findings.

### Decision
Use JADX-GUI for manual decompilation and source code inspection.

### Rationale
- Produces readable Java source code from APKs
- Allows tracing of method calls and variable usage
- Enables distinction between hardcoded queries and user-controlled input
- Free and open-source

### Consequences
- Manual process, time-consuming
- Eliminated 22 false positives
- Increased confidence in remaining findings

---

## ADR-003: Use Burp Suite for Dynamic Analysis

### Status
Accepted

### Context
Static analysis alone cannot confirm network-level vulnerabilities. We needed dynamic analysis for M5 (Insecure Communication).

### Decision
Use Burp Suite Proxy to intercept and analyze network traffic.

### Rationale
- Industry standard for web application security testing
- Can intercept HTTPS traffic with custom CA certificate
- Clear visibility into cleartext vs encrypted traffic
- Validates certificate validation behavior

### Consequences
- Requires device/emulator setup with proxy configuration
- Limited to browsers that can be configured to use proxy
- Time-intensive manual testing

---

## ADR-004: Map Findings to OWASP Mobile Top 10 + MASVS + CWE

### Status
Accepted

### Context
Findings needed to be mapped to recognized security frameworks for academic rigor and industry relevance.

### Decision
Use OWASP Mobile Top 10 (2024) as primary taxonomy, with MASVS controls and CWE references.

### Rationale
- OWASP Mobile Top 10 is widely recognized in industry
- MASVS provides specific verification requirements
- CWE provides standardized weakness enumeration
- Enables cross-referencing with other security research

### Consequences
- Six categories analyzed: M4, M5, M6, M8, M9, M10
- Some findings overlap multiple categories
- Requires careful mapping documentation