"""Tenable/Nessus API client stubs.
Fill in base_url, access_key, secret_key (env vars) and enable methods.
"""
import os, json, time, pathlib, requests

BASE = os.getenv("NESSUS_BASE_URL", "https://localhost:8834")
ACCESS = os.getenv("NESSUS_ACCESS_KEY", "")
SECRET = os.getenv("NESSUS_SECRET_KEY", "")

HEADERS = {
    "X-ApiKeys": f"accessKey={ACCESS}; secretKey={SECRET}",
    "Content-Type": "application/json"
}

def list_scans():
    r = requests.get(f"{BASE}/scans", headers=HEADERS, verify=False)
    r.raise_for_status()
    return r.json()

def export_scan(scan_id, history_id=None, fmt="nessus", out_path="data/samples/export.nessus"):
    # initiate export
    payload = {"format": fmt}
    if history_id is not None:
        payload["history_id"] = history_id
    r = requests.post(f"{BASE}/scans/{scan_id}/export", headers=HEADERS, json=payload, verify=False)
    r.raise_for_status()
    file_id = r.json().get("file")
    # wait until ready
    while True:
        s = requests.get(f"{BASE}/scans/{scan_id}/export/{file_id}/status", headers=HEADERS, verify=False)
        status = s.json().get("status")
        if status == "ready": break
        time.sleep(2)
    # download
    d = requests.get(f"{BASE}/scans/{scan_id}/export/{file_id}/download", headers=HEADERS, verify=False)
    pathlib.Path(out_path).parent.mkdir(parents=True, exist_ok=True)
    with open(out_path, "wb") as f:
        f.write(d.content)
    return out_path
