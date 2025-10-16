#!/usr/bin/env python3
"""Convert .nessus XML to tidy CSV/JSON for analysis and reporting."""
import argparse, csv, json, xml.etree.ElementTree as ET
from pathlib import Path

def parse_nessus(path):
    tree = ET.parse(path)
    root = tree.getroot()
    ns = {}
    out = []
    for report in root.findall("Report"):
        for host in report.findall("ReportHost"):
            host_name = host.attrib.get("name")
            host_props = {hp.attrib.get('name'): hp.text for hp in host.findall("HostProperties/tag")}
            for item in host.findall("ReportItem"):
                row = {
                    "host": host_name,
                    "ip": host_props.get("host-ip"),
                    "os": host_props.get("operating-system"),
                    "port": item.attrib.get("port"),
                    "svc": item.attrib.get("svc_name"),
                    "plugin_id": item.attrib.get("pluginID"),
                    "plugin_name": item.attrib.get("pluginName"),
                    "severity": item.attrib.get("severity"),
                    "risk_factor": (item.findtext("risk_factor") or ""),
                    "cvss_base": (item.findtext("cvss_base_score") or item.findtext("cvss3_base_score") or ""),
                    "description": (item.findtext("description") or "").strip(),
                    "solution": (item.findtext("solution") or "").strip(),
                    "see_also": (item.findtext("see_also") or "").strip(),
                    "cve": (item.findtext("cve") or "").strip(),
                    "plugin_output": (item.findtext("plugin_output") or "").strip(),
                }
                out.append(row)
    return out

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("nessus", help="Path to .nessus file")
    ap.add_argument("-o", "--outdir", default="data/samples/out", help="Output directory")
    args = ap.parse_args()
    rows = parse_nessus(args.nessus)
    Path(args.outdir).mkdir(parents=True, exist_ok=True)
    # CSV
    csv_path = Path(args.outdir) / "findings.csv"
    with open(csv_path, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0].keys()) if rows else [])
        if rows: w.writeheader()
        w.writerows(rows)
    # JSON
    json_path = Path(args.outdir) / "findings.json"
    with open(json_path, "w", encoding="utf-8") as f:
        json.dump(rows, f, indent=2)
    print(f"Wrote {csv_path} and {json_path}")

if __name__ == "__main__":
    main()
