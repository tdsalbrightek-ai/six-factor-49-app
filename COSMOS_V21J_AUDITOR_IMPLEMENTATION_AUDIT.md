# SIX FACTOR 49 – V21-J ausführbarer Auditor und Konstruktions-Prototyp

Stand: 23.12.2026  
Branch: `finalization`  
Status: Auditor implementiert, kompiliert und gegen V17 geprüft; Greedy-Konstruktion noch nicht erfolgreich.

## Neue Datei

`tools/sf49_audit.cpp`

C++17-Programm mit drei Modi:
- `validate`: prüft 48 Felder × 6 Zahlen, Zahlenbereich, Duplikate, 720 eindeutige Zahlenpaare und Zahlennutzung von fünf oder sechs je Zahl.
- `exact`: enumeriert alle 13.983.816 möglichen 6-aus-49-Kombinationen und erstellt das Histogramm der besten Feldtrefferzahl.
- `search`: experimenteller randomisierter Greedy-Konstruktionsversuch. Er ist ausdrücklich kein vollständiger Optimierer und darf nur Kandidaten erzeugen, die anschließend mit `validate` und `exact` geprüft werden.

## Reproduzierbarer Build

```bash
g++ -O3 -march=native -std=c++17 -o sf49_audit tools/sf49_audit.cpp
```

## Tatsächlich ausgeführte Prüfung

Die Datei `portfolio-v17.csv` aus Branch `finalization` wurde lokal unverändert als Testeingabe verwendet.

Build: erfolgreich.  
Validierung: erfolgreich.

Exakte Enumeration ergab:

| Bestes Feld | Anzahl |
|---:|---:|
| 0 Treffer | 0 |
| 1 Treffer | 0 |
| 2 Treffer | 4.332.703 |
| 3 Treffer | 8.988.521 |
| 4 Treffer | 650.160 |
| 5 Treffer | 12.384 |
| 6 Treffer | 48 |
| **Summe** | **13.983.816** |

Zusammenfassende Kennzahlen:
- Best ≥3: 9.651.113
- Best ≥4: 662.592
- Best ≥5: 12.432
- Best =6: 48

Damit reproduziert der neue Auditor die bisher dokumentierten V17-Werte exakt. Das ist eine unabhängige Implementierung der Vollenumeration, aber noch kein unabhängiger mathematischer Beweis der Optimalität.

## Konstruktionsversuch

Der Greedy-Prototyp wurde mit zehn Versuchen und 10.000er Screeninggröße ausgeführt. Er erzeugte null vollständige, strukturell gültige Portfolios. Die Ursache ist die starke Kopplung der Paarbedingungen und der Zahlennutzungsgrenzen: frühe Zufallsentscheidungen können spätere Felder blockieren.

Das ist ein negatives, aber nützliches Ergebnis. Der Prototyp wird nicht als erfolgreicher Optimierer ausgegeben. Für die nächste Stufe ist Backtracking/Constraint Programming oder ein gezielter k-Feld-Neuaufbau mit Reparaturschritten erforderlich.

## Grenzen

- Der Greedy-Modus optimiert keine Trefferabdeckung; er ist nur ein erster Konstruktionstest.
- Die Stichprobenparameter im Suchmodus ändern nicht die exakte Bewertung.
- Es wurde kein neuer Kandidat freigegeben.
- V17, V20, historische Daten, öffentliche App und `main` wurden nicht geändert.
- Keine Aussage über die Wahrscheinlichkeit künftiger Ziehungen.

## Nächster Schritt

Den Greedy-Prototyp durch einen constraint-basierten Mehrfeld-Neuaufbau ersetzen:
1. V17 als unveränderliche Basis.
2. 4–12 Felder entfernen.
3. Neue Felder mit Paar- und Zahlennutzungsrestriktionen gemeinsam suchen.
4. Abdeckungsänderungen inkrementell bewerten.
5. jeden Rekordkandidaten mit diesem exakten Auditor vollständig prüfen.
