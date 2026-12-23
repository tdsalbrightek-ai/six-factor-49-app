# V21-M – korrigierte Backtracking-Suche: Build- und Laufprüfung

Stand: 23.12.2026  
Branch: `finalization`

## Anlass

Die vorherige V21-N-Kandidatenkonstruktion verwendete nicht zuverlässig jeden der 24 Ausgangsplätze genau einmal. Der damalige Kandidat und sein behaupteter Vorteil werden deshalb nicht als gültiges Optimierungsergebnis gewertet. V17 bleibt die unveränderte Referenz.

## Korrekturen in V21-M

- 24 einzelne Ausgangsplätze werden über eine Slot-Maske verwaltet; ein Slot kann nur einmal verwendet werden.
- Jedes neu gebildete Feld enthält sechs verschiedene Zahlen.
- Bereits verwendete Zahlenpaare werden während der Suche ausgeschlossen.
- Die Häufigkeitsverteilung der 24 Zahlenplätze aus den vier Ausgangsfeldern wird mit `sameSlots` exakt verglichen.
- Der vollständige 48-Felder-Kandidat wird zusätzlich gegen die Portfolio-Strukturregeln validiert.
- Die Paar-Bitmaske hat 2.402 Bits und deckt damit auch den höchsten Paarindex ab.

## Prüfergebnisse

### Lokaler Build

Kompiliert mit:

```bash
g++ -O3 -std=c++17 -Wall -Wextra -Wpedantic
```

Ergebnis: erfolgreich.

### Lokaler reproduzierbarer Suchlauf

Parameter: 100 Neustarts, 30.000 deterministisch erzeugte Testziehungen, Seed 20261223, 2.000.000 Knotengrenze je Neustart.

Ergebnis:

- 100 vollständige Lösungen gefunden
- 100 Kandidaten bestanden Struktur- und Slot-Multiset-Prüfung
- V17-Stichprobenwert: 20.583 Ziehungen mit mindestens drei Treffern
- bester gefundener Kandidat: 20.583
- kein Kandidat übertraf V17 in dieser Stichprobe

Zusätzlicher Smoke-Test: 10/10 gültige Kandidaten bei 1.000 Testziehungen; V17 und bester Kandidat jeweils 699.

## GitHub Actions

Der Lauf zur Codeversion `b7af5b4f16a0e6aa6ea6f13aec5b670f3bfaa87f` war erfolgreich. Kompilation, V17-Validierung, vollständige Enumeration aller 13.983.816 Kombinationen und der Such-Smoke-Test wurden erfolgreich abgeschlossen.

Der alte V21-N-Testschritt wird aus dem Workflow entfernt, da er den früheren Kandidaten testete, nicht die Slot-Erhaltung der korrigierten V21-M-Suche. Der neue CI-Schritt verlangt mindestens einen gültigen Kandidaten aus dem deterministischen Smoke-Test.

## Bewertung und nächste Schritte

V21-M ist jetzt technisch ausführbar und erfüllt in den ausgeführten Tests die vorgesehenen Struktur- und Slot-Bedingungen. Es wurde **keine Verbesserung gegenüber V17** gefunden. Die 100 Suchläufe sind ein Screening, keine vollständige Suche über alle möglichen Vierfeld-Neuaufteilungen.

Jeder künftige Kandidat muss weiterhin unabhängig validiert und über alle 13.983.816 möglichen Ziehungen exakt enumeriert werden. Ein Stichprobenvorteil allein reicht nicht aus.

V17, `main` und die Live-App bleiben unverändert. Es wurde nichts zusammengeführt oder veröffentlicht.
