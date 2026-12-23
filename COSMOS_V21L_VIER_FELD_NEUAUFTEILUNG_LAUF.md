# SIX FACTOR 49 – V21-L Ausführung des Vier-Feld-Neuaufteilers

Stand: 23.12.2026  
Branch: `finalization`

## Tatsächliche Ausführung

Der Quellcode `tools/sf49_repair.cpp` wurde aus dem Branch geladen und lokal mit `g++ -O3 -std=c++17` kompiliert. Die eingefrorene Datei `portfolio-v17.csv` wurde als Eingabe verwendet.

Aufruf:

```bash
./sf49_repair portfolio-v17.csv 200000 50000 20261223
```

Ergebnis:

```
seed=20261223
trials=200000
sample=50000
baseline_ge3=34427
structurally_valid=0
best_ge3=34427
```

Es wurde kein strukturell zulässiger Vier-Feld-Neuaufteilungs-Kandidat gefunden. Deshalb gab es keinen Kandidaten für ein Screening und keine vollständige Kandidaten-Enumeration.

## Interpretation

Der Zufallsansatz verteilt die 24 Zahlenplätze von vier Feldern neu. Die globale Zahlennutzung bleibt dadurch erhalten. Die 15 Zahlenpaare je Feld müssen aber gleichzeitig aus dem noch nicht belegten Paarraum stammen. Bei 720 bereits verwendeten Paaren ist der zulässige Raum stark eingeschränkt.

Das Ergebnis ist ein belastbarer Laufzeitbefund für genau diese Implementierung, Stichprobengröße und Seed – kein Beweis, dass es keine gültige Vier-Feld-Neuaufteilung gibt.

## Qualitätskontrolle

- Eingabe-V17 blieb unverändert.
- Es wurde kein Kandidat geschrieben.
- Kein Treffer-Vorteil behauptet.
- Keine vollständige Enumeration eines Kandidaten nötig, da keiner existiert.
- Öffentliche App, `main`, Ziehungsdaten und V20-Vorwärtstest blieben unangetastet.

## Konsequenz

Die zufällige 24-Zahlen-Neuaufteilung ist zu ineffizient. Der nächste Algorithmus muss die Paarbedingungen während der Konstruktion berücksichtigen, statt erst nach einer zufälligen Permutation zu prüfen. Dafür ist ein Constraint-Solver oder ein Backtracking-Verfahren mit frühzeitigem Paar- und Zahlennutzungs-Pruning erforderlich.

V17 bleibt Referenz-Champion.
