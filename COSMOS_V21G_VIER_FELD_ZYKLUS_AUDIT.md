# SIX FACTOR 49 – V21-G Vier-Feld-Zyklus-Screening und exakte Prüfung

Stand: 23.12.2026  
Branch: `finalization`  
Status: Kein neuer Champion; V17 bleibt unverändert.

## Ziel

Breitere Nachbarschaftssuche jenseits der bisherigen Zwei-Feld-Tausche. In einem Kandidaten wurden vier Felder ausgewählt und je eine Zahl zyklisch zwischen diesen Feldern umverteilt. Dadurch bleibt die globale Häufigkeit jeder Zahl erhalten.

## Verfahren

- Ausgangsportfolio: `portfolio-v17.csv`, 48 Felder × 6 Zahlen.
- Strukturbedingungen: sechs verschiedene Zahlen je Feld; alle 720 feldinternen Zahlenpaare müssen global eindeutig bleiben; damit darf kein Feldpaar mehr als eine Zahl gemeinsam haben.
- Zunächst 2.500 zufällige Vier-Feld-Zyklen gescreent; 6 Kandidaten waren strukturell zulässig.
- Danach weitere 50.000 zufällige Vier-Feld-Zyklen; 239 Kandidaten waren strukturell zulässig.
- Erste Screening-Stichprobe: 30.000 gleichverteilte 6-aus-49-Kombinationen.
- Unabhängige Kontrollstichprobe: 500.000 gleichverteilte Kombinationen.
- Für die unabhängige Stichprobe wurde der beste Kandidat aus dem Screening-Top-10-Vergleich betrachtet.
- Jede Zahl blieb global in ihrer bisherigen Häufigkeit; V17 wurde nicht verändert.

## Screening-Ergebnis

In der 30.000er-Stichprobe:
- V17: 19.685 Ziehungen mit mindestens einem Feld mit mindestens drei Treffern.
- Bester gefundener Kandidat: 19.723.

In der unabhängigen 500.000er-Stichprobe:
- V17: 329.001.
- Kandidat: 329.122.

Der kleine Stichprobenvorsprung wurde deshalb exakt geprüft; er war kein Beweis für einen Vorteil.

## Exakt geprüfter Kandidat

Der Kandidat unterscheidet sich von V17 nur in zwei Feldern. Es wurden die Zahlen 34 und 29 zwischen diesen beiden Feldern getauscht:

- Feld 26: V17 `8;14;22;34;37;44` → Kandidat `8;14;22;29;37;44`
- Feld 31: V17 `7;13;29;37;40;48` → Kandidat `7;13;34;37;40;48`

Der Tausch erhält die Zahlennutzung und die Strukturbedingungen.

## Vollständige Enumeration

Alle 13.983.816 möglichen 6-aus-49-Kombinationen wurden mit einem separaten C++-Programm vollständig enumeriert. Für jede Kombination wurde der beste Trefferwert über alle 48 Felder ermittelt.

| Bester Trefferwert | V17 | Kandidat |
|---|---:|---:|
| 0 | 0 | 0 |
| 1 | 0 | 0 |
| 2 | 4.332.703 | 4.333.183 |
| 3 | 8.988.521 | 8.988.041 |
| 4 | 650.160 | 650.160 |
| 5 | 12.384 | 12.384 |
| 6 | 48 | 48 |
| **Summe** | **13.983.816** | **13.983.816** |

Damit erreicht der Kandidat bei mindestens drei Treffern 9.650.633 Kombinationen gegenüber 9.651.113 bei V17. Er verliert exakt 480 Kombinationen. Die Abdeckung bei mindestens vier, mindestens fünf und sechs Treffern bleibt identisch.

## Schlussfolgerung

Der scheinbare Vorteil im unabhängigen Screening war klein und verschwand in der vollständigen Enumeration. Der Kandidat wird verworfen. V17 bleibt Referenz-Champion.

Diese Runde beweist keine globale Optimalität von V17. Sie zeigt lediglich, dass die hier untersuchte zufällige Vier-Feld-Zyklus-Nachbarschaft keinen besseren Kandidaten geliefert hat.

## Grenzen und Reproduzierbarkeit

Die Suche war ein heuristisches Screening zufälliger Zyklen, keine vollständige Enumeration aller strukturell möglichen Portfolios. Die beiden Stichproben dienen der Vorauswahl; die finale Entscheidung beruht ausschließlich auf der exakten Vollenumeration.

Die Zufallsstichproben wurden mit NumPy-Generatoren erzeugt; Screening- und Kontrollstichprobe waren getrennt. Das Prüfprogramm nutzte 49-Bit-Masken und Popcount über alle 48 Felder. Eingabedatei blieb unverändert:
- `portfolio-v17.csv`
- SHA-1: `78ac0c0541a101c5f4a4e159c04c2eb9a45594e6`

Keine Ziehungsdaten, V20-Vorwärtsdaten, V17-Dateien, öffentliche App oder `main` wurden verändert.

**Wichtiger Hinweis:** Diese Optimierung betrifft ausschließlich die kombinatorische Abdeckung eines festen Portfolios. Sie erhöht nicht die Wahrscheinlichkeit, dass eine bestimmte Zahlenkombination in einer fairen Ziehung gezogen wird.
