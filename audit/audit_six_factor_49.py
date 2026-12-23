#!/usr/bin/env python3
"""
SIX FACTOR 49 – independent audit laboratory
Python 3.10+, standard library only.

Usage:
  python audit_six_factor_49.py historical-draws-1955-2026.csv portfolio-v17.csv
  python audit_six_factor_49.py historical-draws-1955-2026.csv portfolio-v17.csv --random-portfolios 200 --seed 490049

This is a reproducibility/diagnostic tool, not a lottery predictor.
"""
from __future__ import annotations
import argparse
import csv
import hashlib
import json
import random
import statistics
from collections import Counter
from datetime import date
from itertools import combinations
from pathlib import Path


def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def read_draws(path: Path):
    rows = []
    with path.open("r", encoding="utf-8-sig", newline="") as f:
        for row in csv.DictReader(f, delimiter=";"):
            nums = [int(row[f"Zahl_{i}"]) for i in range(1, 7)]
            raw_sz = (row.get("Superzahl") or "").strip()
            rows.append({"date": date.fromisoformat(row["Datum"]), "nums": nums,
                         "sz": int(raw_sz) if raw_sz else None})
    return rows


def read_portfolio(path: Path):
    rows = []
    with path.open("r", encoding="utf-8-sig", newline="") as f:
        for row in csv.DictReader(f, delimiter=";"):
            rows.append([int(row[f"Zahl{i}"]) for i in range(1, 7)])
    return rows


def mask(nums):
    value = 0
    for n in nums:
        value |= 1 << (n - 1)
    return value


def best_hit_distribution(draw_masks, tip_masks):
    # Primary implementation: integer bitmasks.
    dist = [0] * 7
    total_best = 0
    for dm in draw_masks:
        best = max((dm & tm).bit_count() for tm in tip_masks)
        dist[best] += 1
        total_best += best
    return {"best_hit_counts": dist, "mean_best_hits": total_best / len(draw_masks)}


def independent_set_distribution(draws, tips):
    # Independent reference implementation: Python set intersections.
    dist = [0] * 7
    total_best = 0
    tip_sets = [set(t) for t in tips]
    for draw in draws:
        draw_set = set(draw["nums"])
        best = max(len(draw_set & tip) for tip in tip_sets)
        dist[best] += 1
        total_best += best
    return {"best_hit_counts": dist, "mean_best_hits": total_best / len(draws)}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("draws", type=Path)
    ap.add_argument("portfolio", type=Path)
    ap.add_argument("--random-portfolios", type=int, default=0,
                    help="number of equally sized random portfolios to compare")
    ap.add_argument("--seed", type=int, default=490049)
    args = ap.parse_args()

    draws = read_draws(args.draws)
    tips = read_portfolio(args.portfolio)
    dates = [d["date"] for d in draws]
    date_text = [d.isoformat() for d in dates]
    draw_errors = []
    for i, d in enumerate(draws):
        n = d["nums"]
        if len(n) != 6 or len(set(n)) != 6 or any(x < 1 or x > 49 for x in n):
            draw_errors.append(f"invalid main numbers at row {i + 2}")
        if d["sz"] is not None and not 0 <= d["sz"] <= 9:
            draw_errors.append(f"invalid Superzahl at row {i + 2}")
    tip_errors = []
    for i, n in enumerate(tips):
        if len(n) != 6 or len(set(n)) != 6 or any(x < 1 or x > 49 for x in n):
            tip_errors.append(f"invalid field {i + 1}")
        if n != sorted(n):
            tip_errors.append(f"unsorted field {i + 1}")

    duplicate_dates = len(date_text) - len(set(date_text))
    duplicate_fields = len({tuple(sorted(t)) for t in tips}) != len(tips)
    chronological = all(dates[i] <= dates[i + 1] for i in range(len(dates) - 1))
    pair_owner = Counter(pair for t in tips for pair in combinations(sorted(t), 2))
    overlap = Counter(len(set(tips[i]) & set(tips[j]))
                      for i in range(len(tips)) for j in range(i + 1, len(tips)))
    draw_masks = [mask(d["nums"]) for d in draws]
    tip_masks = [mask(t) for t in tips]
    backtest = best_hit_distribution(draw_masks, tip_masks) if draws and tips else None
    independent_backtest = independent_set_distribution(draws, tips) if draws and tips else None
    independent_match = backtest == independent_backtest if backtest is not None else False
    if backtest is not None and not independent_match:
        raise RuntimeError("Independent set-based backtest does not match bitmask implementation")
    # Five chronological blocks are descriptive stability checks, not prospective validation.
    fold_results = []
    if draws and tips:
        block = max(1, len(draws) // 5)
        for fold in range(5):
            start = fold * block
            end = len(draws) if fold == 4 else min(len(draws), (fold + 1) * block)
            if start >= end:
                continue
            fold_result = best_hit_distribution(draw_masks[start:end], tip_masks)
            fold_results.append({"fold": fold + 1, "from": date_text[start],
                                 "to": date_text[end - 1], "draws": end - start,
                                 **fold_result})

    report = {
        "project": "SIX FACTOR 49",
        "audit_version": "1.0.0",
        "seed": args.seed,
        "inputs": {
            "draw_file": str(args.draws),
            "draw_sha256": sha256(args.draws),
            "portfolio_file": str(args.portfolio),
            "portfolio_sha256": sha256(args.portfolio),
        },
        "integrity": {
            "draw_rows": len(draws),
            "portfolio_fields": len(tips),
            "unique_draw_dates": len(set(date_text)),
            "duplicate_dates": duplicate_dates,
            "chronological_dates": chronological,
            "invalid_draw_rows": draw_errors,
            "invalid_portfolio_fields": tip_errors,
            "duplicate_portfolio_fields": duplicate_fields,
            "superzahl_present": sum(d["sz"] is not None for d in draws),
            "superzahl_invalid_count": sum(d["sz"] is not None and not 0 <= d["sz"] <= 9 for d in draws),
        },
        "portfolio_structure": {
            "field_pair_overlap_distribution": {str(k): overlap.get(k, 0) for k in range(7)},
            "unique_number_pairs": len(pair_owner),
            "duplicate_number_pairs": sum(v > 1 for v in pair_owner.values()),
            "max_pair_reuse": max(pair_owner.values(), default=0),
        },
        "historical_backtest": backtest,
        "independent_countercheck": {
            "method": "set intersections, independent of integer bitmasks",
            "matches_primary": independent_match,
            "result": independent_backtest,
        },
        "chronological_five_block_check": {
            "description": "Fixed V17 evaluated in five chronological blocks; descriptive only, not a true walk-forward optimizer.",
            "folds": fold_results,
        },
        "interpretation": [
            "Historical backtest is descriptive and is not an independent future test if this portfolio was selected using these same draws.",
            "A fair independent 6/49 draw gives every six-number combination the same probability.",
            "Monte Carlo random-portfolio comparisons measure variation under a chosen null model; they do not establish predictive power."
        ],
    }

    if args.random_portfolios:
        if args.random_portfolios < 1 or args.random_portfolios > 10000:
            ap.error("--random-portfolios must be between 1 and 10000")
        rng = random.Random(args.seed)
        pool = list(range(1, 50))
        scores = []
        for _ in range(args.random_portfolios):
            random_tips = [rng.sample(pool, 6) for _ in tips]
            random_masks = [mask(t) for t in random_tips]
            scores.append(best_hit_distribution(draw_masks, random_masks)["best_hit_counts"])
        aggregate = [sum(s[k] for s in scores) / len(scores) for k in range(7)]
        mean_scores = [sum(k * s[k] for k in range(7)) / len(draws) for s in scores]
        observed_mean = backtest["mean_best_hits"]
        report["random_portfolio_reference"] = {
            "portfolios": args.random_portfolios,
            "seed": args.seed,
            "mean_best_hit_counts_per_portfolio": aggregate,
            "mean_of_portfolio_mean_best_hits": statistics.mean(mean_scores),
            "sd_of_portfolio_mean_best_hits": statistics.pstdev(mean_scores),
            "observed_v17_mean_best_hits": observed_mean,
            "empirical_upper_tail_fraction": sum(x >= observed_mean for x in mean_scores) / len(mean_scores),
            "warning": "This is a Monte Carlo reference distribution conditional on the supplied historical draws, not a valid prospective test when V17 was tuned on those draws."
        }

    print(json.dumps(report, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
