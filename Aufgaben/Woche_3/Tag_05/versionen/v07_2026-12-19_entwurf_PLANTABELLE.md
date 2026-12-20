### Ergänzung: Plantabelle des Zusatzes

| Schritt | Datei oder Zelle | Beleg nach der Ausführung |
|---|---|---|
| Refactoring abschließen | Zellen 70 bis 95 | Prüfsumme, Hygiene-Prüfung und Copilot-Auswertung |
| 3 Warnstufen festlegen | Zelle 96 | Vorab notierte Erwartungen |
| Zusatz schreiben | Zelle 97 | 4 Python-Dateien unter `warnung/` |
| Proben ausführen | Zelle 99 | Exitcodes, Alarmtext, alter Zeitstempel und Hashvergleich |
| Betriebsgrenze lesen | Zelle 100 | Eigener externer Prüftakt noch einzurichten |

Laufbeleg v06 vom 19.12.2026: 2 vollständige Läufe mit neuem Kernel, Execute und Coalesce jeweils Exitcode 0. Je Lauf 50 ausgeführte Codezellen, 10 Pfadproben mit eingetroffener Erwartung (7 abgewiesene, 3 angenommene Proben), 12 Kanalprüfungen mit Sollwert und 3 abgewiesene Kanal-Gegenproben; 0 Fehler in der Belegprüfung. CSV-SHA256 beider Läufe: `d0cc29e1498f7023e0a5c995fac34041933e42477a355509d02f2f8a0fa8003b`. Die 3 Rohdateien stimmen vor und nach den Läufen mit ihren festen Sollwerten überein. Die gespeicherten Notebook-Ausgaben stammen aus Lauf 2. Im Nachlauf wurde nur Markdown-Zelle 102 berichtigt; Codequellen, Ausgaben und Ausführungszähler blieben erhalten.

Die Belegdateien der beiden Läufe (Protokolle, Exitcodes und die Ergebnisdatei je Lauf) werden getrennt von den Tagesdateien aufbewahrt und liegen nicht im Repository.

Fassung v07 vom 19.12.2026: nur Textänderungen ohne neuen Lauf, der Laufbeleg von v06 gilt weiter. Grund: Die Beträge im Fließtext von Zelle 121 stehen jetzt in deutscher Schreibweise, und unter versionen/ liegen die Fassungen v05 und v06 als Kopien.

| Änderung am 19.12.2026 | Zelle | Grund und vorab geplanter Beleg |
|---|---|---|
| 6 Hygiene-Fragen zuordnen | 69 und 70 | Grenzen der 14 Bedingungen sichtbar machen |
| Feste Pfade statisch prüfen und auflösen | 70, 81 bis 83 | Pfad mit Datenordner und Path-Aufruf sollen gemeldet werden; Logtext und Docstring sollen durchgehen |
| Grund des getrennten Zusatzes | 96 bis 102 | Datenvergleich und bewusst geändertes Alarmverhalten getrennt mit Zelle 99 verknüpfen |
| stdout, stderr und Logdatei getrennt prüfen | 121 und 122 | Kanalvertrag für Patient und Projekt mit 12 Kanalprüfungen und 3 Gegenproben belegen |
| Fassung v07: Beträge im Fließtext in deutscher Schreibweise | 121 | Nur Markdown geändert; Code, Sollwerte und Ausgaben der Zelle 122 bleiben wie in v06, kein neuer Lauf |
