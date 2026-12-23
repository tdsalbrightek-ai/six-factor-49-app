# SIX FACTOR 49 — V21-M exact-audited candidate

Status: active research record. Current best: 9,653,975 combinations with at least 3 hits (+2,862 vs V17). V17 remains the frozen reference and is unchanged.

## Reproducible exact comparison

Universe: all 13,983,816 distinct six-number combinations from 1–49.

| Exact metric | V17 | V21-M |
|---|---:|---:|
| 0 matches | 0 | 0 |
| 1 match | 0 | 0 |
| 2 matches | 4,332,703 | 4,329,841 |
| 3 matches | 8,988,521 | 8,991,383 |
| 4 matches | 650,160 | 650,160 |
| 5 matches | 12,384 | 12,384 |
| 6 matches | 48 | 48 |
| Total | 13,983,816 | 13,983,816 |
| At least 3 | 9,651,113 | 9,653,975 |

V21-M exact difference for at least 3 matches: +2,862 combinations versus V17.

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

At this stage of the search, the seed-20261224 portfolio had returned 9,651,720 (+607 vs V17). It was later superseded by the iterative refinement rounds documented below. The earlier seed-20261223 portfolio is preserved at `archive/portfolio-v21m-seed20261223-exact.csv` with an exact result of 9,651,470 (+357). The larger run demonstrates that sample-screening gains can overfit and must never be treated as evidence of improvement. The CI workflow now requires the candidate's exact 3+ count to be strictly greater than V17 before archiving it.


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

Only seed 20261228 passed the strict exact-improvement gate in that round. It was promoted at the time and is preserved as an intermediate version; later rounds superseded it. The previous seed-20261224 portfolio is preserved at `archive/portfolio-v21m-seed20261224-exact.csv`.

The exact histogram of this intermediate candidate was:
- 0 matches: 0
- 1 match: 0
- 2 matches: 4,331,899
- 3 matches: 8,989,325
- 4 matches: 650,160
- 5 matches: 12,384
- 6 matches: 48
- Total: 13,983,816
- At least 3 matches: 9,651,917

At that intermediate point this was +804 compared with frozen V17. Later candidates were required to pass the same strict exact-enumeration gate.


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

**K5-Runde 1** (Basis: 9.652.101; 60 Restarts, 10.000 Screening-Ziehungen):
- Seed 20270201: 9.651.922 (−179)
- Seed 20270202: 9.651.508 (−593)

**K5-Runde 2** (Basis: 9.652.349; 120 Restarts, 20.000 Screening-Ziehungen):
- Seed 20270203: 9.651.809 (−540)
- Seed 20270204: 9.652.825 (+476)

**K5-Runde 3** (Basis: 9.652.825; 150 Restarts, 20.000 Screening-Ziehungen):
- Seed 20270205: 9.651.986 (−839)
- Seed 20270206: 9.652.940 (+115)

**K5-Runde 4** (Basis: 9.652.940; 200 Restarts, 30.000 Screening-Ziehungen):
- Seed 20270207: 9.653.022 (+82)
- Seed 20270208: 9.653.070 (**+130**)

Der Kandidat aus Seed 20270208 war der Beststand nach Runde 4 und wurde nach vollständiger Enumeration übernommen; spätere Runden haben ihn übertroffen. Er ist aktiv in `portfolio-v21m-exact.csv`. Die vorherige Version mit 9.652.940 ist im Archiv unter `archive/portfolio-v21m-k5-seed20270206-round3-exact.csv` gesichert.

Exakter Trefferhistogramm dieses Zwischenstands:
- 0 Treffer: 0
- 1 Treffer: 0
- 2 Treffer: 4.330.746
- 3 Treffer: 8.990.478
- 4 Treffer: 650.160
- 5 Treffer: 12.384
- 6 Treffer: 48
- Gesamt: 13.983.816
- Mindestens 3 Treffer: 9.653.070

Dieser Zwischenstand lag +1.957 gegenüber dem eingefrorenen V17-Referenzportfolio. Auch dies ist ein kombinatorischer Abdeckungsvergleich, kein Nachweis einer erhöhten Gewinnwahrscheinlichkeit. Eine globale Optimalität ist nicht bewiesen.


## Historischer Rückblick auf 5.074 Ziehungen (nur Hauptzahlen)

Der reproduzierbare Backtest `tools/sf49_historical_backtest.py` vergleicht pro Ziehung die jeweils höchste Trefferzahl eines der 48 Felder. Zeitraum: 09.10.1955 bis 19.12.2026. Die Superzahl ist in der Quelldatei bei 3.188 Ziehungen vorhanden, wird aber nicht gewertet, weil die Portfolios nur sechs Hauptzahlen pro Feld enthalten.

| Historische Kennzahl | V17 | aktuelles V21-M | Differenz |
|---|---:|---:|---:|
| Ziehungen mit mindestens 3 Treffern | 3.481 | 3.466 | −15 |
| Ziehungen mit mindestens 4 Treffern | 220 | 236 | +16 |
| Ziehungen mit mindestens 5 Treffern | 5 | 6 | +1 |
| Ziehungen mit 6 Treffern | 0 | 0 | 0 |
| Durchschnittliche beste Trefferzahl je Ziehung | 2,730390 | 2,730784 | +0,000394 |

Maximaltreffer-Histogramm:
- V17: 2 Treffer = 1.593; 3 Treffer = 3.261; 4 Treffer = 215; 5 Treffer = 5; 6 Treffer = 0.
- V21-M: 2 Treffer = 1.608; 3 Treffer = 3.230; 4 Treffer = 230; 5 Treffer = 6; 6 Treffer = 0.

Paarweiser Vergleich der jeweils besten Trefferzahl pro Ziehung:
- V21-M besser als V17: 448 Ziehungen
- Gleichstand: 4.182 Ziehungen
- V21-M schlechter als V17: 444 Ziehungen
- Differenzverteilung: −2 Treffer in 6 Ziehungen, −1 in 438, +1 in 444 und +2 in 4 Ziehungen.

**Einordnung:** Im historischen Datensatz hat V21-M 15 Ziehungen weniger mit mindestens 3 Treffern, aber 16 mehr mit mindestens 4 Treffern und eine mehr mit mindestens 5 Treffern; der Durchschnitt der besten Trefferzahl liegt um 0,000394 höher. Das ist ein gemischtes, rein rückblickendes Ergebnis. Es widerlegt jede Behauptung, V21-M sei bei allen historischen Ziehungen überlegen, und ist keine Prognose für zukünftige Ziehungen.

## Erweiterter historischer Rückblick: 6.588 Ziehungssitzungen

Zusätzlich wurden die 1.514 historischen Mittwoch-A/B-Ziehungen aus 1986–2000 separat ergänzt. Die erweiterte Datei umfasst 6.588 Ziehungssitzungen vom 09.10.1955 bis 19.12.2026. A und B bleiben als getrennte Ziehungstypen markiert; LOTTO 7aus38 ist ausgeschlossen.

| Erweiterte historische Kennzahl | V17 | aktuelles V21-M | Differenz |
|---|---:|---:|---:|
| Sitzungen mit mindestens 3 Treffern | 4.487 | 4.498 | +11 |
| Sitzungen mit mindestens 4 Treffern | 295 | 309 | +14 |
| Sitzungen mit mindestens 5 Treffern | 9 | 11 | +2 |
| Sitzungen mit 6 Treffern | 0 | 0 | 0 |
| Durchschnittliche beste Trefferzahl | 2,727231 | 2,733607 | +0,006376 |

Maximaltreffer-Histogramm:
- V17: 2 Treffer = 2.101; 3 Treffer = 4.192; 4 Treffer = 286; 5 Treffer = 9; 6 Treffer = 0.
- V21-M: 2 Treffer = 2.090; 3 Treffer = 4.189; 4 Treffer = 298; 5 Treffer = 11; 6 Treffer = 0.

Paarweiser Vergleich pro Sitzung:
- V21-M besser: 587 Sitzungen
- Gleichstand: 5.444 Sitzungen
- V21-M schlechter: 557 Sitzungen
- Differenzverteilung: −2 Treffer in 7 Sitzungen, −1 in 550, +1 in 583 und +2 in 4 Sitzungen.

Damit fällt der historische Vergleich je nach sauber abgegrenztem Datenbestand unterschiedlich aus: In der Kernserie liegt V21-M bei 3+ knapp hinter V17, in der erweiterten 6aus49-Sitzungsreihe bei 3+, 4+ und 5+ leicht davor. Beide Auswertungen sind rückblickend und keine Prognose.

## Offizielle Datenabstimmung

Der offizielle WestLotto-Download wurde gegen beide Reihen abgeglichen:
- 5.074 von 5.074 Kernziehungen zugeordnet, ohne fehlende oder mehrdeutige Treffer.
- 6.588 von 6.588 erweiterten Ziehungssitzungen zugeordnet, ohne fehlende oder mehrdeutige Treffer.
- 262 Superzahl-Werte der Legacy-Mittwoch-A/B-Reihe wichen von der sekundären API-Quelle ab. Diese Werte wurden durch die offiziellen WestLotto-Werte ersetzt.
- Die offizielle Quelle bestätigt die Zusatzzahl ab 17.06.1956 und die Legacy-Mittwoch-A/B-Phase; die sekundäre Quelle wird nicht mehr als maßgeblich für diese Superzahlwerte verwendet.



## Vier-Felder-Verfeinerung Runde 5 (2026-12-23)

Ausgangswert: 9.653.070; je Seed 400 Restarts, 30.000 Screening-Ziehungen, maximal 500.000 Suchknoten pro Restart.
- Seed 20270219: 9.652.827 (−243)
- Seed 20270220: 9.652.639 (−431)
- Seed 20270221: 9.653.308 (**+238**)
- Seed 20270222: 9.653.115 (+45)

Seed 20270221 ist der beste Kandidat dieser Runde und wurde exakt enumeriert und übernommen. Der vorherige Stand mit 9.653.070 ist unter `archive/portfolio-v21m-k5-seed20270208-round4-exact.csv` gesichert.

Exakter Histogrammstand nach Runde 5:
- 0 Treffer: 0
- 1 Treffer: 0
- 2 Treffer: 4.330.508
- 3 Treffer: 8.990.716
- 4 Treffer: 650.160
- 5 Treffer: 12.384
- 6 Treffer: 48
- Gesamt: 13.983.816
- Mindestens 3 Treffer: 9.653.308

Dieser Zwischenstand lag +2.195 gegenüber V17. Die lokale Suchstrategie beweist keine globale Optimalität.


## Sechs-Felder-Nachbarschaft (K6) – Suchversuch

Ein zusätzlicher Backtracking-Sucher teilt sechs ausgewählte Felder mit 36 Zahlenpositionen neu auf. Vier unabhängige Seeds wurden mit vollständiger Enumeration geprüft:
- Seed 20270301: 9.652.421 (−887 gegenüber dem aktuellen Beststand)
- Seed 20270302: 9.653.308 (Gleichstand)
- Seed 20270303: 9.652.646 (−662)
- Seed 20270304: 9.653.063 (−245)

Keiner dieser K6-Kandidaten verbesserte den damaligen Beststand von 9.653.308. Deshalb wurde kein K6-Kandidat übernommen. Der Sucher bleibt als reproduzierbarer Versuch im Repository.


## Fünf-Felder-Verfeinerung Runde 6

Ausgangswert: 9.653.308; je Seed 300 Restarts, 40.000 Screening-Ziehungen, maximal 1.500.000 Suchknoten pro Restart.
- Seed 20270211: 9.652.646 (−662)
- Seed 20270212: 9.653.606 (**+298**)

Seed 20270212 wurde nach vollständiger Enumeration übernommen. Der vorherige Stand mit 9.653.308 ist unter `archive/portfolio-v21m-fourfield-seed20270221-round5-exact.csv` archiviert.

Exakter Histogrammstand nach K5-Runde 6:
- 0 Treffer: 0
- 1 Treffer: 0
- 2 Treffer: 4.330.210
- 3 Treffer: 8.991.014
- 4 Treffer: 650.160
- 5 Treffer: 12.384
- 6 Treffer: 48
- Gesamt: 13.983.816
- Mindestens 3 Treffer: 9.653.606

Dieser Zwischenstand lag +2.493 gegenüber V17.


## Erweiterte historische Datenintegration: Zusatzzahl und Mittwoch A/B

Die offizielle LOTTO-Historie bestätigt: Die Zusatzzahl wurde am 17.06.1956 eingeführt; die Mittwoch-6aus49-Veranstaltung mit Ziehung A und B begann am 04.06.1986; beide Mittwochziehungen wurden mit dem einheitlichen Produkt am 02.12.2000 zusammengeführt. LOTTO 7aus38 aus der Zeit davor wurde bewusst ausgeschlossen. Quelle: https://www.lotto.de/lotto-6aus49/ueber/historie

Die Datenbestände sind jetzt getrennt:
- Kernserie: 5.074 Ziehungen, 09.10.1955 bis 19.12.2026.
- Legacy Mittwoch A/B: 1.514 zusätzliche 6aus49-Ziehungssitzungen, 04.06.1986 bis 29.11.2000.
- Vollständige 6aus49-Sitzungsreihe: 6.588 Datensätze.

Die Zusatzzahl ist im Kernbestand in 3.615 Datensätzen vorhanden (17.06.1956 bis 01.05.2013); im vollständigen Bestand in 5.129 Datensätzen. Die Superzahl ist im Kernbestand 3.188-mal und im vollständigen Bestand 3.710-mal vorhanden. Nicht vorhandene Werte bleiben leer. Die zusätzlichen Mittwoch-A/B-Ziehungen sind als eigene Ziehungstypen gekennzeichnet und nicht stillschweigend in die Kernserie eingemischt.

Als ergänzende historische Quelle wurde `LottoNumberArchive/lotto_api.json` verwendet. 4.870 Datensätze des Kernbestands konnten anhand von Datum und sechs Hauptzahlen abgeglichen werden; zwei Datumsabweichungen wurden nur bei eindeutig übereinstimmender Zahlenfolge zugeordnet. Alle 2.984 überlappenden Superzahlwerte stimmten ohne Abweichung überein. Das ist ein sekundärer Archivabgleich; die offizielle LOTTO-Historie wurde für die Regel- und Zeitabschnittsdefinition verwendet.

Die exakten kombinatorischen Portfoliozahlen bleiben davon unberührt. Für die historische Rückschau werden Kernserie und vollständige Serie getrennt ausgewertet, damit unterschiedliche historische Ziehungsformate transparent bleiben.


## Offizieller Archivabgleich der Zusatzzahl und Superzahl (2026-12-23)

Das offizielle historische WestLotto-Archiv wurde automatisiert gegen beide Projekt-Datensätze abgeglichen:
- Kernserie: 5.074 von 5.074 Ziehungen eindeutig zugeordnet; keine fehlenden oder mehrdeutigen Treffer.
- Vollständige 6aus49-Serie: 6.588 von 6.588 Ziehungssitzungen eindeutig zugeordnet; keine fehlenden oder mehrdeutigen Treffer.
- Kernserie: 3.615 Zusatzzahlen und 3.188 Superzahlen; null Abweichungen gegenüber dem offiziellen Archiv.
- Vollständige Serie: 5.129 Zusatzzahlen und 3.710 Superzahlen; nach Korrektur null Abweichungen.
- Zwei historische Datumsabweichungen von jeweils einem Tag wurden ausschließlich bei eindeutig übereinstimmenden sechs Hauptzahlen zugeordnet; die Projekt-Ziehungsdaten wurden nicht geändert.
- **262 Superzahl-Werte der historischen Mittwoch-A/B-Reihe wurden aus dem offiziellen Archiv korrigiert.** Die ursprünglichen Datensätze sind unter archive/historical-draws-6aus49-complete-pre-official-sz-correction.csv erhalten.

Die Superzahl von Mittwoch A und Mittwoch B kann unterschiedlich sein und wird deshalb pro Ziehungssitzung separat geführt. Die alte gemeinsame Zuordnung wurde nicht beibehalten.

## Erweiterter historischer Backtest auf 6.588 Ziehungssitzungen

Der Hauptzahlenvergleich wurde zusätzlich über die vollständige 6aus49-Reihe inklusive Mittwoch A/B ausgeführt. Die korrigierten Zusatzwerte beeinflussen diesen Sechszahlen-Backtest nicht.

| Kennzahl | V17 | V21-M | Differenz |
|---|---:|---:|---:|
| Ziehungen mit mindestens 3 Treffern | 4.487 | 4.522 | +35 |
| Ziehungen mit mindestens 4 Treffern | 295 | 302 | +7 |
| Ziehungen mit mindestens 5 Treffern | 9 | 10 | +1 |
| Ziehungen mit 6 Treffern | 0 | 0 | 0 |
| Durchschnittliche beste Trefferzahl | 2,727231 | 2,731330 | +0,004099 |

Paarweiser Vergleich: V21-M war in 675 Sitzungen besser, in 5.284 gleich und in 629 schlechter. Auch dies ist ein rein rückblickender Vergleich, keine Prognose.


## Expanding-window-Walk-forward (41 Fenster, 4.074 Testziehungen)

Der reproduzierbare Test in `tools/sf49_walk_forward.py` verwendet dieselbe Logik wie das Walk-forward-Labor der App:
- chronologische Kernserie mit 5.074 Ziehungen;
- die ersten 1.000 Ziehungen dienen als Training;
- anschließend 41 fortlaufende Testfenster mit jeweils 100 Ziehungen (letztes Fenster kürzer), insgesamt 4.074 Testziehungen;
- pro Fenster wird ein Frequenzportfolio ausschließlich aus den davorliegenden Ziehungen erstellt;
- Vergleich mit dem unveränderten V21-M und zehn strukturgetreuen Zufallspermutationen je Fenster.

Die Zufallskontrolle permutiert die Labels 1–49 des V21-M-Portfolios. Dadurch bleiben 48 Felder, 720 unterschiedliche Paare und die ausgeglichene Zahlenverwendung exakt erhalten. Die Zufallsportfolios besitzen daher dieselbe vollständige kombinatorische Trefferverteilung wie V21-M; nur die Zuordnung der Zahlenlabels ändert sich.

| Kennzahl über die Testfenster | Frequenzstrategie | festes V21-M | strukturgetreuer Zufall Ø |
|---|---:|---:|---:|
| Durchschnitt bester Treffer | 2,3834 | 2,7258 | 2,7416 |
| Ziehungen mit mindestens 3 Treffern | 1.469 | 2.760 | 2.818,3 |
| Ziehungen mit mindestens 4 Treffern | 112 | 193 | 198,5 |
| Ziehungen mit mindestens 5 Treffern | 3 | 4 | 4,4 |
| Ziehungen mit 6 Treffern | 0 | 0 | 0 |

Paarweiser Vergleich Frequenzstrategie gegen V21-M: Frequenzstrategie besser in 558 Testziehungen, Gleichstand in 1.674, schlechter in 1.842.

**Einordnung:** V21-M übertrifft die einfache Frequenzstrategie, liegt in diesem Test aber leicht unter dem Durchschnitt der strukturgetreuen Zufallspermutationen. Das ist ein wichtiger Gegencheck: Die verbesserte exakte Kombinationsabdeckung ist eine Eigenschaft der 48-Feld-Struktur und kein Beleg dafür, dass gerade diese konkreten Zahlenlabels künftige Ziehungen besser treffen. Es wurden keine p-Werte oder Signifikanzbehauptungen berechnet.


### Walk-forward auf der vollständigen 6.588er-Reihe

Zusätzlich wurde derselbe expanding-window-Test auf der vollständigen Reihe einschließlich Mittwoch A/B ausgeführt:
- 6.588 Sitzungen, 1.000 Trainingssitzungen zu Beginn;
- 56 Testfenster mit insgesamt 5.588 Testziehungen;
- zehn strukturgetreue Zufallspermutationen je Fenster.

| Kennzahl | Frequenzstrategie | festes V21-M | strukturgetreuer Zufall Ø |
|---|---:|---:|---:|
| Durchschnitt bester Treffer | 2,3919 | 2,7278 | 2,7344 |
| Ziehungen mit mindestens 3 Treffern | 2.046 | 3.792 | 3.844,7 |
| Ziehungen mit mindestens 4 Treffern | 162 | 266 | 254,6 |
| Ziehungen mit mindestens 5 Treffern | 6 | 9 | 4,2 |
| Ziehungen mit 6 Treffern | 0 | 0 | 0,1 |

Paarweiser Vergleich Frequenzstrategie gegen V21-M: Frequenzstrategie besser in 758 Sitzungen, Gleichstand in 2.342 und schlechter in 2.488.

Auch hier ist das Ergebnis gemischt: V21-M liegt bei 3+ und beim Durchschnitt leicht unter dem strukturgleichen Zufallsdurchschnitt, aber bei 4+ und 5+ darüber. Das ist keine statistische Signifikanzprüfung und kein Nachweis eines künftigen Vorteils.



## Top-K-Vier-Felder-Verfeinerung – unabhängige exakte Rangfolge (2026-12-23)

Ausgangsportfolio: 9.653.606 Kombinationen mit mindestens 3 Treffern. Vier Seeds mit je 1.200 Restarts, 80.000 Screening-Ziehungen und Top-20-Kandidaten wurden geprüft. Alle 80 behaltenen Kandidaten wurden anschließend vollständig über 13.983.816 Kombinationen enumeriert.

| Seed | Bester exakter Wert | Differenz zum Ausgangsportfolio |
|---|---:|---:|
| 20270316 | 9.653.800 | +194 |
| 20270317 | 9.653.596 | −10 |
| 20270318 | **9.653.840** | **+234** |
| 20270319 | 9.653.656 | +50 |

Seed 20270318, Kandidat 008, ist der neue aktive Stand in portfolio-v21m-exact.csv. Die Kandidatendatei bleibt zusätzlich unter candidates/portfolio-v21m-topk-seed20270318.csv erhalten. Der vorherige aktive Stand 9.653.606 wurde unter archive/portfolio-v21m-9653606-before-topk-seed20270318.csv archiviert.

Exaktes Histogramm des neuen aktiven Portfolios:
- 0 Treffer: 0
- 1 Treffer: 0
- 2 Treffer: 4.329.976
- 3 Treffer: 8.991.248
- 4 Treffer: 650.160
- 5 Treffer: 12.384
- 6 Treffer: 48
- Gesamt: 13.983.816
- Mindestens 3 Treffer: 9.653.840

Eine separate unabhängige CI-Prüfung bestätigte Struktur, exakte Enumeration und beide historischen Backtests.

### Historische Ergebnisse des neuen Kandidaten

| Datensatz / Kennzahl | V17 | Neuer V21-M | Differenz zu V17 |
|---|---:|---:|---:|
| Kernserie: mindestens 3 | 3.481 | 3.491 | +10 |
| Kernserie: mindestens 4 | 220 | 228 | +8 |
| Kernserie: mindestens 5 | 5 | 6 | +1 |
| Kernserie: Sechser | 0 | 0 | 0 |
| Vollserie: mindestens 3 | 4.487 | 4.519 | +32 |
| Vollserie: mindestens 4 | 295 | 300 | +5 |
| Vollserie: mindestens 5 | 9 | 10 | +1 |
| Vollserie: Sechser | 0 | 0 | 0 |

Gegenüber dem vorherigen aktiven Portfolio verbessert der neue Kandidat die Zahl der 3+-Ziehungen um 25 in der Kernserie und um 21 in der Vollserie. Die Zahl der 4+-Treffer sinkt gegenüber dem vorherigen Stand um 8 beziehungsweise 9; in der Vollserie gibt es einen 5+-Treffer weniger. Gegenüber V17 bleibt der neue Kandidat in allen drei Trefferklassen 3+, 4+ und 5+ besser.

**Wichtig:** Auch der neue Kandidat erzielt in keiner der 6.588 historischen Ziehungssitzungen einen Sechser. Das historische Sechser-Ziel bleibt daher ein eigener Optimierungszweig. Ein absichtlich eingebauter historischer Sechser wäre kein Nachweis besserer Zukunftschancen und muss getrennt vom exakten Abdeckungs-Beststand bewertet werden.



## Top-K-Verfeinerung Runde 2 – neuer strikter Beststand

Ausgangswert war 9.653.840. Vier Seeds mit jeweils 1.200 Restarts, 80.000 Screening-Ziehungen und Top-20-Kandidaten wurden erneut vollständig geprüft:

| Seed | Bester exakter Wert | Differenz zum Ausgangswert |
|---|---:|---:|
| 20270316 | **9.653.975** | **+135** |
| 20270317 | 9.653.894 | +54 |
| 20270318 | 9.653.840 | 0 |
| 20270319 | 9.653.826 | −14 |

Der neue aktive strikte Beststand ist portfolio-v21m-exact.csv. Er hat weiterhin 48 Felder, 720 verschiedene Zahlenpaare und eine ausgeglichene Zahlennutzung von 5–6 je Zahl. Die unabhängige exakte Prüfung und die historischen Backtests wurden erfolgreich abgeschlossen.

### Historische Werte des neuen strikten Beststands

| Datensatz / Kennzahl | V17 | Neuer V21-M | Differenz |
|---|---:|---:|---:|
| Kernserie: mindestens 3 | 3.481 | 3.501 | +20 |
| Kernserie: mindestens 4 | 220 | 229 | +9 |
| Kernserie: mindestens 5 | 5 | 6 | +1 |
| Kernserie: Sechser | 0 | 0 | 0 |
| Vollserie: mindestens 3 | 4.487 | 4.522 | +35 |
| Vollserie: mindestens 4 | 295 | 302 | +7 |
| Vollserie: mindestens 5 | 9 | 9 | 0 |
| Vollserie: Sechser | 0 | 0 | 0 |

## Separate historische-Sechser-Variante

Die strikte Suche mit 720 verschiedenen Paaren fand keine Ein-Feld- oder K4–K6-Reparatur, die einen historischen Sechser enthält. Deshalb wurde eine klar getrennte Variante mit gelockerter Paar-Eindeutigkeit geprüft.

Die beste Ein-Feld-Variante ist portfolio-v21m-historical-sixer.csv:
- Enthält die historische Ziehung vom 22.01.2011: 3, 7, 14, 19, 23, 35.
- Erzielt damit genau einen Sechser in der vollständigen historischen Serie mit 6.588 Ziehungssitzungen.
- 48 Felder, sechs verschiedene Zahlen je Feld und Zahlennutzung 5–6 bleiben erhalten.
- 717 statt 720 verschiedene Zahlenpaare; drei Paarwiederholungen.
- Exakte Abdeckung mit mindestens 3 Treffern: 9.635.939, also 18.036 weniger als beim strikten Beststand.

Historischer Backtest dieser Sondervariante über 6.588 Sitzungen:
- mindestens 3 Treffer: 4.502 (V17: 4.487)
- mindestens 4 Treffer: 300 (V17: 295)
- mindestens 5 Treffer: 10 (V17: 9)
- sechs Treffer: 1 (V17: 0)

Die Sondervariante erfüllt damit das historische Sechser-Ziel, hat aber eine geringere exakte Abdeckung und drei wiederholte Zahlenpaare. Sie bleibt eine separate Alternative; das strikte Portfolio bleibt der Standard-Beststand. Keine der beiden Varianten erhöht die Wahrscheinlichkeit einer zukünftigen Ziehung.



## Sechs-Felder-Exact-Max-Kandidat – nicht als Standard übernommen

Ein zusätzlicher K6-Reparaturlauf (Seed 20270307, 120 Restarts, 30.000 Screening-Ziehungen, Node-Limit 3.000.000) fand einen strukturell gültigen Kandidaten mit exakt 9.654.017 Kombinationen ab 3 Treffern. Das sind 42 mehr als beim aktiven Standardportfolio 9.653.975. Er ist in candidates/portfolio-v21m-sixfield-seed20270307-exactmax.csv archiviert und unabhängig zur Prüfung eingereicht.

Der kleine exakte Vorteil geht mit einem historischen Tausch einher:

| Vollserie 6.588 Sitzungen | Aktiver Standard | K6-Exact-Max |
|---|---:|---:|
| mindestens 3 Treffer | 4.522 | 4.509 |
| mindestens 4 Treffer | 302 | 304 |
| mindestens 5 Treffer | 9 | 8 |
| Sechser | 0 | 0 |

In der Kernserie erreicht der K6-Kandidat 3.489 Ziehungen mit 3+ Treffern, 231 mit 4+ und 5 mit 5+; der aktive Standard erreicht 3.501, 229 und 6. Der K6-Kandidat ist somit bei 4+ historisch leicht besser, aber bei 3+ und 5+ schlechter. Da der exakte Vorsprung nur 42 von 13.983.816 Kombinationen beträgt, bleibt der historisch ausgewogenere Kandidat 9.653.975 der aktive Standard. Der K6-Kandidat bleibt als exakte Alternative archiviert.



## Top-K-Paarprüfung – 9.654.093-Alternative

Eine weitere Vier-Felder-Top-K-Runde ab dem aktiven Standard 9.653.975 fand zwei verschiedene Portfolios mit demselben exakten Wert von 9.654.093 (+118). Beide sind strukturell gültig und behalten 720 verschiedene Paare sowie die 5–6-Balance. Sie liegen unter:
- candidates/portfolio-v21m-topk-20270316-seed-16-field018.csv
- candidates/portfolio-v21m-topk-20270319-seed-19-field013.csv

Beide Kandidaten haben identische historische Kennzahlen:

| Datensatz / Kennzahl | Aktiver Standard | 9.654.093-Alternativen |
|---|---:|---:|
| Kernserie: mindestens 3 | 3.501 | 3.494 |
| Kernserie: mindestens 4 | 229 | 230 |
| Kernserie: mindestens 5 | 6 | 6 |
| Vollserie: mindestens 3 | 4.522 | 4.512 |
| Vollserie: mindestens 4 | 302 | 301 |
| Vollserie: mindestens 5 | 9 | 10 |
| Vollserie: Sechser | 0 | 0 |
| Mittlere beste Trefferzahl, Vollserie | 2,733607 | 2,732089 |

Die Alternativen haben in der Vollserie einen historischen 5+-Treffer mehr, aber zehn 3+-Sitzungen und eine 4+-Sitzung weniger; die mittlere beste Trefferzahl ist geringfügig niedriger. Sie sind deshalb als 5+-gewichtete Alternativen archiviert, nicht als Standard übernommen. Der aktive Standard bleibt die ausgewogenere Variante mit 9.653.975 exakter 3+-Abdeckung und den besseren historischen 3+/4+-Werten.



## Gepaarte statistische Validierung gegen V17

Die historischen Unterschiede des aktiven Standards wurden zusätzlich mit zweiseitigen exakten Binomialtests (Best-Hit-Vergleich) und exakten McNemar-Tests (Schwellen 3+, 4+, 5+, 6+) geprüft. Über alle 10 Tests wurde Benjamini-Hochberg korrigiert.

| Test | Kernserie p | Vollserie p |
|---|---:|---:|
| Best-Hit-Sign-Test | 0,3128 | 0,2127 |
| 3+-McNemar | 0,5209 | 0,3137 |
| 4+-McNemar | 0,4944 | 0,6465 |
| 5+-McNemar | 1,0000 | 1,0000 |
| 6+-McNemar | 1,0000 | 1,0000 |

Alle BH-korrigierten q-Werte betragen 1,0000; kein Test erreicht das vorab gesetzte Ziel q < 0,01. Die beobachteten historischen Abweichungen zwischen V17 und V21-M sind damit statistisch nicht signifikant. Die exakte kombinatorische Abdeckung bleibt ein reproduzierbarer mathematischer Vergleich fester Portfolios, aber die Backtests liefern keinen statistischen Nachweis einer zukünftigen Vorteilhaftigkeit.



## Top-K-Runde 3 – Seeds 20270320 bis 20270323

Alle 80 zurückbehaltenen Kandidaten wurden exakt geprüft. Die besten Werte je Seed:
- 20270320: 9.654.041 (+66 zum aktiven Standard)
- 20270321: 9.653.976 (+1)
- 20270322: 9.654.041 (+66)
- 20270323: 9.654.093 (+118)

Damit wurde der bereits archivierte 9.654.093-Wert reproduziert, aber kein neuer höherer Wert gefunden. Die Entscheidung zwischen Standard und 5+-gewichteter Alternative bleibt unverändert.



## Vertiefte Top-K-Runde 4 – neuer Exact-Max-Kandidat

Die vier Seeds 20270324–20270327 wurden mit 2.400 Restarts, 120.000 Screening-Ziehungen und jeweils 30 exakt enumerierten Kandidaten geprüft:

| Seed | Bester exakter 3+-Wert | Differenz zum aktiven Standard |
|---|---:|---:|
| 20270324 | 9.654.041 | +66 |
| 20270325 | 9.654.322 | +347 |
| 20270326 | **9.654.386** | **+411** |
| 20270327 | 9.653.976 | +1 |

Der Seed-20270326-Kandidat 001 wurde unabhängig strukturell und exakt bestätigt. Datei: [portfolio-v21m-deep-seed20270326-candidate001.csv](../candidates/portfolio-v21m-deep-seed20270326-candidate001.csv).

Sein exaktes Histogramm: 0 Treffer 0; 1 Treffer 0; 2 Treffer 4.329.430; 3 Treffer 8.991.794; 4 Treffer 650.160; 5 Treffer 12.384; 6 Treffer 48. Gesamt 13.983.816; mindestens 3: 9.654.386.

Historischer Vergleich zum aktiven Standard:
- Kernserie: 3+ 3.502 statt 3.501; 4+ 225 statt 229; 5+ 6 statt 6.
- Vollserie: 3+ 4.521 statt 4.522; 4+ 300 statt 302; 5+ 9 statt 9.
- Mittlere beste Trefferzahl der Vollserie: 2,733151 statt 2,733607.

Der Kandidat ist damit der bisher höchste exakte 3+-Wert (+411), verliert im historischen Rückblick aber zwei 4+-Sitzungen in der Vollserie und vier in der Kernserie; die mittlere beste Trefferzahl ist leicht niedriger. Er bleibt als Exact-Max-Alternative archiviert. Der aktive Standard 9.653.975 bleibt vorerst bestehen, weil er die ausgewogenere historische 3+/4+-Leistung zeigt. Die Abweichungen sind klein und nicht als Prognose zu verstehen.
