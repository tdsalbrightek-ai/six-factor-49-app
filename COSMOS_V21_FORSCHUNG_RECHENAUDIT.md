# SIX FACTOR 49 – Forschungs- und Rechenprüfung V21 (Entwurf)

Stand: 23.12.2026  
Branch: `finalization`  
Status: Forschungsnotiz / keine freigegebene Spielstrategie  
Keine Änderung an V17, V20, historischen Rohdaten oder öffentlicher App.

## Kurzfazit

Die internationale Literatur liefert vor allem drei belastbare Verbesserungsrichtungen:

1. **Kombinatorische Abdeckung / Set Covering:** Tippfelder so konstruieren, dass sie bei einer festgelegten Anzahl Felder möglichst viele unterschiedliche Ziehungen bzw. Teiltreffer-Konstellationen abdecken.
2. **Korrekte Zufallsprüfung für Ziehungen ohne Zurücklegen:** Standard-Chi-Quadrat-Tests dürfen nicht unbesehen auf Zahlen und Zahlenpaare übertragen werden.
3. **Schutz vor Data Snooping:** Jede zusätzliche Modellvariante erhöht die Gefahr, zufällige historische Treffer als Muster fehlzuinterpretieren.

Die Prüfung des vorhandenen COSMOS-Codes zeigt außerdem eine echte Redundanz: Das bisherige Zahlen-Netzwerk enthält keine zusätzliche Information gegenüber der Gesamthäufigkeit.

## 1. Geprüfte Datenbasis

Repository-Datei: `historical-draws-1955-2026.csv`  
Datei-Blob-SHA: `9d2134dab45e2c2f762726f6fc0b91cfe4ec5159`

Automatische Strukturprüfung:
- 5.074 Datensätze
- erster Datensatz: 09.10.1955
- letzter Datensatz: 19.12.2026
- 5.074 eindeutige Datumswerte
- alle Zeilen enthalten sechs verschiedene Zahlen im Bereich 1–49
- keine fehlerhaften oder doppelten Ziehungsdaten in dieser Prüfung gefunden

Diese Prüfung bestätigt Format und Grundstruktur, nicht die unabhängige Echtheit jeder historischen Ziehung.

## 2. Bestehende COSMOS-Rechnungen: konkrete Verbesserungen

### 2.1 Zahlen-Netzwerk entfernen oder neu definieren

Im aktuellen `graphStats` / `buildCosmosPortfolios` wird für jede Ziehung jede der sechs Zahlen mit den fünf anderen Zahlen verbunden. Der gewichtete Knotengrad einer Zahl ist daher exakt:

`degree(n) = 5 × frequency(n)`

Das Netzwerk-Ranking ist somit mathematisch identisch mit dem Häufigkeitsranking (bei gleicher Tie-Break-Regel). Es ist kein unabhängiger Indikator. Die V21-Folge: Netzwerk nicht mehr als separates Signal zählen. Ein künftiges Netzwerk müsste echte zusätzliche Information verwenden, z. B. zeitlich bedingte Paar-Abweichungen gegenüber dem Nullmodell, und diese außerhalb der Trainingsdaten bestätigen.

### 2.2 Spektralanalyse sauberer machen

Die Spektralroutine verwendet eine FFT/Periodogramm-Leistung. Für die V20-Portfolios werden 256 Beobachtungen je Zahl genutzt; 256 ist bereits eine Zweierpotenz, daher entsteht dort kein Zero-Padding. In der Gesamt-Diagnose über die komplette Historie wird dagegen auf 8.192 Werte aufgefüllt. Die angezeigte Periode `size/k` ist dann eine Periode des aufgefüllten Signals und nicht ohne Weiteres eine interpretierbare Periodenlänge der ursprünglichen 5.074 Ziehungen.

Verbesserungen:
- Periodenlänge stets in Bezug auf die tatsächliche Stichprobenlänge interpretieren.
- Fensterfunktion (z. B. Hann) und detrending dokumentieren.
- nicht den stärksten Peak isoliert als Signal ausgeben.
- Maximalpeak gegen simulationsbasierte Nullverteilung testen.
- 49 Zahlen × mehrere Frequenzbereiche als Mehrfachtest korrigieren.
- Spektralranking nur als exploratives Merkmal führen, bis ein vorab festgelegter Test es bestätigt.

### 2.3 Kalman-Modell kalibrieren statt Parameter fest verdrahten

Aktuell sind Startwert, Prozessrauschen und Messrauschen fest codiert (`mean=6/49`, `variance=.02`, `q=.0008`, `r=.12`). Das ist eine Glättungsheuristik, keine aus dem Lotto-Prozess geschätzte Zustandsdynamik.

Verbesserungen:
- Parameter ausschließlich innerhalb jedes Trainingsfensters schätzen.
- einfache Baselines (konstante Rate 6/49 und rollierende Häufigkeit) mitprüfen.
- Parameter nicht auf dem späteren Testfenster optimieren.
- Kalman nur behalten, wenn es gegenüber diesen Baselines reproduzierbar einen Mehrwert zeigt.

### 2.4 Monte-Carlo-Prüfung erweitern

Die aktuelle Diagnose permutiert die Trefferfolge nur für Zahl 1 und testet Lag-1-Autokorrelation. Das prüft nur eine einzelne Form serieller Abhängigkeit und ist keine vollständige Zufallsprüfung.

V21 sollte:
- alle 49 Zahlen sowie definierte Paar-/Triplet-Statistiken prüfen;
- Nullsimulationen ganze Ziehungen mit sechs verschiedenen Zahlen aus 1–49 erzeugen;
- mehrere Kennzahlen gemeinsam berücksichtigen;
- p-Werte mit Benjamini-Hochberg oder einem Max-Statistik-Verfahren korrigieren;
- Effektgrößen und Konfidenz-/Simulationsintervalle statt nur p-Werte berichten.

## 3. Exakte Referenzrechnung für Zahlenpaare

Bei einer fairen 6-aus-49-Ziehung ohne Zurücklegen ist die Wahrscheinlichkeit, dass ein bestimmtes Zahlenpaar gemeinsam gezogen wird:

`P(Paar) = (6/49) × (5/48) = 5/392 ≈ 1,27551 %`

Für 5.074 Ziehungen beträgt der rechnerische Erwartungswert je festem Paar:

`5.074 × 5/392 ≈ 64,72 gemeinsame Vorkommen`

Die beobachteten häufigsten Paare in der aktuellen historischen Datei waren:
- 6–33: 95
- 32–43: 92
- 20–33: 90
- 6–22: 89
- 24–31: 89
- 37–42: 88
- 5–18: 88
- 10–11: 88

Wichtig: Die seltensten Paare sind ebenfalls erwartbar. Es gibt 1.176 mögliche Paare und viele gleichzeitige Vergleiche. Eine Rangliste allein belegt kein Muster. Vor einer Interpretation braucht es einen korrekten gemeinsamen Nulltest, Korrektur für Mehrfachvergleiche und eine zeitlich getrennte Validierung.

## 4. Kombinatorische Abdeckung – neuer Optimierungszweig

Die Covering-Design-Literatur formuliert die Ticketwahl als Set-Covering-/Covering-Design-Problem. Das ist für unser 48-Felder-Portfolio unmittelbar relevant, weil es die Verteilung der Felder optimiert, nicht die Ziehung vorhersagt.

Eine dokumentierte Konstruktion für C(49,6,5) umfasst 325.205 Sechserblöcke und deckt jede 6er-Menge mit mindestens fünf gemeinsamen Zahlen ab. Das ist eine vollständige mathematische Garantie bei dieser enormen Feldzahl – nicht mit 48 Feldern erreichbar.

Für unsere 48 Felder ist daher ein **begrenztes Optimierungsproblem** sinnvoll:
- Zielfunktion A: maximale Anzahl unterschiedlicher 6er-Ziehungen mit mindestens 3 Treffern.
- Zielfunktion B: maximale Anzahl mit mindestens 4 Treffern.
- Zielfunktion C: Verteilung der Abdeckung über alle 13.983.816 möglichen Ziehungen.
- Nebenbedingungen: 48 eindeutige Felder, je sechs Zahlen, kontrollierte Zahlennutzung und begrenzte Überschneidung zwischen Tippfeldern.

Algorithmus-Kandidaten:
- greedy maximum coverage als nachvollziehbare Baseline;
- lokale Suche / simulated annealing als Verbesserer;
- integer programming bzw. CP-SAT, falls verfügbar;
- mehrere unabhängige Seeds und exakte Vollenumeration zur Bewertung.

Alle Kandidaten werden gegen V17, V20 und viele zufällige 48-Felder-Portfolios verglichen. Die Bewertung muss auf dem vollständigen Kombinationsraum oder einer nachweislich unverzerrten Stichprobe beruhen. Historische Treffer werden nicht als Optimierungsziel verwendet, wenn wir die Kombinatorik selbst bewerten.

## 5. Auszahlungsmodell als separates Modul

Internationale Forschung dokumentiert, dass Spielerzahlen nicht gleichmäßig wählen: Geburtstage, kleine Zahlen, Glückszahlen und ästhetische Muster beeinflussen die Auswahl. Das verändert nicht die Chance, dass eine Kombination gezogen wird, kann aber die erwartete Teilung eines Gewinns beeinflussen.

Für LOTTO 6aus49 könnten wir später ein Popularitätsmodell entwickeln. Ohne deutsche Verkaufs-/Tippdaten bleibt es jedoch ein Proxy-Modell. Es darf nicht als empirisch bewiesene Vorhersage der Mitgewinnerzahl ausgegeben werden.

## 6. V21-Arbeitsplan

1. **V21-A – Code-Audit:** Netzwerkredundanz entfernen; FFT-Periodenanzeige und Diagnostik korrigieren; Kalman-Parameter dokumentieren.
2. **V21-B – Statistik-Audit:** korrekte Nullsimulation ganzer 6-aus-49-Ziehungen, Paar-/Triplet-Tests, Mehrfachtestkorrektur.
3. **V21-C – Wheel-Optimierer:** 48-Felder-Set-Covering/Maximum-Coverage entwickeln; Vollenumeration gegen alle 13.983.816 Ziehungen.
4. **V21-D – Walk-forward:** nur vorab eingefrorene Varianten testen; V17 und Zufall als Benchmarks; Ergebnisse mit Unsicherheitsintervallen veröffentlichen.
5. **V21-E – Auszahlungsmodell:** erst beginnen, wenn belastbare Verkaufs- oder Tippdaten verfügbar sind.

## 7. Entscheidung / Grenzen

Noch keine bestehende Tippfeld-Version wird ersetzt. V17 bleibt unverändert. V20 bleibt eingefroren. Diese Notiz ist ein Forschungsplan und Code-Audit, keine Behauptung, dass ein neues Verfahren die Ziehungswahrscheinlichkeit erhöht.

Bei einer fairen Ziehung besitzt jede gültige Sechserkombination dieselbe Wahrscheinlichkeit. Optimierung kann die Abdeckung eines festgelegten Feldportfolios oder – bei geeigneten Daten – die erwartete Gewinnteilung untersuchen, aber keine künftigen Zahlen zuverlässig vorhersagen.

## Quellen

- Genest, Lockhart & Stephens (2002), *χ² and the lottery*: https://www.sfu.ca/~lockhart/Research/Papers/GenestLockhartStephensJRSSD02.pdf
- Coronel-Brizio et al. (2008), *Statistical auditing and randomness test of lotto k/N-type games*: https://doi.org/10.1016/j.physa.2008.07.017
- Crescenzi, Montecalvo & Rossi (2004), *Optimal covering designs: complexity results and new bounds*: https://doi.org/10.1016/j.dam.2003.11.006
- Covering Repository: https://coveringrepository.com/
- Stömmer, C(49,6,5) construction (325.205 blocks): https://ljcr.dmgordon.org/cover/show_cover.php?k=6&t=5&v=49
- Mohammadi & Nakhaei Kamal Abadi (2012), *Heuristic algorithm for solving the integer programming of the lottery problem*: https://doi.org/10.1016/j.scient.2012.04.015
- White (2000), *A Reality Check for Data Snooping*: https://users.ssc.wisc.edu/~behansen/718/White2000.pdf
- Wang et al. (2016), *Number preferences in lotteries*: https://www.cambridge.org/core/journals/judgment-and-decision-making/article/number-preferences-in-lotteries/47BA27051627CEED421AD3AEE255521E
- Turner (2010), *Lottery ticket preferences as indicated by the variation in the number of winners*: https://pubmed.ncbi.nlm.nih.gov/20047083/
