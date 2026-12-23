# SIX FACTOR 49 – COSMOS V20 Vorwärtsprüfung (Präregistrierung)

Status: vorwärtsgerichtetes Prüfprotokoll, eingefroren am 23.12.2026  
Branch: `finalization`  
Keine Freigabe als Spielstrategie. Keine Änderung an V17 oder an der öffentlichen App.

## 1. Zweck und Trennung

Dieses Dokument legt die Regeln fest, bevor die kommenden Ziehungsergebnisse ausgewertet werden. Die nächsten **20 offiziell veröffentlichten LOTTO-6aus49-Ziehungen nach dem Datenstichtag 19.12.2026** bilden den prospektiven Prüfzeitraum. Bereits bekannte oder nachträglich recherchierte Ergebnisse dürfen nicht zur Auswahl oder Veränderung der Tippfelder verwendet werden.

Der eingefrorene Trainingsdatensatz endet am 19.12.2026 (5.074 Ziehungen). Die vom Projektinhaber als legitim bestätigte Ziehung vom 23.12.2026 wird als erster prospektiver Testfall im separaten `forward-draw-log.csv` geführt. Sie wird ausdrücklich **nicht** rückwirkend zum Training verwendet, damit die vorab festgelegten Tippfelder unverändert und der Test frei von Datenleckage bleiben. Quelle/Provenienz: Nutzerangabe im Chat am 23.12.2026; keine unabhängige offizielle Quellenprüfung in diesem Protokoll dokumentiert.

## 2. Eingefrorene Daten- und Codebasis

- Eingefrorene Trainingsdatei: `historical-draws-1955-2026.csv`
- Laufendes Vorwärtsprotokoll: `forward-draw-log.csv`
- Letzter Datensatz: 19.12.2026
- Anzahl: 5.074 Ziehungen
- Datei-Blob-SHA: `9d2134dab45e2c2f762726f6fc0b91cfe4ec5159`
- COSMOS-Implementierung: `cosmos-engine.js`
- Code-Blob-SHA: `abc0033c1fa41ebf8ee668154ed9bdd0e4b77860`
- V17-Referenz: `portfolio-v17.csv`
- V17-Datei-Blob-SHA: `78ac0c0541a101c5f4a4e159c04c2eb9a45594e6`

Änderungen an diesen Ausgangsdateien nach dem Stichtag dürfen nicht rückwirkend in diesen Test einfließen. Korrekturen an historischen Daten werden separat dokumentiert und führen zu einer neuen Testversion.

## 3. Eingefrorene Kandidaten

### A. COSMOS Spektral – sechs feste Felder

Berechnung ausschließlich mit den 5.074 Ziehungen bis einschließlich 19.12.2026:

1. Für jede Zahl 1 bis 49 eine binäre Zeitreihe bilden (1 = Zahl gezogen, 0 = nicht gezogen).
2. Die letzten höchstens 256 Beobachtungen verwenden.
3. Den Mittelwert dieser Reihe abziehen.
4. FFT mit der vorhandenen Implementierung ausführen und die maximale Spektralleistung als Rangwert verwenden.
5. Absteigend nach Rangwert sortieren; bei Gleichstand aufsteigend nach Zahl.
6. Aus der Rangfolge 48 Felder nach der bereits implementierten balancierten Positionsregel erzeugen: Feld i enthält die Rangpositionen `(i*6 + j*8) mod 49` für j=0…5.
7. Für den Sechs-Felder-Test werden unveränderlich die ersten sechs Felder verwendet.

Eingefrorene COSMOS-Spektral-Felder:

| Feld | Zahlen |
|---:|---|
| 1 | 12 · 19 · 21 · 33 · 37 · 39 |
| 2 | 15 · 23 · 38 · 41 · 43 · 46 |
| 3 | 4 · 6 · 7 · 17 · 20 · 36 |
| 4 | 5 · 9 · 14 · 31 · 40 · 44 |
| 5 | 12 · 21 · 26 · 30 · 37 · 47 |
| 6 | 10 · 23 · 32 · 38 · 43 · 49 |

### B. V17 – sechs feste Referenzfelder

Die ersten sechs Felder aus der unveränderten Datei `portfolio-v17.csv`:

| Feld | Zahlen |
|---:|---|
| 1 | 3 · 4 · 8 · 38 · 45 · 49 |
| 2 | 1 · 8 · 10 · 12 · 16 · 25 |
| 3 | 3 · 5 · 12 · 22 · 39 · 47 |
| 4 | 16 · 23 · 24 · 28 · 32 · 38 |
| 5 | 15 · 20 · 23 · 44 · 47 · 48 |
| 6 | 1 · 18 · 30 · 42 · 47 · 49 |

### C. Zufallsreferenz – sechs feste Felder

Einmalig mit xorshift32 und Seed `20261223` erzeugt; anschließend eingefroren:

| Feld | Zahlen |
|---:|---|
| 1 | 8 · 14 · 15 · 35 · 43 · 47 |
| 2 | 4 · 8 · 12 · 23 · 31 · 34 |
| 3 | 14 · 20 · 22 · 25 · 27 · 47 |
| 4 | 3 · 18 · 21 · 33 · 38 · 39 |
| 5 | 13 · 22 · 31 · 37 · 46 · 49 |
| 6 | 16 · 17 · 19 · 25 · 31 · 44 |

## 4. Auswertung je Ziehung

Für jedes der drei festen Sechs-Felder-Portfolios werden erfasst:

- Trefferzahl des besten Feldes (0 bis 6)
- Anzahl der Felder mit mindestens 3, 4, 5 und genau 6 Richtigen
- Superzahl wird separat dokumentiert, aber nicht in den Vergleich der sechs Hauptzahlen eingerechnet, da dieser Kandidat keine Superzahl-Prognose erzeugt.

Primäre Kennzahl: Summe der Treffer des jeweils besten Feldes über die 20 Ziehungen, geteilt durch 20.  
Sekundäre Kennzahlen: Anzahl der Ziehungen mit mindestens 3, mindestens 4, mindestens 5 sowie genau 6 Treffern im besten Feld.

Alle drei Portfolios enthalten exakt sechs Felder. Es wird keine Feldanzahl vermischt.

## 5. Entscheidungsregeln

- Keine Anpassung der Zahlen, Parameter, Fensterlänge, FFT-Auswertung oder Feldbildungsregel während der 20 Ziehungen.
- Kein Austausch einzelner Felder nach Sichtung eines Ergebnisses.
- Jede offizielle Ziehung wird mit Datum, Zahlen, Superzahl, offizieller Quell-URL und Abrufdatum protokolliert.
- Bei fehlender offizieller Bestätigung wird eine Ziehung nicht gewertet.
- Nach 20 bestätigten Ziehungen wird genau eine Gesamtauswertung erstellt.
- Ein besseres Ergebnis in 20 Ziehungen ist ein explorativer Befund und allein kein statistischer Beweis. Bei kleinen Stichproben sind Zufallsschwankungen groß.
- Falls eine weitere Testphase folgt, wird sie als neue Version mit eigenem Stichtag und vorab festgelegtem Protokoll gestartet.

## 6. Was dieser Test aussagen kann – und was nicht

Der Test kann prüfen, ob dieses festgelegte Spektralportfolio in den kommenden 20 Ziehungen gegenüber den beiden festgelegten Sechs-Felder-Referenzen besser oder schlechter abschneidet. Er kann keine Gewinnwahrscheinlichkeit garantieren und beweist bei einem positiven Ergebnis nicht, dass die Methode dauerhaft überlegen ist.

Bei einer fairen Ziehung hat jede gültige Sechserkombination dieselbe Ziehungswahrscheinlichkeit. Die historischen Daten und dieses Protokoll ändern diese mathematische Tatsache nicht.

## 7. Protokollstatus

- [x] Kandidatenmethode festgelegt
- [x] Parameter und Feldbildungsregel festgelegt
- [x] Sechs Spektral-Felder eingefroren
- [x] Sechs V17-Referenzfelder eingefroren
- [x] Sechs Zufallsreferenzfelder mit festem Seed eingefroren
- [x] Auswertungskennzahlen und Entscheidungsregeln festgelegt
- [x] 1. Testziehung aufgenommen: 23.12.2026 – 8, 16, 33, 36, 37, 45; Superzahl 5 (Nutzerangabe, vom Projektinhaber als legitim bestätigt)
- [ ] Weitere 19 Testziehungen gesammelt
- [ ] Gesamtauswertung nach Abschluss erstellt

**Änderungssperre:** Nach Beginn der Vorwärtsprüfung bleiben die oben genannten Portfolios unverändert. Die Ziehung vom 23.12.2026 zählt als erster Testfall und wird nicht in den Trainingsdatensatz zurückgeführt. V17 und die öffentliche App bleiben unangetastet.
