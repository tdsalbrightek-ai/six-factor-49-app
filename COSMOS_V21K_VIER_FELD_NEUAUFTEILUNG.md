# SIX FACTOR 49 – V21-K Vier-Feld-Neuaufteilung (Suchprototyp)

Stand: 23.12.2026  
Branch: `finalization`  
Status: Quellcode angelegt; noch nicht kompiliert oder ausgeführt; keine Ergebnisbehauptung.

## Was neu ist

`tools/sf49_repair.cpp` implementiert eine größere lokale Nachbarschaft als die bisherigen Ein-Zahl-Tausche:

1. Vier der 48 V17-Felder werden ausgewählt.
2. Die 24 Zahlenplätze dieser vier Felder werden gemeinsam neu auf vier Felder verteilt.
3. Dadurch bleibt die globale Häufigkeit jeder Zahl unverändert.
4. Jeder Kandidat wird auf sechs verschiedene Zahlen je Feld, globale Paar-Eindeutigkeit und Zahlennutzung fünf/sechs geprüft.
5. Zulässige Kandidaten werden auf einer reproduzierbaren Stichprobe von 6-aus-49-Kombinationen nach Best ≥3 bewertet.
6. Ein neuer Stichprobenrekord wird als `sf49-repair-candidate.csv` ausgegeben.

## Build und Aufruf

```bash
g++ -O3 -std=c++17 -o sf49_repair tools/sf49_repair.cpp
./sf49_repair portfolio-v17.csv 100000 30000 20261223
```

Argumente:
- Anzahl Versuche (hier 100.000);
- Stichprobengröße (hier 30.000);
- Zufallsseed (hier 20261223).

## Methodische Einordnung

Das Verfahren verändert vier Felder gemeinsam und erhält deren 24 Zahlenplätze als Multimenge. Es ist damit ein echter Vier-Feld-Repartitionierungsversuch, nicht bloß ein unabhängiger Tausch zweier Felder.

Die Suche ist heuristisch und unvollständig. Sie durchsucht nicht alle möglichen Neuaufteilungen. Die Stichprobenbewertung ist nur ein Filter. Ein ausgegebener Kandidat ist kein neuer Champion.

## Pflichtprüfung eines Kandidaten

1. `sf49_audit validate sf49-repair-candidate.csv`
2. `sf49_audit exact sf49-repair-candidate.csv`
3. Histogramm gegen die V17-Referenz vergleichen.
4. Nur akzeptieren, wenn Best ≥3 strikt steigt und Best ≥4, ≥5 sowie =6 exakt nicht sinken.
5. Kandidat mit zweitem unabhängigen Prüflauf bestätigen.

## Status und Schutzregeln

Der Quellcode wurde auf Branch `finalization` gespeichert. In diesem Schritt wurde keine lokale Ausführung oder Kompilierung bestätigt. Daher werden keine Trefferwerte oder Verbesserungen behauptet.

V17, historische Daten, V20-Vorwärtstest, öffentliche App und `main` bleiben unverändert. Kein Merge und kein Deployment.

Die kombinatorische Portfolioabdeckung verändert nicht die Wahrscheinlichkeit einer bestimmten Zahlenkombination bei einer fairen Ziehung.
