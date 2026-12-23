# SIX FACTOR 49 – Release-Checkliste

## Technische Stabilisierung (Branch: finalization)
- [x] Historische Ziehungsdaten (5.074 Datensätze) strukturell validiert
- [x] V17-Portfolio mit 48 gültigen, unterschiedlichen Feldern validiert
- [x] Superzahl-Abdeckung geprüft: 3.188 Werte vorhanden; fehlende Werte bleiben leer
- [x] Schwerwiegenden JavaScript-Startfehler behoben: Portfolio-Loader verwendet nun korrekt async
- [x] Automatisierte GitHub-Actions-Prüfung für JavaScript-Syntax, Datenstruktur und PWA-Ressourcen eingerichtet
- [x] Automatisierte Prüfung auf GitHub Actions erfolgreich durchlaufen
- [ ] Browser-/Android-Laufzeittest aller Menüpunkte und Interaktionen
- [ ] Trefferprüfung inkl. Gewinnklassenlogik anhand offizieller Regeln testen
- [x] Offizielle Regelhistorie recherchiert und als zeitabhängige Voraussetzung dokumentiert\n- [ ] Historische Regeländerungen und Superzahl-Einführung vollständig in die Gewinnklassenlogik integrieren
- [ ] Offizielle historische Gewinnquoten je Ziehung importieren und gegenprüfen
- [ ] PWA-Installation, Update-Verhalten, Offline-Modus und Icons auf Android testen
- [ ] Datenschutz/Impressum/AGB rechtlich prüfen
- [ ] Backup, Fehlerprotokoll und Versionshinweise einrichten

## Datenhinweis
Die Datei mit Gewinnquoten enthält derzeit nur neun Datensätze für eine Ziehung (12.12.2026). Sie ist kein vollständiges historisches Quotenarchiv. Keine fehlenden Werte schätzen oder ergänzen.

## Freigabesperre
Die öffentliche Freigabe bleibt gesperrt, bis Browser-/Gerätetests, Datenintegrität, rechtliche Pflichtangaben und Funktionsprüfungen dokumentiert abgenommen sind.
