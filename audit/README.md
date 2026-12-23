# SIX FACTOR 49 – Audit-Labor (Entwicklungszweig)

Dieser Zweig ist ein separates Prüf- und Entwicklungsprojekt. Die veröffentlichte App auf `main` wird durch diese Dateien nicht verändert.

## Ziel

Der Audit-Lauf soll die Datenintegrität, die Portfolio-Struktur und die rückblickenden Trefferzahlen unabhängig vom Browser-Code kontrollieren. Er ist bewusst kein Vorhersagemodell.

## Voraussetzungen

- Python 3.10 oder neuer
- Keine zusätzlichen Python-Pakete erforderlich
- Die beiden CSV-Dateien aus dem Projektordner

## Start

Im Projektordner ausführen:

```bash
python audit/audit_six_factor_49.py historical-draws-1955-2026.csv portfolio-v17.csv
```

Zusätzlicher Vergleich mit 200 reproduzierbar erzeugten Zufallsportfolios:

```bash
python audit/audit_six_factor_49.py historical-draws-1955-2026.csv portfolio-v17.csv --random-portfolios 200 --seed 490049
```

Die Ausgabe ist JSON und enthält SHA-256-Prüfsummen der Eingabedateien, Integritätsprüfungen, die Überschneidungsverteilung der Tippfelder und die unabhängig neu berechnete Trefferverteilung.

## Was der Monte-Carlo-Vergleich aussagt – und was nicht

Er vergleicht V17 mit zufällig erzeugten Portfolios gleicher Feldanzahl auf derselben historischen Ziehungsfolge. Der Vergleich beschreibt, wie ungewöhnlich das beobachtete Rückblick-Ergebnis gegenüber diesem Zufallsportfolio-Modell ist.

Er ist **kein** unabhängiger Zukunftstest. Wenn V17 anhand derselben historischen Ziehungen entwickelt oder ausgewählt wurde, bleibt der historische Vergleich von Auswahlverzerrung betroffen. Ein kleiner Monte-Carlo-p-Wert würde diese Verzerrung nicht beseitigen.

## Nächster methodischer Schritt

Vor einer echten Walk-forward-Optimierung muss ein unveränderlicher Portfolio-Freeze-Zeitpunkt dokumentiert werden. Nur Ziehungen nach diesem Stichtag dürfen als unangetastete Out-of-sample-Prüfung gelten. Falls das Portfolio mit Daten bis Dezember 2026 entwickelt wurde, kann keine Ziehung aus diesem Zeitraum nachträglich als unangetasteter Test ausgegeben werden.

Jeder neue Optimierungsversuch muss protokolliert werden (Methode, Parameter, verwendete Daten, Ergebnis und Anzahl der getesteten Varianten). Ein finaler Testbestand darf nicht wiederholt zur Auswahl neuer Varianten verwendet werden.

## Sicherheits- und Fairnesshinweis

Bei einer fairen LOTTO-6aus49-Ziehung besitzt jede gültige Sechserkombination dieselbe Ziehungswahrscheinlichkeit. Die Software bewertet historische Strukturen und Testmethoden; sie kann keinen Gewinn garantieren und aus Vergangenheitsdaten keine verlässlichen nächsten Zahlen ableiten.
