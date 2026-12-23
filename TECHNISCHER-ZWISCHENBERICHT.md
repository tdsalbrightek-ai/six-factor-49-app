# Technischer Zwischenbericht – SIX FACTOR 49
Stand: 23.12.2026
Arbeitszweig: finalization

## Befund
Bei der statischen Prüfung der bestehenden App wurde ein Startblocker gefunden: `loadPortfolio()` enthielt `await fetch(...)`, war aber nicht als `async` deklariert. Dadurch konnte der Browser das gesamte Inline-JavaScript nicht parsen und keine App-Funktionen initialisieren.

## Korrektur
Die Funktion wurde zu `async function loadPortfolio()` geändert. Die Versionskennzeichnung wurde auf V18.4 aktualisiert.

## Datenprüfungen
- 5.074 historische Ziehungen, 09.10.1955 bis 19.12.2026
- Datumswerte sortiert und eindeutig
- Sechs unterschiedliche Hauptzahlen je Ziehung, jeweils 1 bis 49
- 3.188 Superzahl-Werte; fehlende Werte bleiben leer
- 48 gültige und untereinander unterschiedliche V17-Tippfelder
- Gewinnquoten-Datei: neun Klassen-Datensätze für genau eine Ziehung (12.12.2026), daher kein vollständiges Quotenarchiv

## Automatisierte Prüfung
GitHub Actions hat den JavaScript-Syntaxcheck sowie die Strukturprüfungen für Ziehungsdaten, Portfolio und PWA-Kernressourcen erfolgreich abgeschlossen.

## Noch nicht abgenommen
Die automatisierte Prüfung ersetzt keinen echten Browser-/Android-Test. Gewinnklassen, historische Regelwechsel, rechtliche Pflichtangaben, Offline-Verhalten und vollständige Gewinnquoten sind weiterhin offen. Der öffentliche Hauptbranch wurde nicht verändert.

## Ergänzende amtliche Recherche zu historischen Regeln und Quellen
- LOTTO.de führt in seiner Historie die Einführung der Superzahl am 07.12.1991, die Vereinheitlichung von Mittwoch und Samstag am 02.12.2000 sowie weitere wichtige Regeländerungen auf.
- WestLotto veröffentlicht einen offiziellen Downloadbereich mit historischen LOTTO-6aus49-Dateien ab 1955–2021 und einem separaten Datenabruf für Ziehungen ab 2022. Die Seite beschreibt außerdem Gewinnzahlen und Quoten als Downloadangebot.
- Der ZIP-Link wurde in der Recherche gefunden, konnte in dieser Arbeitsumgebung jedoch nicht zuverlässig heruntergeladen und inhaltlich geprüft werden. Deshalb wurden daraus keine Quoten in die App übernommen.
- Die historische Gewinnklassenlogik wird erst implementiert, wenn die jeweils gültigen Teilnahmebedingungen und Gewinnpläne pro Zeitraum nachvollziehbar zugeordnet sind. Eine einzige heutige Gewinnklassentabelle darf nicht rückwirkend auf alle Jahre angewendet werden.

Amtliche Recherchequellen:
- https://www.lotto.de/lotto-6aus49/ueber/historie
- https://www.westlotto.de/service/downloads/downloads.html
