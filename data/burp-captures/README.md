# Burp Suite Traffic Interception Captures

## Overview

Dynamic analysis was performed using Burp Suite Proxy to intercept network traffic from the 20 Android browsers.

## Captures

Each capture includes:
- HTTP/HTTPS request/response pairs
- Certificate validation behavior
- Cleartext vs encrypted traffic identification
- Domain destinations

## Key Findings from Burp Suite

- Multiple browsers allow cleartext HTTP traffic
- Certificate validation gaps identified in several browsers
- 2 apps allow cleartext to specific domains (avast.com and CDN domains)

## Capture Format

Captures are stored as Burp Suite project files (.burp) and exported HTTP history logs.