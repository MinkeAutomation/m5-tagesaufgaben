# Bestell-Pipeline (Tagesexporte des Shops)

Liest die Tagesexporte aus `daten/`, bereinigt sie und schreibt nach `ausgabe/`:
die bereinigten Bestellungen (CSV und Parquet) und den Umsatz je Land.

Die 3 Tagesexporte sind erfundene Bestellungen. Sie tragen je Zeile eine Kundennummer (`kunde_id`), aber keine Namen und keine Adressen.

## Wie starte ich das?

1. Pakete installieren: `pip install -r requirements.txt` (pandas und pyarrow in den Versionen dieser Datei).
2. Die 3 Tagesexporte `bestellungen_2026-03-16.csv`, `bestellungen_2026-03-17.csv` und `bestellungen_2026-03-18.csv` müssen im Ordner `daten/` neben `run_pipeline.py` liegen.
3. Der Key `SHOP_API_KEY` wird nur für den abgeschalteten API-Abruf gebraucht. Wenn nötig, steht er in der Umgebung und nie im Code; ohne ihn läuft die Pipeline trotzdem.
4. Start im Projektordner: `python run_pipeline.py`

Ein Lauf ist gelungen, wenn am Ende die Prüfsumme von `ausgabe/bestellungen_clean.csv` im Protokoll steht.
Prüfsumme des abgenommenen Stands (die ersten 8 Zeichen): `d0cc29e1` unter Windows (Zeilenende CRLF), `3eb5f108` mit Zeilenende LF; gemessen mit pandas 3.1.1 und pyarrow 26.0.1.

## Was tun, wenn's klemmt?

| Symptom | Ursache | Abhilfe |
|---|---|---|
| `FileNotFoundError: [Errno 2] No such file or directory: 'daten\\bestellungen_2026-03-17.csv'` (der Dateiname nennt die fehlende Datei; auf macOS und Linux steht `daten/` statt `daten\\`) | Ein Tagesexport fehlt in `daten/` (gelesen in `ingest.py:13`, die Liste der Exporte steht in `config.py:6`) | Export beim Shop anfordern, in `daten/` ablegen, neu starten |
| `ImportError: Unable to find a usable engine; tried using: 'pyarrow', 'fastparquet'.` (vor dem Fehler hat der Lauf schon `ausgabe/bestellungen_clean.csv` geschrieben, aber keine Parquet-Datei, und die Prüfsumme steht nicht im Protokoll) | pyarrow ist nicht installiert (Fehlerstelle `store.py:16`, dort wird die Parquet-Datei geschrieben) | `pip install -r requirements.txt`, neu starten |
| `AttributeError: Can only use .str accessor with string values, not floating.` | Die Preise aller 3 Exporte stehen mit Punkt statt Komma, pandas liest die Spalte dann als Zahl, und `.str` gibt es nur für Text (Fehlerstelle `clean.py:7`) | Export mit Dezimalkomma anfordern; die Regel `repariere_preis` in `clean.py` nicht ändern, ohne die Prüfsumme neu abzunehmen |
| Kein Fehler, aber das Protokoll zeigt zu wenig Umsatz (mit dem Export von Tag 1 gemessen: `Umsatz brutto gesamt: 7808.04` statt `11341.58`, beides in Euro), die Prüfsumme am Ende ist nicht `d0cc29e1` (Windows) oder `3eb5f108` (Zeilenende LF), und in `ausgabe/bestellungen_clean.csv` fehlt der Preis in 42 Zeilen | Nur 1 Export hat Preise mit Punkt statt Komma, die anderen beiden haben Dezimalkomma; die Zahlen des einen Exports werden erst in `clean.py:7` bei `.str.replace` leer, weil diese Methode nur für Text gilt und die Spalte aus Text und Zahlen besteht, sobald die Tagesexporte zusammengehängt sind (`ingest.py:16`; mit dem Export von Tag 1 gemessen: 44 Zeilen ohne Preis, nach dem Entfernen der Dubletten 42) | Export mit Dezimalkomma anfordern, neu starten |
| Kein Fehler, aber die Prüfsumme am Ende des Protokolls ist nicht `d0cc29e1` (Windows) oder `3eb5f108` (Zeilenende LF), der Umsatz brutto ist aber `11341.58` Euro | Eine Regel oder ein Parameter wurde geändert (zum Beispiel `MWST_SATZ` in `config.py:17`, verwendet in `clean.py:20` und `clean.py:36`) | Änderung zurücknehmen oder bewusst neu abnehmen; die Datei `ausgabe/bestellungen_clean.csv` mit der letzten abgenommenen Fassung zeilenweise vergleichen |

Die Zeilennummern in der Spalte Ursache gelten für den abgenommenen Stand der Dateien (Prüfsumme oben); wer eine Datei ändert, liest sie neu nach.

## Secrets

Stand ein Key einmal im Code oder im Repository, gilt er als veröffentlicht und verbrannt: Er wird sofort beim Anbieter getauscht, Löschen genügt nicht. Wer den Key tauscht, ist der Verantwortliche für die Pipeline; der neue Key kommt nur in die Umgebung (`SHOP_API_KEY`), nie in eine Datei im Repository.
