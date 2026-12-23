# SIX FACTOR 49 – App-Testversion

Installierbare Android-Web-App (PWA) für die transparente Analyse von LOTTO 6aus49.

## Aktueller Forschungsstand

- Aktives Portfolio in der App: **V21-M**, 48 Tippfelder × 6 Zahlen.
- V21-M wurde vollständig über alle 13.983.816 möglichen 6-aus-49-Kombinationen enumeriert.
- Aktuelle exakte Kennzahl: 9.653.975 Kombinationen mit mindestens 3 Treffern (+2.862 gegenüber V17).
- Vergleichsreferenz V17: 9.651.113 Kombinationen mit mindestens 3 Treffern.
- V17 und frühere V21-M-Stände bleiben im Repository archiviert und nachvollziehbar.
- Historische Datenbank: 5.074 Ziehungen vom 09.10.1955 bis 19.12.2026.
- Die Kernserie enthält sechs Hauptzahlen sowie 3.615 verifizierte Zusatzzahlen und 3.188 Superzahlen; fehlende historische Werte bleiben leer.
- Zusätzlich umfasst die vollständige 6aus49-Historie 6.588 Ziehungssitzungen einschließlich der Mittwoch-A/B-Ziehungen von 1986–2000.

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

Der Backtest über 5.074 Kernziehungen zeigt ein gemischtes Bild: V21-M erreicht 3.466 Ziehungen mit 3+ Treffern gegenüber 3.481 bei V17, aber 236 mit 4+ gegenüber 220. In der erweiterten Reihe mit 6.588 6aus49-Sitzungen erreicht V21-M 4.498 Ziehungen mit 3+ gegenüber 4.487 bei V17 und 309 mit 4+ gegenüber 295. Im erweiterten paarweisen Vergleich war V21-M in 587 Sitzungen besser, in 5.444 gleich und in 557 schlechter. Die vollständige Auswertung und Einschränkungen stehen im [Prüfbericht](reports/V21M_EXAKTBERICHT.md). Das ist eine rückblickende Beschreibung, keine Prognose.


## Historische Daten: Zusatzzahl und Mittwoch A/B

Es gibt jetzt zwei sauber getrennte historische Datenansichten:

- `historical-draws-1955-2026.csv`: 5.074 Ziehungen der vereinheitlichten Hauptserie.
- `historical-draws-wednesday-legacy-1986-2000.csv`: 1.514 zusätzliche Mittwoch-A/B-Ziehungen aus der früheren 6aus49-Phase.
- `historical-draws-6aus49-complete-1955-2026.csv`: vollständige kombinierte Ansicht mit 6.588 6aus49-Ziehungssitzungen.

Die historischen Spalten `Zusatzzahl` und `Superzahl` sind ergänzt. Im Kernbestand sind 3.615 Zusatzzahlen und 3.188 Superzahlen vorhanden; im erweiterten Bestand 5.129 bzw. 3.710. Fehlende Werte bleiben leer. Die abweichenden Mittwoch-A- und Mittwoch-B-Ziehungen bleiben als eigene Ziehungstypen markiert. LOTTO 7aus38 wurde nicht übernommen.

Die Datierung der historischen Zusatzregeln und die Mittwoch-A/B-Phase sind anhand der [offiziellen LOTTO-Historie](https://www.lotto.de/lotto-6aus49/ueber/historie) abgeglichen. Die Zahlenwerte der Legacy-Reihe stammen aus dem ergänzenden [LottoNumberArchive](https://github.com/JohannesFriedrich/LottoNumberArchive/blob/master/lotto_api.json); 4.870 Kernziehungen wurden anhand Datum und Zahlenfolge abgeglichen, und 2.984 überlappende Superzahlwerte stimmten ohne Abweichung überein. Zusätzlich wurden alle 5.074 Kernziehungen und alle 6.588 vollständigen 6aus49-Sitzungen gegen das offizielle [WestLotto-Gewinnzahlenarchiv](https://www.westlotto.de/wlinfo/WL_InfoService?gruppe=ErgebnisDownload&client=wldl&jahr_von=1955&jahr_bis=2026&spielart=LOTTO&format=csv) abgeglichen. Dabei wurden 262 Superzahlwerte der Mittwoch-A/B-Reihe korrigiert; der erneute Abgleich meldete danach keine Abweichungen.

Der App-Kernvergleich nutzt weiterhin den 5.074er-Kernbestand. Die erweiterte 6.588er-Reihe wird separat und zusätzlich automatisiert ausgewertet, damit die historische Mittwoch-A/B-Sonderphase nicht unbemerkt mit der später vereinheitlichten Ziehungsserie vermischt wird. Im erweiterten Backtest erreicht der neue V21-M-Stand 4.522 Ziehungen mit mindestens 3 Treffern gegenüber 4.487 bei V17, 302 mit mindestens 4 gegenüber 295 und 9 mit mindestens 5 gegenüber 9. Die 6.588er-Serie enthält für keines der beiden Portfolios einen historischen Sechser.


## Walk-forward-Prüfung

Ein reproduzierbarer Expanding-Window-Test prüft 4.074 spätere Ziehungen in 41 Zeitfenstern. V21-M liegt bei der durchschnittlichen besten Trefferzahl über einer einfachen Frequenzstrategie, aber leicht unter dem Mittel strukturgetreuer Zufallspermutationen desselben 48-Feld-Designs. Diese Zufallskontrolle erhält 720 unterschiedliche Paare und die Zahlenbalance. Damit gibt es keinen Nachweis, dass die konkreten Zahlenlabels von V21-M zukünftige Ziehungen besser treffen. Details und alle Kennzahlen stehen im [Prüfbericht](reports/V21M_EXAKTBERICHT.md).


Der gleiche Walk-forward-Test auf der erweiterten 6.588er-Reihe ergibt ein gemischtes Bild: V21-M liegt beim 3+-Trefferwert und beim Durchschnitt leicht unter dem strukturgleichen Zufallsdurchschnitt, aber bei 4+ und 5+ darüber. Es gibt keine Signifikanzbehauptung und keine Prognose.



### Separate historische Sechser-Variante

Die Datei [portfolio-v21m-historical-sixer.csv](portfolio-v21m-historical-sixer.csv) enthält die historische Ziehung vom 22.01.2011 (3, 7, 14, 19, 23, 35) als Tippfeld und erzielt damit einen historischen Sechser. Dafür hat sie 717 statt 720 verschiedene Zahlenpaare und eine exakte 3+-Abdeckung von 9.635.939. Sie ist eine bewusst getrennte Alternative, nicht der aktive Standard. Die strikte Hauptversion bleibt bei 9.653.975 und 720 verschiedenen Paaren.



Ein früherer K6-Exact-Max-Kandidat mit 9.654.017 ist unter [candidates/portfolio-v21m-sixfield-seed20270307-exactmax.csv](candidates/portfolio-v21m-sixfield-seed20270307-exactmax.csv) archiviert. Er wurde inzwischen von einer tieferen Suche übertroffen.



Zwei weitere Top-K-Kandidaten mit 9.654.093 exakten 3+-Kombinationen sind als 5+-gewichtete Alternativen archiviert: [Seed 20270316 / Feld 018](candidates/portfolio-v21m-topk-20270316-seed-16-field018.csv) und [Seed 20270319 / Feld 013](candidates/portfolio-v21m-topk-20270319-seed-19-field013.csv). Sie erzielen eine historische 5+-Sitzung mehr als der Standard, aber zehn 3+-Sitzungen und eine 4+-Sitzung weniger; deshalb bleiben sie Alternativen.



Die gepaarten statistischen Tests gegen V17 (Best-Hit-Sign-Test und McNemar-Tests für 3+/4+/5+/6+, jeweils mit Benjamini-Hochberg-Korrektur) ergaben keine statistisch signifikanten historischen Unterschiede; alle korrigierten q-Werte lagen bei 1,00. Die exakten Kombinationszahlen sind reproduzierbare Portfolio-Abdeckungswerte, keine Prognose zukünftiger Ziehungen.


Aktueller Arbeitsstand und Portfolio-Entscheidungen: [PROJECT_STATUS.md](PROJECT_STATUS.md).


Die tiefere Top-K-Runde fand außerdem einen exakt geprüften Exact-Max-Kandidaten mit 9.654.386: [Seed 20270326 / Kandidat 001](candidates/portfolio-v21m-deep-seed20270326-candidate001.csv). Er liegt exakt 411 über dem aktiven Standard, hat im vollständigen historischen Rückblick aber 2 weniger 4+-Sitzungen und eine leicht niedrigere mittlere beste Trefferzahl. Er bleibt daher eine separate Exact-Max-Alternative; der aktive Standard bleibt die historisch ausgewogenere Variante.
