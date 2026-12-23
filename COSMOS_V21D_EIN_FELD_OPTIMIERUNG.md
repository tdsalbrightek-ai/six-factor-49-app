# SIX FACTOR 49 – V21-D Lokale Ein-Feld-Suche auf V17

Stand: 23.12.2026  
Branch: `finalization`  
Status: abgeschlossene lokale Suche; V17 unverändert; keine Freigabe als Spielstrategie.

## Fragestellung

Lässt sich die exakte Abdeckung von V17 bei mindestens drei Treffern verbessern, wenn genau eine Zahl in genau einem Feld ersetzt wird und dabei folgende Strukturbedingungen erhalten bleiben?

- 48 Felder mit sechs Zahlen;
- Zahlennutzungshäufigkeit jeder Zahl bleibt unverändert (5 oder 6);
- keine wiederholten Zahlenpaare zwischen den Feldern;
- damit bleiben paarweise Feldüberschneidungen höchstens 1;
- die exakten V17-Packungswerte für mindestens 4, mindestens 5 und genau 6 Treffer bleiben erhalten.

## Suchraum

Aus dem eingefrorenen V17-Portfolio wurden alle einfachen Ein-Zahl-Austausche enumeriert, die die oben genannten strukturellen Bedingungen erfüllen.

Ergebnis: **47 zulässige Ein-Zahl-Austausche**.

Jeder dieser 47 Kandidaten wurde anschließend gegen den vollständigen Kombinationsraum von 13.983.816 möglichen Ziehungen bewertet. Für jede Ziehung wurde geprüft, ob mindestens eines der 48 Felder mindestens drei Treffer erreicht.

## Ergebnis

- V17-Basis: **9.651.113** Ziehungen mit mindestens drei Treffern.
- Zulässige Ein-Zahl-Kandidaten: **47**.
- Kandidaten mit Verbesserung gegenüber V17: **0**.
- Bester Kandidat in dieser Nachbarschaft: V17 selbst mit **9.651.113**.

Damit ist V17 ein lokales Optimum gegenüber allen getesteten Ein-Zahl-Austauschen unter den festgelegten Nebenbedingungen.

Die Suche beweist ausdrücklich **keine globale Optimalität**. Mehrfachänderungen, kombinierte Feldtauschoperationen oder andere zulässige Konstruktionen wurden nicht vollständig untersucht.

## Bedeutung

Die erste einfache Optimierungsrichtung ist ausgeschöpft: Es reicht nicht, nur eine Zahl in einem Feld auszutauschen. Jeder strukturell zulässige Einzelaustausch verschlechterte die ≥3-Abdeckung oder ließ sie jedenfalls nicht steigen.

Der nächste sinnvolle Schritt ist eine Mehrfach-Trade-Suche:
1. mindestens zwei Felder gemeinsam verändern;
2. Paar-Eindeutigkeit und Zahlennutzungsbalance global erhalten;
3. Kandidaten zunächst mit deterministischen Stichproben vorfiltern;
4. jeden aussichtsreichen Kandidaten vollständig über 13.983.816 Ziehungen enumerieren;
5. V17 nur ersetzen, wenn ein Kandidat die exakte ≥3-Abdeckung verbessert und sämtliche übrigen Referenzwerte erhält.

## Reproduzierbarkeit

- Eingabedatei: `portfolio-v17.csv`
- Eingabe-Blob-SHA: `78ac0c0541a101c5f4a4e159c04c2eb9a45594e6`
- Baseline ≥3: 9.651.113
- Anzahl zulässiger Einzeländerungen: 47
- Exakt geprüfte Einzeländerungen: 47
- Verbesserungen: 0

V17 wurde nicht geändert. V20, historische Ziehungsdaten und öffentliche App wurden nicht geändert.

## Grenze

Dies ist eine kombinatorische Portfolio-Optimierung. Sie verändert nicht die Wahrscheinlichkeit einer bestimmten Sechserkombination bei einer fairen Ziehung. Ein höherer ≥3-Abdeckungswert beschreibt nur die Struktur eines Portfolios über den vollständigen Kombinationsraum.
