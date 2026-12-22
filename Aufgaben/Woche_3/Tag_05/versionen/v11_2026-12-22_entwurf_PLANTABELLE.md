### Ergänzung: Plantabelle des Zusatzes

| Schritt | Datei oder Zelle | Beleg nach der Ausführung |
|---|---|---|
| Refactoring abschließen | Zellen 72 bis 97 | Prüfsumme, Hygiene-Prüfung und Copilot-Auswertung |
| 3 Warnstufen festlegen | Zelle 98 | Vorab notierte Erwartungen |
| Zusatz schreiben | Zelle 99 | 4 Python-Dateien unter `warnung/` |
| Proben ausführen | Zelle 101 | Exitcodes, Alarmtext, leere Zahlen, alter Zeitstempel und Hashvergleich |
| Betriebsgrenze lesen | Zelle 102 | Eigener externer Prüftakt noch einzurichten |

Laufbeleg v06 vom 19.12.2026: 2 vollständige Läufe mit neuem Kernel, Execute und Coalesce jeweils Exitcode 0. Je Lauf 50 ausgeführte Codezellen, 10 Pfadproben mit eingetroffener Erwartung (7 abgewiesene, 3 angenommene Proben), 12 Kanalprüfungen mit Sollwert und 3 abgewiesene Kanal-Gegenproben; 0 Fehler in der Belegprüfung. CSV-SHA256 beider Läufe: `d0cc29e1498f7023e0a5c995fac34041933e42477a355509d02f2f8a0fa8003b`. Die 3 Rohdateien stimmen vor und nach den Läufen mit ihren festen Sollwerten überein. Die gespeicherten Notebook-Ausgaben stammen aus Lauf 2. Im Nachlauf wurde nur Markdown-Zelle 104 berichtigt; Codequellen, Ausgaben und Ausführungszähler blieben erhalten.

Die Belegdateien der beiden Läufe (Protokolle, Exitcodes und die Ergebnisdatei je Lauf) werden getrennt von den Tagesdateien aufbewahrt und liegen nicht im Repository.

Fassung v07 vom 19.12.2026: nur Textänderungen ohne neuen Lauf, der Laufbeleg von v06 gilt weiter. Grund: Die Beträge im Fließtext von Zelle 123 stehen jetzt in deutscher Schreibweise, und unter versionen/ liegen die Fassungen v05 und v06 als Kopien.

| Änderung am 19.12.2026 | Zelle (Nummerierung ab v09) | Grund und vorab geplanter Beleg |
|---|---|---|
| 6 Hygiene-Fragen zuordnen | 71 und 72 | Grenzen der 14 Bedingungen sichtbar machen |
| Feste Pfade statisch prüfen und auflösen | 72, 83 bis 85 | Pfad mit Datenordner und Path-Aufruf sollen gemeldet werden; Logtext und Docstring sollen durchgehen |
| Grund des getrennten Zusatzes | 98 bis 104 | Datenvergleich und bewusst geändertes Alarmverhalten getrennt mit Zelle 101 verknüpfen |
| stdout, stderr und Logdatei getrennt prüfen | 123 und 124 | Kanalvertrag für Patient und Projekt mit 12 Kanalprüfungen und 3 Gegenproben belegen |
| Fassung v07: Beträge im Fließtext in deutscher Schreibweise | 123 | Nur Markdown geändert; Code, Sollwerte und Ausgaben der Zelle 124 bleiben wie in v06, kein neuer Lauf |

Stand v10 vom 20.12.2026: Gegenüber v09 sind die Codezellen 56, 67, 77, 87, 99, 111, 119 und 124 berichtigt; das Notebook ist in 2 neuen vollständigen Läufen mit neuem Kernel ausgeführt. Die Länder-Handrechnung (Zellen 46 und 47, seit v09) meldet 4 von 4 stimmenden Handwerten. Zellnummern in Code, Ausgaben, Kommentaren und Runbook sind seit v10 die Nummern dieser Fassung.

Stand v11 vom 22.12.2026: Gegenüber v10 sind die Codezellen 35, 56, 67, 99, 101 und 119 geändert (Abbruch beim Umwandeln der Preise, leere Zahlen im Warnungs-Zusatz, Runbook); das Notebook ist in 2 neuen vollständigen Läufen mit neuem Kernel ausgeführt.
