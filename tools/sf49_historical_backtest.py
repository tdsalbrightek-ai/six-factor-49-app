#!/usr/bin/env python3
"""Descriptive historical backtest of V17 and active V21-M on main numbers."""
from collections import Counter
from datetime import date
import csv
import json
from pathlib import Path
import statistics

ROOT = Path(__file__).resolve().parents[1]
DRAW_FILE = ROOT / "historical-draws-1955-2026.csv"
V17_FILE = ROOT / "portfolio-v17.csv"
V21M_FILE = ROOT / "portfolio-v21m-exact.csv"
OUT_FILE = ROOT / "historical-backtest-v21m.json"


def load_portfolio(path):
    with path.open(encoding="utf-8-sig", newline="") as handle:
        rows = list(csv.DictReader(handle, delimiter=";"))
    if len(rows) != 48:
        raise ValueError(f"{path.name}: expected 48 fields, got {len(rows)}")
    fields = []
    for row in rows:
        values = [int(row[f"Zahl{i}"]) for i in range(1, 7)]
        if len(set(values)) != 6 or any(n < 1 or n > 49 for n in values):
            raise ValueError(f"{path.name}: invalid field {row}")
        fields.append(set(values))
    if len({tuple(sorted(x)) for x in fields}) != 48:
        raise ValueError(f"{path.name}: duplicate fields")
    return fields


def load_draws():
    with DRAW_FILE.open(encoding="utf-8-sig", newline="") as handle:
        rows = list(csv.DictReader(handle, delimiter=";"))
    if not rows:
        raise ValueError("Historical draw file is empty")
    dates = [date.fromisoformat(row["Datum"]) for row in rows]
    if dates != sorted(dates) or len(set(dates)) != len(dates):
        raise ValueError("Draw dates must be sorted and unique")
    draws = []
    superzahl_count = 0
    for row in rows:
        numbers = {int(row[f"Zahl_{i}"]) for i in range(1, 7)}
        if len(numbers) != 6 or any(n < 1 or n > 49 for n in numbers):
            raise ValueError(f"Invalid draw row: {row}")
        sz = row.get("Superzahl", "")
        if sz:
            if not sz.isdigit() or not 0 <= int(sz) <= 9:
                raise ValueError(f"Invalid Superzahl: {row}")
            superzahl_count += 1
        draws.append((row["Datum"], numbers))
    return draws, superzahl_count


def evaluate(fields, draws):
    maxima = []
    for _, drawn in draws:
        maxima.append(max(len(field & drawn) for field in fields))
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
    draws, superzahl_count = load_draws()
    v17, v17_maxima = evaluate(load_portfolio(V17_FILE), draws)
    v21m, v21m_maxima = evaluate(load_portfolio(V21M_FILE), draws)
    paired_deltas = [new - old for old, new in zip(v17_maxima, v21m_maxima)]
    paired_histogram = Counter(paired_deltas)
    result = {
        "scope": "descriptive historical backtest; six main numbers only",
        "draw_count": len(draws),
        "first_draw": draws[0][0],
        "last_draw": draws[-1][0],
        "superzahl_values_available": superzahl_count,
        "superzahl_scored": False,
        "superzahl_note": "Portfolio fields contain six main numbers only; Superzahl is not included in this comparison.",
        "portfolio_fields": 48,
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
    OUT_FILE.write_text(json.dumps(result, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(json.dumps(result, indent=2, ensure_ascii=False))
    print(f"PASS: historical backtest complete; report={OUT_FILE.name}")


if __name__ == "__main__":
    main()
