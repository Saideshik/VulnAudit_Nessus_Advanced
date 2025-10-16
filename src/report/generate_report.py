#!/usr/bin/env python3
"""Generate a Markdown assessment report from parsed CSV and engagement meta."""
import csv, json, argparse, datetime
from pathlib import Path

TEMPLATE = """# Vulnerability Assessment Report
**Engagement:** {title}  
**Date:** {date}  
**Scope:** {scope}

## Executive Summary
{summary}

## Findings Overview
- Critical: {critical}
- High: {high}
- Medium: {medium}
- Low: {low}
- Informational: {info}

## Detailed Findings
{details}

## Remediation Plan & SLA
- Critical: 7 days
- High: 14 days
- Medium: 30 days
- Low: 60 days
- Informational: backlog
"""

def severity_bucket(r):
    sev = r.get("severity", "0")
    try:
        s = int(sev)
    except:
        s = 0
    # Nessus: 0=Info,1=Low,2=Med,3=High,4=Critical
    return ["info","low","medium","high","critical"][s]

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--csv", required=True)
    ap.add_argument("--meta", required=True, help="JSON with title/scope/summary") 
    ap.add_argument("--out", required=True)
    args = ap.parse_args()
    rows = []
    with open(args.csv, newline="", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    with open(args.meta, encoding="utf-8") as f:
        meta = json.load(f)
    # counts
    counts = {"critical":0,"high":0,"medium":0,"low":0,"info":0}
    details_md = []
    for r in rows:
        bucket = severity_bucket(r)
        counts[bucket] += 1
        details_md.append(f"### {r.get('plugin_name')} (Severity: {bucket.title()})\nHost: {r.get('host')}:{r.get('port')} ({r.get('svc')})\nCVEs: {r.get('cve')}\n\n**Description**\n{r.get('description')}\n\n**Evidence**\n````\n{r.get('plugin_output')}\n````\n\n**Remediation**\n{r.get('solution')}\n\n---\n")
    md = TEMPLATE.format(
        title=meta.get("title","Assessment"),
        date=datetime.date.today().isoformat(),
        scope=meta.get("scope","Web/Net targets"),
        summary=meta.get("summary",""),
        critical=counts["critical"], high=counts["high"], medium=counts["medium"], low=counts["low"], info=counts["info"],
        details="\n".join(details_md) if details_md else "No findings parsed yet."
    )
    Path(args.out).parent.mkdir(parents=True, exist_ok=True)
    Path(args.out).write_text(md, encoding="utf-8")
    print(f"Wrote {args.out}")

if __name__ == "__main__":
    main()
