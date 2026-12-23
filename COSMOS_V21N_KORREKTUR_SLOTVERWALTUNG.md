# Korrekturhinweis zu V21-N und V21-M

Stand: 23.12.2026  
Branch: `finalization`

## Wichtige Korrektur

Bei einer erneuten Prüfung des Backtracking-Quellcodes wurde ein Fehler in der Slot-Verwaltung gefunden: Frühere Versionen konnten dieselben der 24 Quell-Slots in mehr als einem neu gebildeten Feld auswählen. Damit war die behauptete Erhaltung der 24-Zahlen-Multimenge nicht garantiert.

Die zuvor dokumentierte V21-N-Kandidatenkonstruktion ist deshalb **nicht als Ergebnis des spezifizierten Vier-Feld-Repartitionierers belastbar**. Die Datei bleibt als historisches Experiment gespeichert, wird aber nicht als validierter Repartitionierungskandidat geführt. Die gemeldeten Abdeckungszahlen sind bis zu einer unabhängigen Wiederholung mit korrigiertem Ablauf zurückzustellen.

## Korrektur in V21-M

`tools/sf49_repair.cpp` wurde geändert:
- Eine 24-Bit-Maske `usedSlots` verhindert, dass ein Quell-Slot mehrfach verwendet wird.
- Jede der vier neuen Gruppen muss sechs unterschiedliche Slot-Indizes verwenden.
- `sameSlots()` vergleicht zusätzlich die Zahlenhäufigkeiten der vier Quellfelder und der vier Zielfelder.
- Der vollständige Portfolio-Validator prüft weiterhin alle 720 Paarplätze, Feld-Eindeutigkeit und globale Zahlenverwendung.

## Status

- Quellcode aktualisiert und aus GitHub zurückgelesen.
- Noch kein bestätigter Build-/Suchlauf für diese korrigierte Version.
- V17 bleibt Referenz und unverändert.
- Kein Kandidat wird auf Basis des alten V21-N-Laufs übernommen.
- Kein Merge, keine Änderung an `main` oder Live-App.

## Nächster Schritt

Die korrigierte Version muss zuerst kompilieren und einen reproduzierbaren Suchlauf bestehen. Jeder gefundene Kandidat wird danach strukturell validiert und vollständig über alle 13.983.816 Kombinationen enumeriert. Erst dann darf ein neuer Ergebnisbericht erstellt werden.
