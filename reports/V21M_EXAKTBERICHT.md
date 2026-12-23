# SIX FACTOR 49 — V21-M exact-audited candidate

Status: frozen research candidate; V17 remains the prior reference and is unchanged.

## Reproducible exact comparison

Universe: all 13,983,816 distinct six-number combinations from 1–49.

| Exact metric | V17 | V21-M |
|---|---:|---:|
| 0 matches | 0 | 0 |
| 1 match | 0 | 0 |
| 2 matches | 4,332,703 | 4,332,096 |
| 3 matches | 8,988,521 | 8,989,128 |
| 4 matches | 650,160 | 650,160 |
| 5 matches | 12,384 | 12,384 |
| 6 matches | 48 | 48 |
| Total | 13,983,816 | 13,983,816 |
| At least 3 | 9,651,113 | 9,651,720 |

V21-M exact difference for at least 3 matches: +607 combinations.

## Structural checks

The CI audit reported:
- 48 fields, 6 distinct numbers per field.
- 720 distinct pairs across the portfolio.
- Every number appears 5 or 6 times.
- Full enumeration sum equals 13,983,816.
- V21-M exact-audit workflow completed successfully.

## Search provenance

The frozen candidate was selected by V21-M randomized four-field repartition screening:
- seed: 20261224
- restarts: 100
- screening draws: 5,000
- node limit per restart: 200,000
- screening result: baseline 3+ count 3,452; candidate 3+ count 3,468.
- The screening score is only a selection heuristic. The exact enumeration above is the acceptance test.

## Interpretation and limitations

This is an exact combinatorial coverage comparison for a fixed 48-field portfolio, not a prediction of future draws. Every individual six-number combination remains equally likely in a fair 6/49 draw. The portfolio's 48 six-match cases are exactly its 48 distinct fields; no method can produce a six-match outcome unless the drawn combination is one of those fields.

V21-M is a research candidate, not a claim of increased draw probability or guaranteed winnings. Further independent search, holdout testing and reproducibility checks should precede any promotion.


## Follow-up robustness check (2026-12-23)

A larger screening run used seed 20261224, 1,000 restarts and 20,000 screening draws. Its best screening candidate scored 13,808 versus 13,790 for V17 on that sample (+18), but exact enumeration gave only 9,650,817 combinations with at least 3 matches. This is 296 below V17's 9,651,113. It therefore fails the exact improvement criterion and is explicitly rejected.

The seed-20261224 portfolio in `portfolio-v21m-exact.csv` is the current accepted research candidate because its independent exact audit returned 9,651,720 (607 above V17). The earlier seed-20261223 portfolio is preserved at `archive/portfolio-v21m-seed20261223-exact.csv` with an exact result of 9,651,470 (+357). The larger run demonstrates that sample-screening gains can overfit and must never be treated as evidence of improvement. The CI workflow now requires the candidate's exact 3+ count to be strictly greater than V17 before archiving it.


## Independent seed comparison

Four further seeds were screened with 100 restarts and 5,000 screening draws each. Only seed 20261224 improved the exact 3+ count:
- seed 20261224: 9,651,720 (+607), archived as an exact improvement.
- seed 20261225: 9,651,113 (no improvement).
- seed 20261226: 9,650,505 (−608).
- seed 20261227: 9,651,048 (−65).

The 1,000-restart run for seed 20261224 is a separate, more heavily screened experiment and returned 9,650,817 (−296), despite a positive screening delta. This confirms that more screening iterations can overfit the sample and that exact enumeration must decide acceptance.
