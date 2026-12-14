Woche 3, Tag 1: Eure erste Pipeline (ingest, clean, store)

Start: Woche3_Tag1.ipynb mit Kernel-Neustart von oben nach unten ausführen, oder im Terminal: python -X utf8 pipeline.py all
Gemessen mit Python 3.13.12, pandas 3.1.1, pyarrow 26.0.1 und SQLite 3.50.4. Zu installieren: pandas und pyarrow, sqlite3 steckt in Python.

Liest bestellungen_april_roh.csv (80 Zeilen, 8 Spalten) und schreibt artefakte/01_ingest.parquet (80 Zeilen), artefakte/02_clean.parquet (74 Zeilen, 6 doppelte Zeilen entfernt) und artefakte/shop.db (Tabelle bestellungen, 74 Zeilen).
SHA-256 der Rohdatei: siehe PRUEFSUMMEN.sha256.

Nicht in diesem öffentlichen Repository: bestellungen_april_roh.csv (die Spalte kunde_email enthält E-Mail-Adressen).
Sie liegt der Moodle-Abgabe bei. Herunterladen, neben pipeline.py legen und mit der SHA-256 in PRUEFSUMMEN.sha256 vergleichen.
Der Ordner artefakte/ gehört nicht ins Repository: Er entsteht bei jedem Lauf neu.
Nicht in diesem Repository: erkundung_april.ipynb, erkundung_export.py, erkundung_skript.py und der Ordner ergebnis/ (freiwilliger Zusatz, nur auf dem eigenen Rechner).

Prüfsummen (sortierter Export, Zeilenende \n, UTF-8, preis_eur mit 2 Nachkommastellen, datum als JJJJ-MM-TT):
bereinigte Daten Lauf 1: dc0d100864c56e4e1256cb28c5b76c61a37692d5c14dc673d91e2781857ecf00
bereinigte Daten Lauf 2: dc0d100864c56e4e1256cb28c5b76c61a37692d5c14dc673d91e2781857ecf00
Tabelle bestellungen Lauf 1: dc0d100864c56e4e1256cb28c5b76c61a37692d5c14dc673d91e2781857ecf00
Tabelle bestellungen Lauf 2: dc0d100864c56e4e1256cb28c5b76c61a37692d5c14dc673d91e2781857ecf00

Beide Läufe sind gleich (jeder ab leerem Ordner artefakte/): die Prüfsummen der Exporte, die preis_eur auf 2 Nachkommastellen runden, und der Vergleich der vollen Tabellen ohne Rundung.

Wenn ein Schritt abbricht: Nur den fehlenden Schritt und den abgebrochenen Schritt neu starten, nicht die ganze Kette von vorn. Fehlt zum Beispiel artefakte/02_clean.parquet, laufen nacheinander python -X utf8 pipeline.py clean und python -X utf8 pipeline.py store, ingest muss nicht noch einmal laufen. Beleg ist die Probe "ein Artefakt fehlt" im Notebook, Schritt 3.

Alle Adressen der Kursdaten sind erfunden.
