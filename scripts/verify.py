#!/usr/bin/env python3
"""Validate all CSV datasets in data/ for schema integrity and Tier-1 sourcing."""
import csv
import sys
from pathlib import Path

DATA_DIR = Path(__file__).resolve().parent.parent / "data"
REQUIRED_NON_EMPTY_SKIP = {"archive_url"}
INT_COLUMNS = {"base_grant_usd", "matching_pledge_usd", "amount_usd"}
DISCOURAGED_DOMAINS = ("wikipedia.org",)

errors = []
warnings = []

for csv_path in sorted(DATA_DIR.glob("*.csv")):
    with open(csv_path, "r", encoding="utf-8", newline="") as f:
        reader = csv.DictReader(f)
        rows = list(reader)
        if not rows:
            errors.append(f"{csv_path.name}: file has 0 rows")
            continue
        if "primary_source_url" not in (reader.fieldnames or []):
            errors.append(f"{csv_path.name}: missing primary_source_url column")
            continue
        for idx, row in enumerate(rows, start=2):
            for col, val in row.items():
                if col in REQUIRED_NON_EMPTY_SKIP:
                    continue
                if val is None or val.strip() == "":
                    errors.append(f"{csv_path.name}:{idx}: empty required field '{col}'")
                if col in INT_COLUMNS and val is not None:
                    if not val.strip().isdigit():
                        errors.append(f"{csv_path.name}:{idx}: non-integer USD value '{val}' in '{col}'")
            url = (row.get("primary_source_url") or "").strip()
            if not url.startswith("https://"):
                errors.append(f"{csv_path.name}:{idx}: primary_source_url must start with https:// ({url})")
            for bad in DISCOURAGED_DOMAINS:
                if bad in url:
                    warnings.append(f"{csv_path.name}:{idx}: discouraged secondary domain '{bad}' ({url})")
    print(f"OK  {csv_path.name}: {len(rows)} rows validated")

if warnings:
    print("\nWARNINGS:")
    for w in warnings:
        print(f"  - {w}")

if errors:
    print("\nERRORS:")
    for e in errors:
        print(f"  - {e}")
    sys.exit(1)

print("\nAll datasets passed validation.")
