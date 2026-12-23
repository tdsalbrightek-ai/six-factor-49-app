#!/usr/bin/env python3
"""Descriptive V17 vs active V21-M backtest on LOTTO 6aus49 draw histories."""
from argparse import ArgumentParser
from collections import Counter
from datetime import date
import csv
import json
from pathlib import Path
import statistics

ROOT = Path(__file__).resolve().parents[1]
DEFAULT_DRAW_FILE = ROOT / "historical-draws-1955-2026.csv"
V17_FILE = ROOT / "portfolio-v17.csv"
V21M_FILE = ROOT / "portfolio-v21m-exact.csv"
DEFAULT_OUT_FILE = ROOT / "historical-backtest-v21m.json"


def load_portfolio(path):
    with path.open(encoding="utf-8-sig", newline="") as handle:
        rows = list(csv.DictReader(handle, delimiter=";"))
    if len(rows) != 48:
        raise ValueError(f"{path.name}: expected 48 fields, got {len(rows)}")
    fields = []
    for row in rows:
        values = [int(row.get(f"Zahl{i}", row.get(f"Zahl_{i}"))) for i in range(1, 7)]
        if len(set(values)) != 6 or any(n < 1 or n > 49 for n in values):
            raise ValueError(f"{path.name}: invalid field {row}")
        fields.append(set(values))
    if len({tuple(sorted(x)) for x in fields}) != 48:
        raise ValueError(f"{path.name}: duplicate fields")
    return fields


def load_draws(path):
    with path.open(encoding="utf-8-sig", newline="") as handle:
        rows = list(csv.DictReader(handle, delimiter=";"))
    if not rows:
        raise ValueError(f"{path.name}: historical draw file is empty")
    keys = [(date.fromisoformat(row["Datum"]), row.get("DrawType", "")) for row in rows]
    if keys != sorted(keys) or len(set(keys)) != len(keys):
        raise ValueError(f"{path.name}: draw rows must be sorted by date/type and unique")
    draws = []
    superzahl_count = 0
    zusatzzahl_count = 0
    draw_type_counts = Counter()
    for row in rows:
        numbers = {int(row[f"Zahl_{i}"]) for i in range(1, 7)}
        if len(numbers) != 6 or any(n < 1 or n > 49 for n in numbers):
            raise ValueError(f"{path.name}: invalid main numbers: {row}")
        zz = row.get("Zusatzzahl", "")
        if zz:
            if not zz.isdigit() or not 1 <= int(zz) <= 49 or int(zz) in numbers:
                raise ValueError(f"{path.name}: invalid Zusatzzahl: {row}")
            zusatzzahl_count += 1
        sz = row.get("Superzahl", "")
        if sz:
            if not sz.isdigit() or not 0 <= int(sz) <= 9:
                raise ValueError(f"{path.name}: invalid Superzahl: {row}")
            superzahl_count += 1
        draw_type_counts[row.get("DrawType") or "Unspecified"] += 1
        draws.append((row["Datum"], numbers))
    return draws, zusatzzahl_count, superzahl_count, dict(sorted(draw_type_counts.items()))


def evaluate(fields, draws):
    maxima = [max(len(field & drawn) for field in fields) for _, drawn in draws]
    histogram = Counter(maxima)
    summary = {
        "max_hit_histogram": {str(n): histogram.get(n, 0) for n in range(7)},
        "draws_with_at_least_3": sum(x >= 3 for x in maxima),
        "draws_with_at_least_4": sum(x >= 4 for x in maxima),
        "draws_with_at_least_5": sum(x >= 5 for x in maxima),
        "draws_with_6": sum(x == 6 for x in maxima),
        "mean_best_hits_per_draw": round(statistics.mean(maxima), 6),
    }
    return summary, maxima


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--draw-file", type=Path, default=DEFAULT_DRAW_FILE)
    parser.add_argument("--out-file", type=Path, default=DEFAULT_OUT_FILE)
    parser.add_argument("--v17-portfolio", type=Path, default=V17_FILE)
    parser.add_argument("--v21m-portfolio", type=Path, default=V21M_FILE)
    args = parser.parse_args()

    draws, zusatzzahl_count, superzahl_count, draw_type_counts = load_draws(args.draw_file)
    v17, v17_maxima = evaluate(load_portfolio(args.v17_portfolio), draws)
    v21m, v21m_maxima = evaluate(load_portfolio(args.v21m_portfolio), draws)
    paired_deltas = [new - old for old, new in zip(v17_maxima, v21m_maxima)]
    paired_histogram = Counter(paired_deltas)
    result = {
        "dataset": args.draw_file.name,
        "scope": "descriptive historical backtest; six main numbers only",
        "draw_count": len(draws),
        "unique_draw_dates": len({d for d, _ in draws}),
        "first_draw": draws[0][0],
        "last_draw": draws[-1][0],
        "draw_type_counts": draw_type_counts,
        "zusatzzahl_values_available": zusatzzahl_count,
        "superzahl_values_available": superzahl_count,
        "zusatzzahl_scored": False,
        "superzahl_scored": False,
        "note": "The portfolios contain six main numbers only. Zusatzzahl and Superzahl are validated and counted as available data but are not scored in this six-number comparison.",
        "portfolio_fields": 48,
        "v17_portfolio": args.v17_portfolio.name,
        "v21m_portfolio": args.v21m_portfolio.name,
        "v17": v17,
        "v21m": v21m,
        "paired_draw_comparison": {
            "v21m_better_draws": sum(delta > 0 for delta in paired_deltas),
            "equal_draws": sum(delta == 0 for delta in paired_deltas),
            "v21m_worse_draws": sum(delta < 0 for delta in paired_deltas),
            "best_hit_delta_histogram": {str(n): paired_histogram.get(n, 0) for n in range(-6, 7)},
        },
        "v21m_minus_v17": {
            "draws_with_at_least_3": v21m["draws_with_at_least_3"] - v17["draws_with_at_least_3"],
            "draws_with_at_least_4": v21m["draws_with_at_least_4"] - v17["draws_with_at_least_4"],
            "draws_with_at_least_5": v21m["draws_with_at_least_5"] - v17["draws_with_at_least_5"],
            "draws_with_6": v21m["draws_with_6"] - v17["draws_with_6"],
            "mean_best_hits_per_draw": round(v21m["mean_best_hits_per_draw"] - v17["mean_best_hits_per_draw"], 6),
        },
        "interpretation": "Descriptive in-sample history only. It is not a forecast and does not change the probability of any future draw.",
    }
    args.out_file.parent.mkdir(parents=True, exist_ok=True)
    args.out_file.write_text(json.dumps(result, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(json.dumps(result, indent=2, ensure_ascii=False))
    print(f"PASS: historical backtest complete; report={args.out_file.name}")


if __name__ == "__main__":
    main()
