# SIX FACTOR 49 – Projektstatus

Stand: 23.12.2026  
Arbeitszweig: `finalization`  
`main` und die bestehende V7-Version bleiben unangetastet.

## Datenbasis

- Kernserie: 5.074 Ziehungen, 09.10.1955 bis 19.12.2026.
- Vollständige 6aus49-Serie einschließlich historischer Mittwoch-A/B-Sitzungen: 6.588 Ziehungssitzungen.
- 7aus38-Ziehungen sind ausgeschlossen.
- Die offizielle Archivprüfung hat 262 historische Zusatzzahlwerte korrigiert; Korrekturen und Datenherkunft sind dokumentiert.
- Zusatzzahl und Superzahl werden in der Datenbasis getrennt geführt.

## Aktive Standardversion

Datei: [portfolio-v21m-exact.csv](portfolio-v21m-exact.csv)

- 48 Felder × 6 Zahlen.
- 720 verschiedene Zahlenpaare.
- Jede Zahl kommt 5- oder 6-mal vor.
- Exakte Enumeration aller 13.983.816 Kombinationen: 9.653.975 Kombinationen mit mindestens 3 Treffern.
- Differenz zu V17: +2.862.
- Vollserien-Backtest: 4.522 Sitzungen mit 3+, 302 mit 4+, 9 mit 5+, 0 Sechser.

## Getrennte Alternativen

### Historischer Sechser

Datei: [portfolio-v21m-historical-sixer.csv](portfolio-v21m-historical-sixer.csv)

- Enthält die Ziehung vom 22.01.2011: 3, 7, 14, 19, 23, 35.
- Damit 1 historischer Sechser in der vollständigen Serie.
- Exakte 3+-Abdeckung: 9.635.939.
- 717 verschiedene Paare, also 3 Paarwiederholungen; Zahlennutzung bleibt 5–6.
- Bewusst separate Rückblick-Variante, nicht der aktive Standard.

### 5+-gewichtete Top-K-Alternativen

- [Seed 20270316 / Feld 018](candidates/portfolio-v21m-topk-20270316-seed-16-field018.csv)
- [Seed 20270319 / Feld 013](candidates/portfolio-v21m-topk-20270319-seed-19-field013.csv)
- Exakte 3+-Abdeckung jeweils: 9.654.093 (+118 zum Standard).
- Vollserien-Backtest: 4.512 mit 3+, 301 mit 4+, 10 mit 5+, 0 Sechser.
- Eine historische 5+-Sitzung mehr, aber 10 weniger 3+-Sitzungen und eine weniger 4+-Sitzung. Daher als Alternativen archiviert.

### K6-Exact-Max-Alternative

Datei: [portfolio-v21m-sixfield-seed20270307-exactmax.csv](candidates/portfolio-v21m-sixfield-seed20270307-exactmax.csv)

- Früherer K6-Kandidat: 9.654.017 (+42 zum Standard), inzwischen übertroffen.
- Der aktuelle Exact-Max-Kandidat ist [Seed 20270326 / Kandidat 001](candidates/portfolio-v21m-deep-seed20270326-candidate001.csv) mit 9.654.386 (+411 zum Standard).
- Historisch 4+ etwas schwächer und mittlere beste Trefferzahl leicht niedriger; daher nicht als Standard übernommen.

## Prüf- und Entwicklungsstatus

- Vollständige exakte Enumeration ist für den aktiven Standard und die genannten Alternativen dokumentiert.
- Historische Backtests laufen getrennt auf Kern- und Vollserie.
- Eine separate Sechser-Suche mit strenger Paar-Eindeutigkeit fand keine passende Ein-Feld- oder K4–K6-Reparatur; deshalb wurde die transparente, paarrelaxierte historische Sondervariante erzeugt.
- Top-K-Runde 3 (Seeds 20270320–20270323) ist abgeschlossen: höchster exakter Wert erneut 9.654.093; kein neuer Bestwert gegenüber den archivierten 5+-Alternativen.
- Eine vertiefte Top-K-Runde 4 (Seeds 20270324–20270327, 2.400 Restarts, 120.000 Screening-Ziehungen, Top-30 exakte Prüfungen) läuft.
- Gepaarte exakte Sign-/McNemar-Tests gegen V17 mit Benjamini-Hochberg-Korrektur sind abgeschlossen: alle q-Werte = 1,00; keine historischen Unterschiede sind statistisch signifikant.
- Die wöchentliche Prüfung neu veröffentlichter offizieller Ziehungen ist aktiv.

## Wichtige Einordnung

Die exakte Enumeration misst die Abdeckung eines festen Portfolios über alle möglichen 6aus49-Kombinationen. Sie sagt keine zukünftigen Ziehungen voraus. Jede einzelne Kombination bleibt bei einer fairen Ziehung gleich wahrscheinlich. Ein absichtlich eingebauter historischer Sechser ist ein Rückblick-Nachweis, keine Verbesserung der Zukunftschance.

## Zentrale Dokumente

- [Exakter Prüfbericht V21-M](reports/V21M_EXAKTBERICHT.md)
- [README](README.md)
- [GitHub Actions – Prüfungen](https://github.com/tdsalbrightek-ai/six-factor-49-app/actions)
