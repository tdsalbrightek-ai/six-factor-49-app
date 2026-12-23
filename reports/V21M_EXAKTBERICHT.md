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

V21-M exact difference for at least 3 matches: +804 combinations versus V17.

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


## Iterative refinement round 1 (2026-12-23)

The four-field local search was run directly from the seed-20261224 V21-M portfolio. Each seed used 150 restarts, a 10,000-draw screening sample and a 300,000-node cap per restart. Every selected candidate was then fully enumerated.

| Seed | Screening delta | Exact ≥3 count | Exact delta vs V21-M |
|---|---:|---:|---:|
| 20261228 | +12 | 9,651,917 | **+197** |
| 20261229 | +34 | 9,650,871 | −849 |
| 20261230 | +11 | 9,651,713 | −7 |
| 20261231 | +14 | 9,651,675 | −45 |

Only seed 20261228 passed the strict exact-improvement gate. It is now the current portfolio in `portfolio-v21m-exact.csv`. The previous seed-20261224 portfolio is preserved at `archive/portfolio-v21m-seed20261224-exact.csv`.

The current portfolio's exact histogram is:
- 0 matches: 0
- 1 match: 0
- 2 matches: 4,331,899
- 3 matches: 8,989,325
- 4 matches: 650,160
- 5 matches: 12,384
- 6 matches: 48
- Total: 13,983,816
- At least 3 matches: 9,651,917

This is +804 compared with frozen V17. The iterative workflow is configured to repeat from the current best portfolio, with exact enumeration as the only acceptance criterion.


## Iterative refinement round 2 (2026-12-23)

The second refinement cycle started from seed 20261228 V21-M. Four further seeds used 150 restarts, 10,000 screening draws and a 300,000-node cap per restart. Exact enumeration determined acceptance.

| Seed | Exact ≥3 count | Exact delta vs previous best |
|---|---:|---:|
| 20270101 | 9,651,201 | −716 |
| 20270102 | 9,651,396 | −521 |
| 20270103 | 9,651,918 | **+1** |
| 20270104 | 9,651,201 | −716 |

Seed 20270103 is the only strict exact improvement and is now the current portfolio in `portfolio-v21m-exact.csv`. The previous seed-20261228 portfolio is preserved at `archive/portfolio-v21m-seed20261228-exact.csv`.

Current exact histogram:
- 0 matches: 0
- 1 match: 0
- 2 matches: 4,331,898
- 3 matches: 8,989,326
- 4 matches: 650,160
- 5 matches: 12,384
- 6 matches: 48
- Total: 13,983,816
- At least 3 matches: 9,651,918

This is +805 compared with frozen V17. The gain over the immediately preceding best is only one combination, so it is a mathematically real but very small improvement; it should not be exaggerated as a practical advantage.


## Iterative refinement round 3 (2026-12-23)

The third refinement cycle started from seed 20270103 round 1. Four seeds were evaluated against the current exact baseline of 9,651,918. Only seed 20270103 improved it:
- seed 20270101: 9,651,201 (−717)
- seed 20270102: 9,651,396 (−522)
- seed 20270103: 9,652,101 (**+183**)
- seed 20270104: 9,651,201 (−717)

The seed-20270103 round-2 candidate is now current in `portfolio-v21m-exact.csv`; the previous portfolio is preserved at `archive/portfolio-v21m-seed20270103-round2-exact.csv`.

Current exact histogram:
- 0 matches: 0
- 1 match: 0
- 2 matches: 4,331,715
- 3 matches: 8,989,509
- 4 matches: 650,160
- 5 matches: 12,384
- 6 matches: 48
- Total: 13,983,816
- At least 3 matches: 9,652,101

This is +988 versus frozen V17. The iterative process is a local four-field search, not a proof of global optimality.


## Fünf-Felder-Nachbarschaft (K5) – unabhängiger Suchversuch

Zusätzlich wurde ein eigener Backtracking-Sucher erstellt, der jeweils fünf statt vier Felder neu aufteilt und dabei die 30 enthaltenen Zahlenpositionen als Multimenge erhält. Die Kandidaten wurden wie alle anderen vollständig enumeriert.

| Seed | Restarts | Screening-Stichprobe | Exaktes ≥3-Ergebnis | Differenz zum aktuellen Stand |
|---|---:|---:|---:|---:|
| 20270201 | 60 | 10.000 | 9.651.922 | −179 |
| 20270202 | 60 | 10.000 | 9.651.508 | −593 |
| 20270203 | 120 | 20.000 | 9.651.564 | −537 |
| 20270204 | 120 | 20.000 | 9.651.612 | −489 |

Der K5-Sucher fand strukturell gültige Kandidaten, aber keiner verbesserte die exakte Abdeckung von 9.652.101. Daher wurde kein K5-Kandidat übernommen. Der Versuch bleibt als reproduzierbarer Forschungszweig im Repository erhalten.


## Iterative refinement round 4 (2026-12-23)

The four-field search was expanded to 250 restarts, 20,000 screening draws and a 500,000-node cap per restart. The exact results were:
- seed 20270211: 9,652,101 (no improvement)
- seed 20270212: 9,651,695 (−406)
- seed 20270213: 9,652,349 (**+248**)
- seed 20270214: 9,651,562 (−539)

Only seed 20270213 passed the strict exact gate. It is now the active portfolio in `portfolio-v21m-exact.csv`; the previous 9,652,101 portfolio is preserved at `archive/portfolio-v21m-seed20270213-round4-exact.csv`.

Current exact histogram:
- 0 matches: 0
- 1 match: 0
- 2 matches: 4,331,467
- 3 matches: 8,989,757
- 4 matches: 650,160
- 5 matches: 12,384
- 6 matches: 48
- Total: 13,983,816
- At least 3 matches: 9,652,349

This is +1,236 compared with V17. The local search is still not a proof of global optimality.
