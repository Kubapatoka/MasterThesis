#!/usr/bin/env python3
"""Merge timestamped accuracy CSVs from AccuracyResults/raw into merged/."""

from __future__ import annotations

import csv
from pathlib import Path

ROOT = Path(__file__).resolve().parent
RAW = ROOT / "raw"
MERGED = ROOT / "merged"

PREFIXES = {
    "ConnectivityTestResults_": "connectivity_merged.csv",
    "DistributivityTestResults_": "distributivity_merged.csv",
    "EliminationTestResults_": "elimination_merged.csv",
}


def merge_group(prefix: str, out_name: str) -> int:
    files = sorted(RAW.glob(f"{prefix}*.csv"))
    if not files:
        print(f"No files for {prefix}")
        return 0

    MERGED.mkdir(parents=True, exist_ok=True)
    out_path = MERGED / out_name
    header = None
    rows: list[list[str]] = []
    for path in files:
        with path.open(newline="", encoding="utf-8") as f:
            reader = csv.reader(f)
            file_header = next(reader, None)
            if file_header is None:
                continue
            if header is None:
                header = file_header
            elif file_header != header:
                raise SystemExit(f"Header mismatch in {path}\n{file_header}\nvs\n{header}")
            for row in reader:
                if row:
                    rows.append(row)

    with out_path.open("w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(header)
        writer.writerows(rows)

    print(f"Wrote {out_path} ({len(rows)} rows from {len(files)} files)")
    return len(rows)


def main() -> None:
    if not RAW.exists():
        raise SystemExit(f"Missing {RAW}")
    total = 0
    for prefix, out_name in PREFIXES.items():
        total += merge_group(prefix, out_name)
    print(f"Done. Total rows: {total}")


if __name__ == "__main__":
    main()
