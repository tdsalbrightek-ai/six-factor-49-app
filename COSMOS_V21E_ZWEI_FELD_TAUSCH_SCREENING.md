# SIX FACTOR 49 – V21-E Zwei-Feld-Tausch-Suche (Screening)

Stand: 23.12.2026  
Branch: `finalization`  
Status: reproduzierbares Screening; kein neuer Kandidat freigegeben.

## Ziel

V17 soll bei ≥3-Treffer-Abdeckung verbessert werden, während die Zahlennutzung und die paarweise Eindeutigkeit der Zahlenpaare erhalten bleiben.

## Suchoperation

Eine Zahl wird zwischen zwei Feldern ausgetauscht:
- Feld A gibt Zahl x an Feld B ab.
- Feld B gibt Zahl y an Feld A ab.
- Damit bleiben die Häufigkeiten aller 49 Zahlen unverändert.
- Es werden nur Kandidaten zugelassen, bei denen alle 720 Zahlenpaare weiterhin eindeutig bleiben und kein Feldpaar mehr als eine gemeinsame Zahl besitzt.

Ausgeschlossen wurden Scheinänderungen mit x=y.

## Ergebnis der zulässigen Nachbarschaft

- Alle Feldpaare und Austauschpositionen systematisch untersucht.
- 12 echte, strukturell zulässige Zwei-Feld-Tausche gefunden.
- 100.000 feste, reproduzierbar gezogene 6-aus-49-Kombinationen als Screening-Stichprobe verwendet.
- V17-Baseline in dieser Stichprobe: 68.893 von 100.000 Ziehungen mit mindestens einem Feld mit ≥3 Treffern.
- Bester der 12 Tausch-Kandidaten: 66.824 von 100.000.
- Kein Kandidat übertraf V17 in der Stichprobe.

Die Kandidatenwerte (Trefferabdeckung ≥3 von 100.000) lagen bei:
66.824; 66.808; 66.804; 66.796; 66.794; 66.776; 66.758; 66.752; 66.748; 66.741; 66.741; 66.722.

## Interpretation

Der untersuchte einfache Tausch zwischen zwei Feldern verschlechterte die ≥3-Abdeckung in der festen Stichprobe durchgehend. Das ist ein Screening-Ergebnis, keine vollständige mathematische Aussage über alle möglichen 6-aus-49-Ziehungen. Die Kandidaten wurden in dieser Runde nicht vollständig über alle 13.983.816 Ziehungen enumeriert, weil keiner die Screening-Baseline erreichte.

Die vorherige V21-D-Prüfung betraf Ein-Zahl-Austausche in einem Feld. Diese V21-E-Prüfung betrifft den Austausch einer Zahl zwischen zwei Feldern. Beide Suchumgebungen sind damit lokal erschöpft, aber globale Optimalität ist nicht bewiesen.

## Nächster Schritt

Eine Suche mit gekoppelten Mehrfach-Änderungen über mindestens vier Felder (zwei oder mehr gleichzeitige Trades) ist erforderlich, um aus der lokalen Sackgasse herauszukommen. Solche Kandidaten müssen zuerst alle Strukturbedingungen bestehen und anschließend mit unabhängiger Stichprobe vorgefiltert werden. Nur Kandidaten, die auf unabhängigen Stichproben gewinnen, werden exakt enumeriert.

## Unverändert

- `portfolio-v17.csv` blieb unverändert.
- V20-Vorwärtstest blieb unverändert.
- Historische Ziehungsdaten blieben unverändert.
- Öffentliche App blieb unverändert.

Keine Aussage über erhöhte Ziehungswahrscheinlichkeit: Die Suche optimiert ausschließlich die Abdeckung eines festen Portfolios über den Kombinationsraum.
