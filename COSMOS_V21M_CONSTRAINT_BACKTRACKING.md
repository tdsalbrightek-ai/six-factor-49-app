# SIX FACTOR 49 – V21-M Constraint-guided Backtracking

Stand: 23.12.2026  
Branch: `finalization`

## Ziel

Der zufällige V21-K/L-Ansatz wurde durch eine gezielte Tiefensuche ersetzt. Für jeweils vier ausgewählte V17-Felder werden deren 24 Zahlenplätze als Multimenge neu auf vier Felder verteilt.

## Harte Nebenbedingungen während der Suche

1. Die 44 nicht ausgewählten Felder bleiben unverändert.
2. Die Häufigkeit jeder Zahl in den vier Quellfeldern bleibt erhalten, weil nur dieselben 24 Slots neu gruppiert werden.
3. Jedes neue Feld enthält sechs verschiedene Zahlen.
4. Jedes Zahlenpaar muss gegenüber den 44 unveränderten Feldern und den zuvor konstruierten neuen Feldern neu sein.
5. Die fertige 48-Felder-Struktur wird zusätzlich mit dem vollständigen Strukturvalidator geprüft.

Die Tiefensuche setzt ein Zahlenpaar unmittelbar beim Einfügen in die Paarbelegungsmaske. Bei einem Konflikt wird der Zweig sofort verworfen (Backtracking).

## Technischer Status

- `tools/sf49_repair.cpp` wurde auf Branch `finalization` ersetzt und anschließend erneut aus GitHub zurückgelesen.
- Zwei Quellcodeprobleme bei der ersten Überarbeitung (temporärer Vektor und fehlerhafte Slot-Zuweisung) wurden vor dem Abschluss korrigiert.
- Der Code ist damit inhaltlich geprüft, aber noch **nicht kompiliert oder ausgeführt**.
- Die vorhandene GitHub-Actions-Datei wurde erkannt; für die letzten Commits wurde über die verfügbare Schnittstelle noch kein Workflow-Lauf zurückgegeben.
- Es wird daher kein Laufzeit- oder Optimierungsergebnis behauptet.

## Aufruf nach erfolgreichem Build

```bash
g++ -O3 -std=c++17 -Wall -Wextra -Wpedantic -o sf49_repair tools/sf49_repair.cpp
./sf49_repair portfolio-v17.csv 2000 50000 20261223 2000000
```

Argumente: Portfolio, Anzahl zufälliger Vier-Feld-Auswahlen, Screening-Stichprobe, Seed, maximales Suchknotenbudget je Auswahl.

## Akzeptanzkriterien

Jeder gefundene Kandidat muss:
- den Strukturvalidator bestehen,
- gegen V17 mit identischer Stichprobe verglichen werden,
- bei möglicher Verbesserung vollständig über alle 13.983.816 Kombinationen enumeriert werden,
- alle exakten Kennzahlen von V17 mindestens erhalten, bevor eine Verbesserung bei ≥3 geprüft wird.

Eine Screening-Verbesserung allein reicht nicht. Keine Änderung an V17, `main`, Live-App oder Vorwärtstest.
