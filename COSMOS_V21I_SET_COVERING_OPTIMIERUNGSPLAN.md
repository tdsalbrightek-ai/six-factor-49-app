# SIX FACTOR 49 – V21-I Exakte Set-Covering-Optimierungsstrategie

Stand: 23.12.2026  
Branch: `finalization`  
Status: Methodenspezifikation; noch kein neuer Portfolio-Kandidat.

## Ausgangspunkt

Der exakte V21-Benchmark weist für V17 aus:
- 48 Felder × 6 Zahlen;
- 720 unterschiedliche feldinterne Zahlenpaare;
- Best ≥3: 9.651.113 von 13.983.816 möglichen Ziehungen;
- Best ≥4: 662.592 (theoretische Packungsobergrenze);
- Best ≥5: 12.432 (theoretische Packungsobergrenze);
- Best =6: 48.

V17 ist damit bei ≥4, ≥5 und =6 bereits an den bekannten Packungsgrenzen. Die offene Kennzahl ist vor allem Best ≥3. Eine neue Suche muss deshalb die höhergradige Abdeckung erhalten und darf nur versuchen, die verbleibenden 6er-Kombinationen mit mindestens drei Treffern besser zu überdecken.

## Präzise mathematische Formulierung

Universum:
`U = { S ⊆ {1,…,49} : |S| = 6 }`, mit `|U| = C(49,6) = 13.983.816`.

Ein Tippfeld `B` mit sechs Zahlen deckt eine Ziehung `S` für die ≥3-Kennzahl ab, wenn `|S ∩ B| ≥ 3`.

Für ein Portfolio `P` aus 48 Feldern ist die Zielmenge:
`C3(P) = { S ∈ U : exists B ∈ P, |S ∩ B| ≥ 3 }`.

Primäres Ziel:
Maximiere `|C3(P)|`.

Harte Strukturbedingungen:
1. genau 48 verschiedene Felder;
2. jedes Feld enthält sechs verschiedene Zahlen aus 1…49;
3. kein Zahlenpaar kommt in zwei Feldern vor;
4. jede Zahl wird fünf- oder sechsmal verwendet (wie bei V17);
5. alle V17-Deckungsereignisse mit ≥4, ≥5 und =6 bleiben erhalten, falls dies durch die Kandidatenprüfung nachweisbar ist.

Wichtig: Die Bedingung 5 darf nicht durch bloße Feldstruktur behauptet werden. Sie muss für jeden Kandidaten exakt enumeriert werden.

## Warum der bisherige lokale Ansatz nicht genügt

Die bisherigen Prüfungen haben einzelne Zahlentausche, Zwei-Feld-Tausche und zufällige Feldzyklen untersucht. Diese Nachbarschaften sind sehr klein und durch die paarweise Eindeutigkeit stark eingeschränkt. Das Scheitern dieser Nachbarschaften beweist keine globale Optimalität.

Eine sinnvolle größere Nachbarschaft ist ein k-Feld-Neuaufbau:
- 4, 6, 8 oder 12 Felder temporär aus dem Portfolio entfernen;
- die verbleibenden Felder als unveränderliche Basis verwenden;
- die entfernten Felder gemeinsam neu konstruieren;
- neue Felder nur aus Zahlenkombinationen bilden, deren 15 Paare noch nicht verwendet wurden;
- Zahlennutzungsgrenzen über den gesamten Neuaufbau einhalten.

## Vorgeschlagener Suchalgorithmus

### Phase A – Kandidatenpool

Erzeuge mit reproduzierbaren Seeds einen großen Pool zulässiger 6er-Felder:
- keine intern wiederholten Zahlen;
- keine bereits verbrauchten Zahlenpaare;
- Berücksichtigung der verbleibenden Zahlennutzung;
- Symmetriebrechung durch kanonische Sortierung.

### Phase B – inkrementelle Coverage-Bewertung

Die Ziehungen werden als 49-Bit-Masken dargestellt. Für jedes Portfolio wird die Abdeckung von ≥3, ≥4, ≥5 und 6 Treffern gezählt.

Für die Suche ist eine inkrementelle Bewertungsfunktion nötig:
- Entfernen der Coverage-Beiträge der ausgetauschten Felder;
- Hinzufügen der Coverage-Beiträge der neuen Felder;
- nur betroffene 6er-Kombinationen neu bewerten;
- finale Kandidaten vollständig enumerieren.

Ein Feld deckt für sich allein `C(6,3) × C(43,3) + C(6,4) × C(43,2) + C(6,5) × C(43,1) + 1` Ziehungen mit mindestens drei Treffern ab, bevor Überschneidungen mit anderen Feldern berücksichtigt werden. Die Portfolio-Zielgröße ist die Vereinigungsmenge, nicht die Summe der Einzelfeldabdeckungen.

### Phase C – Zielfunktion

Primäre Zielfunktion lexikografisch:
1. kein Verlust bei Best ≥4;
2. kein Verlust bei Best ≥5;
3. kein Verlust bei Best =6;
4. danach größtmögliche Best-≥3-Abdeckung.

Zusätzliche Tie-Breaker:
- geringere Überdeckung mehrfacher ≥3-Ereignisse;
- stabile Zahlennutzung;
- reproduzierbare und seed-unabhängige Robustheit.

### Phase D – Verifikation

Jeder neue Rekordkandidat:
1. Strukturprüfung;
2. vollständige Enumeration aller 13.983.816 Ziehungen;
3. unabhängige Implementierung oder zweiter Prüflauf;
4. Vergleich mit V17 und mehreren zufälligen Portfolios;
5. Veröffentlichung der Eingabe- und Ergebnis-Hashes.

## Speicher- und Laufzeitstrategie

Eine Bitset-Repräsentation des Universums benötigt für eine boolesche Coverage-Maske rund 1,75 MB (13.983.816 Bits), bevor Hilfsdaten hinzukommen. Das ermöglicht effiziente Vereinigungs- und Differenzoperationen. Für lokale Änderungen können Abdeckungsmasken je Feld gecacht werden. Die exakte Endprüfung bleibt maßgeblich.

## Freigaberegel

Kein Kandidat ersetzt V17, solange er nicht in der vollständigen Enumeration bei ≥3 strikt besser ist und gleichzeitig ≥4, ≥5 und =6 exakt mindestens gleich gut bleibt. Ein Screening-Vorsprung reicht nicht. Kein Merge, kein Deployment und keine Änderung der öffentlichen App ohne ausdrückliche Freigabe.

## Wissenschaftliche Grenze

Die Optimierung verändert ausschließlich die Abdeckung im vollständigen Kombinationsraum eines festen Portfolios. Sie macht keine Zahlenkombination einer fairen Ziehung wahrscheinlicher und ist keine Vorhersagemethode.
