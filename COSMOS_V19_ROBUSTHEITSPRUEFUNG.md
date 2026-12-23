# SIX FACTOR 49 – COSMOS V19 Robustheitsprüfung

Stand: 2026-12-23  
Branch: `finalization`  
Status: Forschungsbericht, nicht freigegebene Spielstrategie

## Fragestellung

Bleiben die Ergebnisse der vier getrennten COSMOS-Rangfolgen (Kalman, Spektral, Häufigkeit, Netzwerk) stabil, wenn die Größe des anfänglichen Trainingsfensters geändert wird? Der Vergleich wird sowohl mit 48 Feldern als auch mit den jeweils ersten 6 Feldern durchgeführt.

## Datengrundlage

- Datei: `historical-draws-1955-2026.csv`
- 5.074 Ziehungen, 09.10.1955 bis 19.12.2026
- V17-Referenz: `portfolio-v17.csv`, 48 feste Felder
- Je Testfenster: 100 aufeinanderfolgende Ziehungen
- Trainingsfenster: 1.000, 1.500 bzw. 2.000 vorherige Ziehungen
- Kein Testdatum wird für die Rangbildung des zugehörigen Portfolios verwendet.
- Zufallsvergleich: 20 neu erzeugte Portfolios je Testfenster und Portfolio-Größe; deterministischer xorshift32-Seed `777000 + startSize*10 + startIndex`.

## Festgelegte Modellparameter

Kalman-Filter: Startwert 6/49, Anfangsvarianz 0,02, Prozessvarianz q=0,0008, Beobachtungsvarianz r=0,12.  
Spektralmodell: FFT auf den letzten höchstens 256 Trainingsbeobachtungen je Zahl; Rangfolge nach maximaler Spektralleistung.  
Häufigkeitsmodell: Rangfolge nach Häufigkeit im gesamten Trainingsfenster.  
Netzwerkmodell: Rangfolge nach gewichteter Knotengrad-Summe aus gemeinsamen Ziehungen.  
Gleichstände werden nach aufsteigender Zahl aufgelöst. Die 48 Felder werden für alle COSMOS-Rangfolgen nach derselben zyklischen, balancierten Positionsregel erzeugt.

## Ergebnisse – 48 Felder

Kennzahlen: durchschnittliche Anzahl der Treffer im jeweils besten Feld pro Ziehung (Ø), Ziehungen mit mindestens 3, 4 bzw. 5 Treffern und exakte Sechser.

### Trainingsstart 1.000 Ziehungen
Test: 4.074 Ziehungen, 14.12.1974–19.12.2026, 41 Fenster.

| Modell | Ø | ≥3 | ≥4 | ≥5 | 6 |
|---|---:|---:|---:|---:|---:|
| Kalman | 2,388 | 1.485 | 112 | 4 | 0 |
| Spektral | 2,385 | 1.481 | 105 | 1 | 0 |
| Häufigkeit | 2,380 | 1.458 | 112 | 2 | 0 |
| V17 | 2,725 | 2.774 | 175 | 4 | 0 |
| Zufall Ø | 2,641 | 2.420* | 188* | 3,85* | 0,05* |

### Trainingsstart 1.500 Ziehungen
Test: 3.574 Ziehungen, 14.07.1984–19.12.2026, 36 Fenster.

| Modell | Ø | ≥3 | ≥4 | ≥5 | 6 |
|---|---:|---:|---:|---:|---:|
| Kalman | 2,390 | 1.312 | 100 | 2 | 0 |
| Spektral | 2,391 | 1.319 | 90 | 1 | 0 |
| Häufigkeit | 2,383 | 1.286 | 100 | 2 | 0 |
| V17 | 2,724 | 2.430 | 152 | 4 | 0 |
| Zufall Ø | 2,641 | 2.120* | 168* | 3,25* | 0,10* |

### Trainingsstart 2.000 Ziehungen
Test: 3.074 Ziehungen, 12.02.1994–19.12.2026, 31 Fenster.

| Modell | Ø | ≥3 | ≥4 | ≥5 | 6 |
|---|---:|---:|---:|---:|---:|
| Kalman | 2,391 | 1.135 | 83 | 2 | 0 |
| Spektral | 2,387 | 1.129 | 74 | 0 | 0 |
| Häufigkeit | 2,379 | 1.095 | 83 | 1 | 0 |
| V17 | 2,724 | 2.094 | 130 | 3 | 0 |
| Zufall Ø | 2,645 | 1.834* | 146* | 2,85* | 0,05* |

*Zufallswerte sind Mittelwerte aus 20 Portfolios und können daher Dezimalstellen haben.

## Ergebnisse – jeweils 6 Felder

| Trainingsstart | Modell | Ø | ≥3 | ≥4 | ≥5 | 6 |
|---:|---|---:|---:|---:|---:|---:|
| 1.000 | Kalman | 1,774 | 426 | 14 | 0 | 0 |
| 1.000 | Spektral | 1,782 | 461 | 32 | 1 | 0 |
| 1.000 | Häufigkeit | 1,773 | 417 | 20 | 0 | 0 |
| 1.000 | V17 | 1,729 | 428 | 20 | 1 | 0 |
| 1.000 | Zufall Ø | 1,731 | 436 | 24 | 0,45 | 0 |
| 1.500 | Kalman | 1,773 | 381 | 12 | 0 | 0 |
| 1.500 | Spektral | 1,784 | 418 | 29 | 1 | 0 |
| 1.500 | Häufigkeit | 1,774 | 365 | 20 | 0 | 0 |
| 1.500 | V17 | 1,729 | 377 | 17 | 1 | 0 |
| 1.500 | Zufall Ø | 1,733 | 378 | 21 | 0,35 | 0 |
| 2.000 | Kalman | 1,781 | 337 | 11 | 0 | 0 |
| 2.000 | Spektral | 1,787 | 357 | 25 | 0 | 0 |
| 2.000 | Häufigkeit | 1,774 | 310 | 15 | 0 | 0 |
| 2.000 | V17 | 1,726 | 329 | 16 | 1 | 0 |
| 2.000 | Zufall Ø | 1,733 | 328 | 19 | 0,35 | 0 |

## Technische Einordnung

1. **Kalman ist stabil, aber nicht führend.** Bei 48 Feldern liegt es in allen drei Trainingsvarianten klar unter V17 und dem Zufallsdurchschnitt beim mittleren besten Treffer.
2. **Spektral ist im Sechs-Felder-Vergleich in allen drei Varianten beim Durchschnitt vorn.** Das ist ein explorativer Befund und kein Nachweis einer statistisch signifikanten oder zukünftigen Überlegenheit.
3. **Netzwerk ist redundant.** Bei jeder Ziehung werden für jede enthaltene Zahl fünf Kanten gezählt. Der Knotengrad entspricht damit exakt fünfmal der Häufigkeit. Das Netzwerkmodell liefert dieselbe Rangfolge wie die Häufigkeitsmethode (bis auf identische Tie-Break-Regel).
4. **Kein Modell erzielte einen Sechser** in diesen Testläufen.
5. Die 20 Zufallsportfolios sind ein Monte-Carlo-Vergleich, keine exakte Enumeration aller Portfolios. Die Ergebnisse sind deshalb Schätzwerte.
6. Die Tests teilen sich überlappende Trainingshistorien und sind keine unabhängigen Stichproben. Die Zahlen dürfen nicht wie 41 bzw. 36 bzw. 31 unabhängige Experimente interpretiert werden.
7. Es wurden mehrere Modelle und Trainingslängen untersucht. Ohne vorab registrierte Hypothese und Korrektur für Mehrfachtests ist eine Auswahl des scheinbar besten Modells anfällig für Überanpassung.

## Entscheidung / nächste Prüfphase

- V17 bleibt unverändert und ist weiterhin die Referenz.
- Keine COSMOS-Methode wird derzeit als bessere Spielstrategie freigegeben.
- Netzwerk wird als eigenständige Methode zurückgestellt, solange es nur die Häufigkeit reproduziert.
- Spektral erhält den Status eines Kandidaten für eine weitere, vorab festgelegte Prüfung.
- Nächste Prüfung: echte 6-Felder-Vergleiche mit neuen, zeitlich späteren Daten, vorab festgelegten Parametern, mehreren festen Seeds und dokumentierter Unsicherheitsauswertung. Ergebnisse dürfen nicht zur nachträglichen Parameterauswahl auf demselben Testzeitraum verwendet werden.

**Wichtiger Hinweis:** Historische Ziehungen verändern nicht die mathematische Gewinnchance einer einzelnen gültigen Zahlenkombination bei einer fairen Ziehung. Dieser Bericht ist Forschung und keine Gewinnprognose.
