#!/usr/bin/env python3
"""Reproduce the app's expanding-window walk-forward comparison."""
from argparse import ArgumentParser
from collections import Counter
import csv
import json
from pathlib import Path
import statistics

ROOT = Path(__file__).resolve().parents[1]
DRAW_FILE = ROOT / "historical-draws-1955-2026.csv"
V21M_FILE = ROOT / "portfolio-v21m-exact.csv"
MASK = 0xFFFFFFFF


def load_draws(path):
    with path.open(encoding="utf-8-sig", newline="") as f:
        rows = list(csv.DictReader(f, delimiter=";"))
    keys = [(r["Datum"], r.get("DrawType", "")) for r in rows]
    if not rows or keys != sorted(keys) or len(set(keys)) != len(keys):
        raise ValueError("Walk-forward data must be chronologically sorted with unique date/type keys")
    draws = []
    for row in rows:
        nums = [int(row[f"Zahl_{i}"]) for i in range(1, 7)]
        if len(set(nums)) != 6 or any(n < 1 or n > 49 for n in nums):
            raise ValueError(f"Invalid draw: {row}")
        draws.append({"date": row["Datum"], "numbers": set(nums)})
    return draws


def load_portfolio(path):
    with path.open(encoding="utf-8-sig", newline="") as f:
        rows = list(csv.DictReader(f, delimiter=";"))
    fields = [sorted(int(r[f"Zahl{i}"]) for i in range(1, 7)) for r in rows]
    if len(fields) != 48 or len({tuple(x) for x in fields}) != 48:
        raise ValueError("V21-M must contain 48 unique fields")
    if any(len(set(x)) != 6 or any(n < 1 or n > 49 for n in x) for x in fields):
        raise ValueError("Invalid V21-M field")
    return [set(x) for x in fields]


def seeded_random(seed):
    x = seed & MASK
    def rng():
        nonlocal x
        x ^= (x << 13) & MASK
        x &= MASK
        x ^= x >> 17
        x &= MASK
        x ^= (x << 5) & MASK
        x &= MASK
        return x / 4294967296.0
    return rng


def create_random_portfolio(rng, baseline):
    labels = list(range(1, 50))
    for i in range(48, 0, -1):
        j = int(rng() * (i + 1))
        labels[i], labels[j] = labels[j], labels[i]
    return [{labels[n - 1] for n in field} for field in baseline]


def build_frequency_portfolio(train):
    freq = [0] * 50
    for draw in train:
        for n in draw["numbers"]:
            freq[n] += 1
    order = sorted(range(1, 50), key=lambda n: (-freq[n], n))
    return [set(sorted(order[(start + k) % 49] for k in range(6))) for start in range(48)]


def score(portfolio, draws):
    dist = [0] * 7
    maxima = []
    total = 0
    for draw in draws:
        best = max(len(field & draw["numbers"]) for field in portfolio)
        dist[best] += 1
        maxima.append(best)
        total += best
    n = len(draws)
    return {
        "max_hit_histogram": {str(i): dist[i] for i in range(7)},
        "mean_best_hits": total / n if n else 0.0,
        "ge3": sum(dist[3:]),
        "ge4": sum(dist[4:]),
        "ge5": sum(dist[5:]),
        "eq6": dist[6],
        "_maxima": maxima,
    }


def public_metrics(s):
    return {k: v for k, v in s.items() if k != "_maxima"}


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--draw-file", type=Path, default=DRAW_FILE)
    parser.add_argument("--out-file", type=Path, default=ROOT / "walk-forward-v21m.json")
    args = parser.parse_args()
    history = load_draws(args.draw_file)
    baseline_portfolio = load_portfolio(V21M_FILE)
    start_size, test_size, random_count = 1000, 100, 10
    folds = []
    for start in range(start_size, len(history), test_size):
        end = min(start + test_size, len(history))
        train, test = history[:start], history[start:end]
        adaptive = score(build_frequency_portfolio(train), test)
        baseline = score(baseline_portfolio, test)
        rng = seeded_random(880000 + start)
        random_scores = [score(create_random_portfolio(rng, baseline_portfolio), test) for _ in range(random_count)]
        random_mean = {
            key: sum(x[key] for x in random_scores) / random_count
            for key in ("mean_best_hits", "ge3", "ge4", "ge5", "eq6")
        }
        deltas = [new - old for old, new in zip(baseline["_maxima"], adaptive["_maxima"])]
        folds.append({
            "from": test[0]["date"],
            "to": test[-1]["date"],
            "train_count": len(train),
            "test_count": len(test),
            "frequency_strategy": public_metrics(adaptive),
            "fixed_v21m": public_metrics(baseline),
            "random_average": random_mean,
            "frequency_vs_v21m": {
                "frequency_better": sum(d > 0 for d in deltas),
                "equal": sum(d == 0 for d in deltas),
                "frequency_worse": sum(d < 0 for d in deltas),
            },
        })

    total_test = sum(f["test_count"] for f in folds)
    def aggregate(which, metric):
        if metric == "mean_best_hits":
            return sum(f[which][metric] * f["test_count"] for f in folds) / total_test
        return sum(f[which][metric] for f in folds)
    def random_aggregate(metric):
        if metric == "mean_best_hits":
            return sum(f["random_average"][metric] * f["test_count"] for f in folds) / total_test
        return sum(f["random_average"][metric] for f in folds)
    paired = {
        "frequency_better": sum(f["frequency_vs_v21m"]["frequency_better"] for f in folds),
        "equal": sum(f["frequency_vs_v21m"]["equal"] for f in folds),
        "frequency_worse": sum(f["frequency_vs_v21m"]["frequency_worse"] for f in folds),
    }
    result = {
        "dataset": args.draw_file.name,
        "method": "expanding window; first 1,000 draws train; then contiguous 100-draw test folds",
        "draw_count": len(history),
        "unique_draw_dates": len({d["date"] for d in history}),
        "test_draw_count": total_test,
        "fold_count": len(folds),
        "random_portfolios_per_fold": random_count,
        "random_control": "uniform random permutation of labels 1..49 applied to V21-M; preserves 48 fields, 720 distinct pairs and number usage",
        "metrics": {
            metric: {
                "frequency_strategy": aggregate("frequency_strategy", metric),
                "fixed_v21m": aggregate("fixed_v21m", metric),
                "random_average": random_aggregate(metric),
            }
            for metric in ("mean_best_hits", "ge3", "ge4", "ge5", "eq6")
        },
        "frequency_vs_v21m_paired": paired,
        "folds": folds,
        "interpretation": "Historical out-of-sample-by-time comparison. It is descriptive, not a forecast or proof of future advantage.",
    }
    args.out_file.parent.mkdir(parents=True, exist_ok=True)
    args.out_file.write_text(json.dumps(result, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(json.dumps({k: v for k, v in result.items() if k != "folds"}, indent=2, ensure_ascii=False))
    print(f"PASS: walk-forward complete; report={args.out_file.name}")


if __name__ == "__main__":
    main()
