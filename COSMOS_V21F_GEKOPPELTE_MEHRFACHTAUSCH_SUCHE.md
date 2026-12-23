# SIX FACTOR 49 – V21-F gekoppelte Mehrfachtausch-Suche

Stand: 23.12.2026  
Branch: `finalization`  
Status: Kandidat vollständig geprüft und verworfen; V17 bleibt Referenz.

## Ausgangslage

Aus V21-E lagen 12 echte, einzeln zulässige Zahlentausche zwischen jeweils zwei Feldern vor. Für diese Runde wurden jeweils zwei dieser Tausche kombiniert. Damit waren vier Felder betroffen. Es wurden nur Kombinationen verwendet, bei denen die beiden Tausche keine Felder gemeinsam hatten.

## Strukturprüfung und Suchraum

- 12 vorhandene echte Tauschoperationen.
- 56 Kombinationen aus zwei feld-disjunkten Tauschen.
- Alle 56 Kandidaten bestanden die Strukturprüfung: 48 Felder mit je sechs Zahlen, unveränderte globale Zahlennutzung, 720 paarweise eindeutige Zahlenpaare und keine Feldpaar-Überschneidung von mehr als einer Zahl.
- V17 wurde nicht verändert.

## Screening

Erste Stichprobe: 300.000 reproduzierbare 6-aus-49-Kombinationen, Seed 20261223.

- V17: 206.911 Ziehungen mit mindestens einem Feld mit mindestens drei Treffern.
- Bester Kandidat in dieser Stichprobe: 207.057.

Der Stichproben-Sieger wurde nicht automatisch übernommen. In einer zweiten, unabhängig erzeugten Stichprobe (300.000 Kombinationen, Seed 20261224) wurden die aussichtsreichsten Kandidaten erneut geprüft.

Der Kandidat aus dem ersten Screening erreichte dort 206.968 gegenüber 206.995 bei V17 und war damit bei der Kennzahl ≥3 nicht besser. Unter den erneut geprüften Top-Kandidaten hatte die Kombination der Tauschoperationen 7 und 10 (nullbasierte Indizes der reproduzierbaren Tauschliste) den höchsten Stichprobenwert: 207.193 gegenüber 206.995 bei V17. Dieser Kandidat wurde anschließend exakt enumeriert.

## Exakte Vollprüfung des aussichtsreichsten Kandidaten

Geprüfte Tausche (Feldnummern in der CSV, 1-basiert):

1. Feld 8 und Feld 22 tauschen die Zahlen 19 und 36.
2. Feld 17 und Feld 29 tauschen die Zahlen 1 und 12.

Vollständige Enumeration aller 13.983.816 möglichen 6-aus-49-Kombinationen:

| Kennzahl | V17 | Kandidat |
|---|---:|---:|
| Bestes Feld hat mindestens 3 Treffer | 9.651.113 | 9.651.056 |
| Bestes Feld hat genau 2 Treffer | 4.332.703 | 4.332.760 |
| Bestes Feld hat genau 3 Treffer | 8.988.521 | 8.988.464 |
| Bestes Feld hat genau 4 Treffer | 650.160 | 650.160 |
| Bestes Feld hat genau 5 Treffer | 12.384 | 12.384 |
| Bestes Feld hat genau 6 Treffer | 48 | 48 |
| Summe aller Kombinationen | 13.983.816 | 13.983.816 |

Der Kandidat verliert gegenüber V17 genau 57 Kombinationen bei der ≥3-Abdeckung. Die ≥4-, ≥5- und Sechser-Abdeckung bleiben gleich.

## Schlussfolgerung

Die kombinierte Vier-Feld-Tauschoperation liefert in der exakten Prüfung keine Verbesserung. Der auffällige Stichprobenvorsprung des Kandidaten war kein belastbarer Vorteil und verschwand in der vollständigen Enumeration.

V17 bleibt unverändert der Referenz-Champion. Die Suche beweist keine globale Optimalität; sie schließt nur den hier definierten Suchraum und den exakt geprüften Kandidaten aus.

## Reproduzierbarkeit

- Eingabedatei: `portfolio-v17.csv`
- Eingabe-SHA-1: `78ac0c0541a101c5f4a4e159c04c2eb9a45594e6`
- Suchraum: alle Paare der 12 V21-E-Tauschoperationen mit disjunkten Feldmengen.
- Stichproben-Seeds: 20261223 und 20261224.
- Exakte Enumeration: vollständige lexikografische Aufzählung aller 6-elementigen Teilmengen aus 1 bis 49.
- Keine Trainingsdaten, Ziehungsdaten, V20-Vorwärtsdaten oder App-Dateien geändert.

Keine Aussage über eine erhöhte Wahrscheinlichkeit künftiger Ziehungen: Bewertet wurde ausschließlich die Abdeckung eines festen Portfolios im vollständigen Kombinationsraum.
