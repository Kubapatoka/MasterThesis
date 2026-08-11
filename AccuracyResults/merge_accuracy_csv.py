#!/usr/bin/env python3
"""Merge timestamped accuracy CSVs from a budget folder's raw/ into merged/."""

from __future__ import annotations

import argparse
import csv
from pathlib import Path

ROOT = Path(__file__).resolve().parent

PREFIXES = {
    "ConnectivityTestResults_": "connectivity_merged.csv",
    "DistributivityTestResults_": "distributivity_merged.csv",
    "EliminationTestResults_": "elimination_merged.csv",
}


def merge_group(raw: Path, merged: Path, prefix: str, out_name: str) -> int:
    files = sorted(raw.glob(f"{prefix}*.csv"))
    if not files:
        print(f"No files for {prefix} in {raw}")
        return 0

    merged.mkdir(parents=True, exist_ok=True)
    out_path = merged / out_name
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
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--budget",
        default="budget_0.1_n4",
        help="Subfolder under AccuracyResults (e.g. budget_0.1_n4, budget_0.5_n5)",
    )
    args = parser.parse_args()
    base = ROOT / args.budget
    raw = base / "raw"
    merged = base / "merged"
    if not raw.exists():
        raise SystemExit(f"Missing {raw}")
    total = 0
    for prefix, out_name in PREFIXES.items():
        total += merge_group(raw, merged, prefix, out_name)
    print(f"Done. Total rows: {total}")


if __name__ == "__main__":
    main()
