# SIX FACTOR 49 – V21-B Exakte Kombinationsraum-Prüfung

Stand: 23.12.2026  
Branch: `finalization`  
Status: reproduzierbarer Forschungsbenchmark, keine Freigabe als Spielstrategie  
V17, V20, historische Daten und öffentliche App wurden nicht verändert.

## 1. Fragestellung

Wie gut decken drei unterschiedliche 48-Felder-Portfolios den vollständigen LOTTO-6aus49-Kombinationsraum ab, wenn jede mögliche Sechserziehung genau einmal durchgerechnet wird?

Verglichen wurden:
1. das vollständige eingefrorene V17-Portfolio mit 48 Feldern;
2. ein balanciertes zyklisches Konstruktionsportfolio (48 Felder);
3. ein reproduzierbares Zufallsportfolio mit Seed 123456789 (48 Felder).

Es wurden alle `C(49,6) = 13.983.816` möglichen Ziehungen enumeriert. Für jede Ziehung wurden die Treffer jedes Feldes berechnet und die beste Feldtrefferzahl bestimmt.

## 2. Definitionen

- `Best ≥k`: Anzahl möglicher Ziehungen, bei denen mindestens ein Feld des Portfolios mindestens k Treffer hat.
- `BestHitHistogram`: Anzahl Ziehungen, deren bestes Feld genau 0, 1, 2, 3, 4, 5 oder 6 Treffer erzielt.
- Es wird nur die Abdeckung im mathematischen Kombinationsraum gemessen. Keine historischen Ziehungen, keine Häufigkeiten, keine Vorhersage.
- Ein Portfolio mit 48 Feldern hat stets dieselbe Anzahl gekaufter Felder; die Werte sind keine Gewinnwahrscheinlichkeitsprognose für eine bestimmte zukünftige Ziehung.

## 3. Exakte Ergebnisse

| Kennzahl | V17 – 48 Felder | Zyklisch balanciert – 48 | Zufall Seed 123456789 – 48 |
|---|---:|---:|---:|
| Ø beste Trefferzahl | **2,73843828** | 2,38875848 | 2,64003881 |
| Bestes Feld ≥3 | **9.651.113** | 5.092.225 | 8.295.835 |
| Bestes Feld ≥4 | **662.592** | 407.007 | 645.801 |
| Bestes Feld ≥5 | **12.432** | 10.079 | 12.420 |
| Bestes Feld =6 | **48** | **48** | **48** |
| Histogramm bestes Feld =0 | 0 | 0 | 0 |
| Histogramm bestes Feld =1 | 0 | 73.032 | 3.919 |
| Histogramm bestes Feld =2 | 4.332.703 | 8.818.559 | 5.684.062 |
| Histogramm bestes Feld =3 | 8.988.521 | 4.685.218 | 7.650.034 |
| Histogramm bestes Feld =4 | 650.160 | 396.928 | 633.381 |
| Histogramm bestes Feld =5 | 12.384 | 10.031 | 12.372 |
| Histogramm bestes Feld =6 | 48 | 48 | 48 |

Kontrollsumme je Histogramm: exakt 13.983.816.

## 4. Wichtigste Erkenntnis

V17 erreicht bei 48 Feldern exakt die bekannten theoretischen Obergrenzen für:
- Ziehungen mit mindestens 4 Treffern: 662.592;
- Ziehungen mit mindestens 5 Treffern: 12.432;
- Sechserziehungen: 48.

Das bedeutet: Innerhalb dieser 48-Felder-Struktur gibt es keine Verbesserung mehr bei diesen drei Kennzahlen. V17 verteilt diese hochgradigen Trefferereignisse vollständig überschneidungsfrei bzw. erreicht die entsprechende Packungsobergrenze.

Bei mindestens 3 Treffern erreicht V17 9.651.113 mögliche Ziehungen. Das liegt deutlich über den beiden hier geprüften Vergleichsportfolios. Für diese ≥3-Kennzahl wurde in diesem Lauf keine globale Optimalität bewiesen.

**Konsequenz:** V17 ist ein außergewöhnlich starker kombinatorischer Referenzpunkt. Wir dürfen es nicht durch eine neue Heuristik ersetzen, nur weil diese auf historischen Daten oder einzelnen Kennzahlen gut aussieht.

## 5. Interpretation und Grenzen

- Der Benchmark sagt nichts darüber aus, welche Zahlen in einer künftigen Ziehung wahrscheinlicher sind.
- Jede einzelne 6er-Kombination bleibt gleich wahrscheinlich.
- Die 48 Felder decken den Kombinationsraum strukturell ab; sie erhöhen nicht die Wahrscheinlichkeit einer bestimmten Ziehung über die Anzahl der gekauften Felder hinaus.
- Das zufällige Vergleichsportfolio ist nur ein reproduzierbarer Einzel-Seed, keine Schätzung des Mittelwerts aller Zufallsportfolios.
- Das zyklische Konstruktionsportfolio ist eine konkrete Baseline, nicht der bestmögliche balancierte Entwurf.
- Der Test vergleicht nur die Abdeckung für mindestens k Treffer in mindestens einem Feld; die Anzahl mehrerer Gewinnfelder pro Ziehung ist eine zusätzliche Kennzahl für spätere Analysen.

## 6. Konsequenz für V21

1. V17 wird als kombinatorischer Champion/Referenzportfolio eingefroren.
2. Keine Änderung der 48 V17-Felder.
3. Neue Optimierung konzentriert sich zunächst auf zusätzliche Kriterien, die V17 nicht bereits maximal erfüllt, insbesondere:
   - Verbesserung der ≥3-Abdeckung, ohne die exakten ≥4/≥5/6-Maxima zu verlieren;
   - Verringerung der Häufigkeit von Ziehungen mit nur einem oder zwei Treffern im besten Feld (hier bei V17 bereits null bei 0/1);
   - robuste Verteilung der Anzahl der Felder mit 3+ Treffern;
   - Kosten-/Auszahlungsmodell nur mit echten Verkaufs- bzw. Gewinnerdaten.
4. Jeder Kandidat wird erneut vollständig über alle 13.983.816 Kombinationen geprüft.
5. Kein Merge, kein Deployment und keine Änderung der öffentlichen App ohne ausdrückliche Freigabe.

## 7. Reproduzierbarkeit

Die Auswertung wurde mit einem C++17-Programm durchgeführt:
- Enumerierung aller streng aufsteigenden Sechserkombinationen aus 1…49;
- Darstellung jeder Ziehung und jedes Feldes als 49-Bit-Maske;
- Trefferzahl über Popcount der bitweisen Schnittmenge;
- vollständige Zählung und Histogramm;
- Compileroptionen: `g++ -O3 -march=native -std=c++17`.

Eingabedatei V17: `portfolio-v17.csv`, Blob-SHA `78ac0c0541a101c5f4a4e159c04c2eb9a45594e6`.

## 8. Externe methodische Einordnung

Die Formulierung als Set-Covering-/Lottery-Wheeling-Problem ist in der Operations-Research-Literatur etabliert. Jans und Degraeve (2008) beschreiben die Set-Covering-Formulierung und die Schwierigkeit durch Symmetrien. Mohammadi und Nakhaei Kamal Abadi (2012) beschreiben eine Metaheuristik mit randomisierten Prioritäten und Nachbarschaftssuche. Eine aktuelle Forschungsarbeit von Liu et al. (2024/2025) warnt außerdem, dass reine Coverage-Maximierung unter Budgetrestriktionen nicht automatisch jede Preis- oder Mehrfachgewinnkennzahl optimiert.

Quellen:
- Jans & Degraeve (2008), *A note on a symmetrical set covering problem: The lottery problem*: https://doi.org/10.1016/j.ejor.2007.01.039
- Mohammadi & Nakhaei Kamal Abadi (2012), *Heuristic algorithm for solving the integer programming of the lottery problem*: https://doi.org/10.1016/j.scient.2012.04.015
- Liu, Liu & Teo (2024/2025), *From Coverage to Pairwise-Overlap: Lottery Number Selection under Budget Constraints*: https://papers.ssrn.com/sol3/papers.cfm?abstract_id=4756280
- Covering Repository: https://www.coveringrepository.com/default.aspx
- La Jolla Covering Repository: https://dmgordon.org/covering-designs/
