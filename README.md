# VulnAudit — Nessus Advanced Web & Network Vulnerability Assessment

**Goal:** A complete, portfolio‑ready Nessus project that goes beyond a basic scan. It includes **scan policy templates, automation helpers, result parsing, markdown/PDF reporting, SLA tracking, and remediation playbooks** with mappings to **OWASP ASVS, CIS Controls, and NIST 800‑53**.

> Upload this repo to GitHub now; implement and swap placeholders with your real results later.

## ✨ Highlights
- **Nessus/Tenable automation** stubs (export scans, pull reports)
- **Parser** to convert `.nessus` XML → clean CSV/JSON + auto‑generated markdown report
- **Remediation guides** for SSL/TLS & HSTS with config snippets (nginx/Apache)
- **Policy templates** (SSL hardening, Auth headers, Basic Web)
- **Compliance maps** (OWASP ASVS, CIS v8, NIST 800‑53)
- **Dashboards**: JSON outline for Grafana/Power BI KPIs (fix rate, SLA)

## 📦 Structure
```
src/
  nessus_api/               # API client stubs (pull/export scans)
  parse/                    # .nessus → CSV/JSON parser
  report/                   # Markdown/HTML report generator (Jinja2)
  policies/                 # Nessus policy templates (XML)
  checks/                   # SSL/TLS manual checks & curl/OpenSSL commands
  remediation/              # Fix guides + config snippets
  automation/               # Batch export/import helpers
scripts/
  setup/                    # Install & usage guides
  automation/               # CLI wrappers to export/parse/report
data/
  samples/                  # Example .nessus & CSV output
dashboards/                 # KPI dashboard model (JSON outline)
docs/
  compliance/               # OWASP/CIS/NIST mapping sheets
```

## 🚀 Quick Start
1. Export a `.nessus` file from Nessus → drop into `data/samples/`.
2. Run parser → generate CSV/JSON:
   ```bash
   python src/parse/nessus_to_csv.py data/samples/my_scan.nessus -o data/samples/out
   ```
3. Build a Markdown report:
   ```bash
   python src/report/generate_report.py --csv data/samples/out/findings.csv --meta docs/engagement_meta.json --out docs/Assessment_Report.md
   ```
4. (Optional) Convert to PDF using `pandoc` or your Markdown editor.

## 📊 KPIs to Track
- Findings by severity (Critical/High/Med/Low/Info)
- % remediated by due date (SLA)
- Time‑to‑Fix (TTF) per severity
- Top recurring categories (SSL/TLS, headers, outdated libs)

## 🔐 Scope & Methodology
- Authenticated/unauthenticated scans
- Confirm SSL/TLS settings (protocols, ciphers, HSTS)
- Validate headers (HSTS, CSP, X‑Frame‑Options, Referrer‑Policy)
- Manual verification for critical findings

## 📚 Frameworks
- **OWASP ASVS v4.0** (V2, V9, V14)
- **CIS Controls v8** (2, 4, 7, 12, 16)
- **NIST 800‑53** (RA‑5, SI‑2, CM‑7)

MIT Licensed. Replace placeholders with your real artifacts when you run the project.
