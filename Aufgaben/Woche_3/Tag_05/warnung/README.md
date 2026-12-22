# Warnungs-Zusatz

Wer das Skript nicht beobachtet, sieht die Meldung nicht. Bei meinen eigenen Skripten will ich deshalb einen Fehlerstatus und eine Alarmdatei haben. Wenn der Start ganz ausfällt, muss eine 2. Prüfung von außen nachsehen.

Der Zusatz liegt in `warnung/`. Er ändert keine Bereinigungsregel der 5 Module in `pipeline-projekt/`. Der bisherige Start bleibt `python -X utf8 run_pipeline.py` im Projektordner. Der gesonderte Start aus dem Tagesordner ist `python -X utf8 warnung/start_mit_warnung.py`.

| Stufe | Verhalten | Vorab notierte Erwartung der Probe |
|---|---|---|
| 1 | Fehler ergibt Exitcode 1; Warnung bei 0 Ergebniszeilen oder leeren Zahlen ergibt Exitcode 2 | Ersatzprojekt endet erfolgreich mit leerem Ergebnis: Zusatz liefert 2. Je Zahlenspalte 1 leeres Feld: 2. Ersatzprojekt endet mit 7: Zusatz liefert 1. |
| 2 | `logging` schreibt die Warnung aktiv nach `warnung/zustand/alarm.log` | Datei enthält `WARNING` und die Meldung zu 0 Zeilen beziehungsweise Spalte und Anzahl der leeren Werte. |
| 3 | `totmannschalter.py` liest nur den letzten Erfolg, ohne die Pipeline zu starten | Ein künstlich 26 h alter Erfolg ergibt Meldung und Exitcode 1. Ein frischer Erfolg ergibt 0. |

Ein Erfolg wird erst nach Prozessende ohne Fehler und mit mehr als 0 Ergebniszeilen und ohne leere Werte in `menge`, `preis_eur`, `umsatz_brutto` und `umsatz_netto` in `letzter_erfolg.txt` gespeichert. Ein leeres Feld meldet der Zusatz mit Spalte und Anzahl, zum Beispiel `fehlen Zahlen: preis_eur 42, umsatz_brutto 42, umsatz_netto 42`. Warnung und Fehler erneuern ihn nicht. 25 h sind bereits zu alt. Fehlende, ungültige oder zukünftige Zeitstempel lösen ebenfalls Alarm aus.

**Grenze des Zusatzes:** Geprüft werden Prozessstatus, 0 Ergebniszeilen, leere Werte in 4 Zahlenspalten und das Alter des letzten Erfolgs. Damit ist nicht die fachliche Richtigkeit jeder Ergebniszeile geprüft: Ein falscher, aber gefüllter Wert bleibt unbemerkt, und die Kennungen `bestell_id` und `kunde_id` prüft der Zusatz nicht. Der Totmannschalter braucht einen eigenen regelmäßigen Start, zum Beispiel stündlich mit `python -X utf8 warnung/totmannschalter.py` aus dem Tagesordner. Die Planung ist hier nicht eingerichtet. Fällt auch dieser Prüfer oder der ganze Rechner aus, hilft nur eine Prüfung auf einem anderen System.

Die Alarmdatei meldet lokal. Sie verschickt keine Nachricht. Wer sie nicht öffnet und auch den Exitcode nicht auswertet, bekommt weiter keine sichtbare Benachrichtigung. Für den Betrieb müssen Exitcode oder Datei an eine beobachtete Anzeige angebunden werden. Die Proben ersetzen keinen eingerichteten Dauerbetrieb.

Die Prüfzelle des Notebooks enthält vorab festgelegte Erwartungen, die gespeicherten Ausgaben zeigen das Ergebnis der 3 Stufen.
