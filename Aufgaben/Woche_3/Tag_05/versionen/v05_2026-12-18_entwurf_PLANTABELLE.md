### Ergänzung: Plantabelle des Zusatzes

| Schritt | Datei oder Zelle | Beleg nach der Ausführung |
|---|---|---|
| Refactoring abschließen | Zellen 70 bis 95 | Prüfsumme, Hygiene-Prüfung und Copilot-Auswertung |
| 3 Warnstufen festlegen | Zelle 96 | Vorab notierte Erwartungen |
| Zusatz schreiben | Zelle 97 | 4 Python-Dateien unter `warnung/` |
| Proben ausführen | Zelle 99 | Exitcodes, Alarmtext, alter Zeitstempel und Hashvergleich |
| Betriebsgrenze lesen | Zelle 100 | Eigener externer Prüftakt noch einzurichten |

Ausführungsstand: Entwurf v05, am 18.12.2026 2 Mal vollständig mit neuem Kernel ausgeführt. Beide Läufe grün: Execute und Coalesce jeweils Exitcode 0, je 49 ausgeführte Code-Zellen und 0 Fehlerausgaben. Die Ergebnis-CSV ist in beiden Läufen bytegleich. Die Ergebnisse der 3 Warnstufen stehen in Zelle 99. Die Proben ersetzen keinen eingerichteten Dauerbetrieb.
