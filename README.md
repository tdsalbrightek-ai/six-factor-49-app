# SIX FACTOR 49 – App-Testversion

Installierbare Android-Web-App (PWA) für die transparente Analyse von LOTTO 6aus49.

## Aktueller Forschungsstand

- Aktives Portfolio in der App: **V21-M**, 48 Tippfelder × 6 Zahlen.
- V21-M wurde vollständig über alle 13.983.816 möglichen 6-aus-49-Kombinationen enumeriert.
- Aktuelle exakte Kennzahl: 9.653.606 Kombinationen mit mindestens 3 Treffern.
- Vergleichsreferenz V17: 9.651.113 Kombinationen mit mindestens 3 Treffern.
- V17 und frühere V21-M-Stände bleiben im Repository archiviert und nachvollziehbar.
- Historische Datenbank: 5.074 Ziehungen vom 09.10.1955 bis 19.12.2026.
- Die historische Quelldatei enthält sechs Hauptzahlen und eine Superzahl-Spalte; fehlende historische Werte bleiben leer.

## Prüfregeln

Jeder neue Kandidat muss:
1. 48 Felder mit je sechs unterschiedlichen Zahlen von 1 bis 49 enthalten.
2. 720 unterschiedliche Zahlenpaare und eine ausgeglichene Zahlennutzung aufweisen.
3. Die vollständige Enumeration über alle 13.983.816 möglichen Ziehungen bestehen.
4. Den exakten Wert von mindestens drei Treffern gegenüber dem aktuell besten Portfolio strikt verbessern, bevor er übernommen wird.

Screening-Scores aus Stichproben sind nur Suchhilfen. Sie sind kein Annahmekriterium. Die laufende Suche darf V21-M nur durch einen exakt besseren Kandidaten ersetzen.

## Einordnung

Das Portfolio ist ein Forschungs- und Vergleichsobjekt. Jede gültige 6er-Kombination bleibt bei einer fairen Ziehung gleich wahrscheinlich. Historische Abdeckung ist keine Vorhersage und garantiert keine Gewinne. Die App vermittelt keine Spielverträge.

## Entwicklung und Freigabe

Die laufende Entwicklung erfolgt auf dem Branch `finalization`. Der öffentliche Branch `main` bleibt bis zur ausdrücklichen Abnahme unverändert. Automatisierte GitHub-Actions-Prüfungen kontrollieren die PWA-Ressourcen, Datenstruktur und exakte Portfolio-Abdeckung.

## App

https://tdsalbrightek-ai.github.io/six-factor-49-app/


## Historischer Rückblick

Der Backtest über 5.074 Ziehungen (1955–2026) zeigt ein gemischtes Bild: V21-M erreicht 3.477 Ziehungen mit mindestens 3 Treffern gegenüber 3.481 bei V17, aber 236 Ziehungen mit mindestens 4 Treffern gegenüber 220 bei V17. Beim paarweisen Vergleich der besten Trefferzahl war V21-M in 427 Ziehungen besser, in 4.237 gleich und in 410 schlechter. Die vollständige Auswertung und Einschränkungen stehen im [Prüfbericht](reports/V21M_EXAKTBERICHT.md). Das ist eine rückblickende Beschreibung, keine Prognose.
