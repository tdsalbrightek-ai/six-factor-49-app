# SIX FACTOR 49 – V21-C Struktur-Audit des V17-Portfolios

Stand: 23.12.2026  
Branch: `finalization`  
Status: reproduzierbarer Struktur-Audit; keine Änderung an V17/V20 oder öffentlicher App.

## Ergebnis in einem Satz

Das eingefrorene V17-Portfolio ist nicht nur bei der vollständigen 6-aus-49-Enumeration stark: Es erreicht zugleich eine perfekte Paar-Eindeutigkeit und eine optimal balancierte Nutzung der 49 Zahlen. Das schränkt die verbleibende Optimierungsfreiheit stark ein.

## 1. Geprüfte Datei

`portfolio-v17.csv` auf Branch `finalization`  
48 Felder × 6 Zahlen  
Die Quelldatei wurde nur gelesen; keine Änderung vorgenommen.

## 2. Paarweise Überschneidungen der 48 Felder

Es gibt `C(48,2)=1.128` Feldpaare.

Exakte Verteilung der gemeinsamen Zahlen je Feldpaar:
- 423 Feldpaare haben 0 gemeinsame Zahlen.
- 705 Feldpaare haben genau 1 gemeinsame Zahl.
- Kein Feldpaar hat 2 oder mehr gemeinsame Zahlen.

Damit gilt: **Jedes Feldpaar schneidet jedes andere Feld höchstens in einer Zahl.**

Folge: Kein Zahlenpaar und keine Dreiergruppe kommt in zwei verschiedenen Tippfeldern vor.

## 3. Alle möglichen Zahlenpaare innerhalb der Felder

Jedes 6er-Feld enthält `C(6,2)=15` Zahlenpaare. Über 48 Felder sind das:

`48 × 15 = 720` Paar-Vorkommen.

Die Prüfung ergab:
- 720 verschiedene Zahlenpaare kommen jeweils genau einmal vor.
- 456 der insgesamt 1.176 möglichen Zahlenpaare kommen in keinem Feld vor.
- Kein Zahlenpaar wird doppelt verwendet.

Damit nutzt V17 die maximal mögliche Zahl verschiedener Paare für 48 Felder. Eine weitere Erhöhung der Paar-Eindeutigkeit ist mathematisch nicht möglich, solange 48 Felder mit je sechs Zahlen verwendet werden.

## 4. Nutzung der einzelnen Zahlen

Insgesamt gibt es `48 × 6 = 288` Zahlenplätze. Gleichmäßige Nutzung über 49 Zahlen bedeutet im Idealfall Häufigkeiten von 5 oder 6.

Gemessene Verteilung:
- 43 Zahlen werden jeweils 6-mal verwendet.
- 6 Zahlen werden jeweils 5-mal verwendet.
- Keine Zahl wird häufiger als 6-mal verwendet.

Das ist die bestmögliche Balance: Bei 288 Plätzen und 49 Zahlen können nicht alle Zahlen gleich oft vorkommen; die Differenz zwischen häufigster und seltenster Nutzung ist hier nur 1.

## 5. Dreiergruppen

Jedes Feld enthält 20 Dreiergruppen. Insgesamt:

`48 × 20 = 960` Dreiergruppen-Vorkommen.

Die Prüfung ergab:
- 960 verschiedene Dreiergruppen.
- Keine Dreiergruppe kommt in zwei Feldern vor.

Die Dreiergruppen-Eindeutigkeit folgt bereits aus der Eigenschaft, dass sich zwei Felder höchstens in einer Zahl überschneiden.

## 6. Was bleibt überhaupt noch zu optimieren?

Der vollständige Kombinationsraum-Benchmark hat für V17 bereits gezeigt:
- Bestes Feld ≥4: 662.592 (Packungsobergrenze erreicht)
- Bestes Feld ≥5: 12.432 (Packungsobergrenze erreicht)
- Bestes Feld =6: 48 (48 disjunkte Sechserfelder)
- Bestes Feld ≥3: 9.651.113

Die strukturellen Prüfungen zeigen zusätzlich:
- maximale Anzahl unterschiedlicher Zahlenpaare innerhalb der 48 Felder;
- perfekte Balance der Zahlenverwendung;
- keine wiederholten Paare oder Dreiergruppen.

Damit ist V17 in mehreren zentralen Strukturkennzahlen bereits optimal. Ein V21-Optimierer darf nicht leichtfertig ein Feld ändern: Schon eine einzelne Änderung kann Paar- und Dreiergruppen-Duplikate erzeugen oder die nachgewiesenen 4+/5+/6er-Packungswerte zerstören.

Die einzig sinnvolle weitere Suchrichtung ist deshalb eine **restriktive Umordnung/Suche**, die alle folgenden Bedingungen gleichzeitig erhält:
1. 48 Felder mit je sechs verschiedenen Zahlen;
2. paarweise Feldüberschneidung höchstens 1;
3. 720 verschiedene Paare;
4. 960 verschiedene Dreiergruppen;
5. unveränderte exakte Werte für ≥4, ≥5 und 6;
6. Ziel: Verbesserung der ≥3-Abdeckung über 9.651.113 hinaus.

Ein solcher Kandidat müsste anschließend erneut über alle 13.983.816 Ziehungen exakt geprüft werden. Bis dahin bleibt V17 der Referenz-Champion.

## 7. Methodische Grenze

Die Ergebnisse beschreiben die Abdeckung eines festen Portfolios im vollständigen Kombinationsraum. Sie erhöhen nicht die Wahrscheinlichkeit einer bestimmten Zahlenkombination bei einer fairen Ziehung. Sie sagen auch nichts über eine historische oder zukünftige Ziehung aus.

## 8. Reproduzierbare Kennzahlen

- Feldzahl: 48
- Zahlen je Feld: 6
- Feldpaare: 1.128
- Feldpaare mit Schnittgröße 0: 423
- Feldpaare mit Schnittgröße 1: 705
- Feldpaare mit Schnittgröße ≥2: 0
- Paar-Vorkommen: 720
- Eindeutige verwendete Paare: 720
- Dreiergruppen-Vorkommen: 960
- Eindeutige Dreiergruppen: 960
- Zahlennutzung: 43 Zahlen × 6; 6 Zahlen × 5
