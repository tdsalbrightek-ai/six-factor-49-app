# SIX FACTOR 49 – V21-H Mehrfeld-Zyklus-Nachbarschaft

Stand: 23.12.2026  
Branch: `finalization`  
Status: Kein zulässiger Kandidat gefunden; V17 unverändert.

## Ziel

Prüfung einer Mehrfeldoperation, die über drei bis acht Felder jeweils genau eine Zahl zyklisch weitergibt. Eine solche Rotation erhält automatisch die globale Häufigkeit jeder Zahl, weil jede abgegebene Zahl genau einmal in ein anderes Feld gelangt.

## Ausgangsdaten

- Portfolio: `portfolio-v17.csv`
- 48 Felder mit jeweils sechs verschiedenen Zahlen
- 720 unterschiedliche feldinterne Zahlenpaare
- Keine zwei Felder teilen mehr als eine Zahl
- Zahlennutzung: unverändert zu halten

## Verfahren

Es wurden 250.000 reproduzierbare zufällige Versuche mit 3 bis 8 verschiedenen Feldern ausgeführt. Pro Feld wurde eine Position ausgewählt; die ausgewählten Zahlen sollten zyklisch in das jeweils nächste Feld übertragen werden.

Ein Kandidat wurde nur dann akzeptiert, wenn:
1. jedes Feld weiterhin sechs verschiedene Zahlen enthielt,
2. alle 720 Zahlenpaare global eindeutig blieben,
3. kein Feldpaar mehr als eine Zahl gemeinsam hatte.

## Ergebnis

- Versuche: 250.000
- Strukturkonforme Kandidaten: 0

Damit gab es in dieser konkreten zufälligen Ein-Zahl-pro-Feld-Rotationsfamilie keinen Kandidaten für ein Treffer-Screening oder eine Vollenumeration.

## Interpretation und Grenzen

Das Ergebnis zeigt, dass einfache zufällige Mehrfeld-Zyklen unter den strengen Paarbedingungen sehr schwer zulässig sind. Es beweist weder, dass es keine zulässigen Mehrfeldänderungen gibt, noch dass V17 global optimal ist.

Die nächste sinnvolle Methode ist keine weitere blinde Rotation, sondern eine gezielte kombinatorische Neugenerierung:
- Feld- und Paarbedingungen als harte Nebenbedingungen modellieren,
- Kandidaten als gemeinsames Set-Covering-/Packing-Problem erzeugen,
- die ≥3-Abdeckung als Optimierungsziel verwenden,
- ≥4-, ≥5- und Sechser-Abdeckung als harte Erhaltungsbedingungen prüfen,
- jeden Kandidaten anschließend vollständig über alle 13.983.816 Kombinationen enumerieren.

## Unverändert

- `portfolio-v17.csv` blieb unverändert.
- Ziehungsdaten und Vorwärtstest blieben unverändert.
- Öffentliche App und `main` blieben unverändert.

Die Optimierung betrifft die kombinatorische Abdeckung eines Portfolios, nicht die Wahrscheinlichkeit einer bestimmten Zahlenkombination bei einer fairen Ziehung.
