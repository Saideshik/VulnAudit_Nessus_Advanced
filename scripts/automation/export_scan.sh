#!/usr/bin/env bash
# Placeholder: Export latest Nessus scan by ID and save to data/samples
set -euo pipefail
SCAN_ID=${1:-123}
OUT=${2:-data/samples/export.nessus}
echo "Exporting scan $SCAN_ID to $OUT (stub). Use src/nessus_api/tenable_api.py in Python instead."
