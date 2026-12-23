# SIX FACTOR 49 – V21-N Exakter Kandidatenbenchmark

Stand: 23.12.2026  
Branch: `finalization`

## Ergebnis

Ein mit dem Constraint-Backtracking erzeugter Kandidat wurde lokal strukturell validiert und anschließend vollständig über alle 13.983.816 möglichen 6-aus-49-Kombinationen enumeriert.

Die verwendeten Programme wurden lokal mit `g++ -O3 -std=c++17 -Wall -Wextra -Wpedantic` kompiliert. Während des Builds und Tests wurde ein Indexfehler im Paar-Bitset erkannt: Der Schlüssel für das Paar 48–49 ist 2401, daher benötigt die Bitmaske 2402 Bits. Dieser Fehler wurde sowohl in `sf49_repair.cpp` als auch in `sf49_audit.cpp` korrigiert.

Zusätzlich wurde ein Backtracking-Fehler behoben: Bei erfolglosem Rücksprung aus einer vollständig gebildeten Feldgruppe werden deren 15 Paarmarkierungen nun wieder entfernt.

## Suchlauf

Aufruf:

```bash
./sf49_repair portfolio-v17.csv 10 1000 20261223 200000
```

Ergebnis:

```
seed=20261223
restarts=10
sample=1000
node_limit=200000
baseline_ge3=699
solutions=10
valid_candidates=3
best_ge3=703
total_nodes=42939
```

Die Stichprobe diente nur zur Kandidatenauswahl. Sie ist nicht der endgültige Leistungsnachweis.

## Vollständige Enumeration

| Kennzahl | V17 | Kandidat | Differenz |
|---|---:|---:|---:|
| Genau 0 Treffer | 0 | 0 | 0 |
| Genau 1 Treffer | 0 | 0 | 0 |
| Genau 2 Treffer | 4.332.703 | 4.332.695 | −8 |
| Genau 3 Treffer | 8.988.521 | 8.988.529 | +8 |
| Genau 4 Treffer | 650.160 | 650.160 | 0 |
| Genau 5 Treffer | 12.384 | 12.384 | 0 |
| Genau 6 Treffer | 48 | 48 | 0 |
| Gesamt | 13.983.816 | 13.983.816 | 0 |
| Mindestens 3 Treffer | 9.651.113 | 9.651.121 | **+8** |
| Mindestens 4 Treffer | 662.592 | 662.592 | 0 |
| Mindestens 5 Treffer | 12.432 | 12.432 | 0 |

## Struktur

- 48 Felder mit je sechs verschiedenen Zahlen.
- 720 verschiedene Zahlenpaare, keine Paarwiederholung.
- Zahlenverwendung bleibt ausgeglichen (jede Zahl fünf- oder sechsmal).
- Nur die Felder 1, 40 und 47 unterscheiden sich von V17; die übrigen 45 Felder sind identisch.
- Der Kandidat wurde mit dem unabhängigen Strukturvalidator akzeptiert.

## Einordnung

Das ist ein echter, exakt nachgewiesener Zuwachs von acht Kombinationen im Bereich ≥3 Treffer gegenüber V17, bei unveränderten theoretischen Packungsgrenzen für ≥4, ≥5 und sechs Treffer.

Der Zuwachs ist relativ klein: 8 von 13.983.816 möglichen Ziehungen. Er bedeutet keine erhöhte Wahrscheinlichkeit, dass eine konkrete faire Ziehung getroffen wird, und ist kein Nachweis einer Vorhersagefähigkeit. Er verbessert ausschließlich die exakte Abdeckungseigenschaft dieses 48-Felder-Portfolios.

Der Kandidat wurde anhand einer kleinen 1.000-Ziehungen-Zufallsstichprobe ausgewählt. Die vollständige Enumeration bestätigt seine mathematische Abdeckung, aber für eine belastbare Optimierungsentscheidung sind weitere unabhängige Suchläufe und Kandidatenvergleiche erforderlich.

## Entscheidung

Der Kandidat wird als `V21-N candidate` separat gespeichert. V17 bleibt unverändert und Referenz. Kein Merge, keine Änderung an `main` und keine Bereitstellung in der Live-App.
