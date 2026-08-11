#!/usr/bin/env python3
"""Compute accuracy (mean is_found) for 4 approximate variants x 3 TRS rules."""

from __future__ import annotations

import argparse
import csv
from pathlib import Path

ROOT = Path(__file__).resolve().parent

VARIANTS = [
    ("Approximate", "Approximate is_found"),
    ("Approximate advice", "Approximate advice is_found"),
    ("Approximate random check", "Approximate random check is_found"),
    ("Approximate counting heuristic", "Approximate counting heuristic is_found"),
]


def load_rows(path: Path) -> list[dict[str, str]]:
    if not path.exists():
        return []
    with path.open(newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def accuracy(rows: list[dict[str, str]], col: str) -> tuple[float | None, int, int]:
    vals = []
    for r in rows:
        if col not in r or r[col] == "":
            continue
        vals.append(int(float(r[col])))
    if not vals:
        return None, 0, 0
    found = sum(vals)
    return found / len(vals), found, len(vals)


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--budget", default="budget_0.1_n4")
    parser.add_argument(
        "--title",
        default=None,
        help="Title suffix for the markdown summary (default: budget folder name)",
    )
    args = parser.parse_args()

    base = ROOT / args.budget
    merged = base / "merged"
    out = base / "analysis"
    out.mkdir(parents=True, exist_ok=True)

    title = args.title or args.budget
    datasets = {
        "associativity": merged / "connectivity_merged.csv",
        "distributivity": merged / "distributivity_merged.csv",
        "elimination": merged / "elimination_merged.csv",
    }

    summary_rows: list[dict[str, object]] = []
    md_lines = [
        f"# Accuracy summary ({title})",
        "",
        "Accuracy = share of runs with `is_found == 1` (hypothesis confirmed by exact CE search).",
        "",
    ]

    for rule, path in datasets.items():
        rows = load_rows(path)
        md_lines.append(f"## {rule}")
        md_lines.append("")
        md_lines.append(f"Source: `{path.name}` — N = {len(rows)}")
        md_lines.append("")
        md_lines.append("| Variant | Accuracy | Found | N |")
        md_lines.append("|---------|----------|-------|---|")
        if not rows:
            md_lines.append("| _(no data)_ | — | — | 0 |")
            md_lines.append("")
            continue
        for name, col in VARIANTS:
            acc, found, n = accuracy(rows, col)
            if acc is None:
                md_lines.append(f"| {name} | — | — | 0 |")
                summary_rows.append(
                    {"rule": rule, "variant": name, "accuracy": "", "found": 0, "n": 0}
                )
            else:
                md_lines.append(f"| {name} | {acc:.1%} | {found} | {n} |")
                summary_rows.append(
                    {
                        "rule": rule,
                        "variant": name,
                        "accuracy": f"{acc:.6f}",
                        "found": found,
                        "n": n,
                    }
                )
        md_lines.append("")

        state_col = "States in tree automata" if rows and "States in tree automata" in rows[0] else None
        if state_col:
            # Adaptive bins from data range
            states = [int(float(r[state_col])) for r in rows]
            lo_all, hi_all = min(states), max(states)
            mid = (lo_all + hi_all) // 2
            bins = [(lo_all, mid), (mid + 1, hi_all)]
            md_lines.append("### By state bins")
            md_lines.append("")
            for lo, hi in bins:
                if lo > hi:
                    continue
                subset = [r for r in rows if lo <= int(float(r[state_col])) <= hi]
                md_lines.append(f"**States {lo}-{hi}** (N={len(subset)})")
                md_lines.append("")
                if not subset:
                    continue
                md_lines.append("| Variant | Accuracy | Found | N |")
                md_lines.append("|---------|----------|-------|---|")
                for name, col in VARIANTS:
                    acc, found, n = accuracy(subset, col)
                    if acc is None:
                        md_lines.append(f"| {name} | — | — | 0 |")
                    else:
                        md_lines.append(f"| {name} | {acc:.1%} | {found} | {n} |")
                md_lines.append("")

    csv_path = out / "accuracy_summary.csv"
    with csv_path.open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=["rule", "variant", "accuracy", "found", "n"])
        writer.writeheader()
        writer.writerows(summary_rows)

    md_path = out / "accuracy_summary.md"
    md_path.write_text("\n".join(md_lines) + "\n", encoding="utf-8")
    print(f"Wrote {csv_path}")
    print(f"Wrote {md_path}")


if __name__ == "__main__":
    main()
