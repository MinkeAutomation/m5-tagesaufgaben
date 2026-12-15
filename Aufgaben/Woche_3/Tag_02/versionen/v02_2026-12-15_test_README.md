Woche 3, Tag 2: Der April-Abzug (ingest von einer API)

Start: Woche3_Tag2.ipynb mit Kernel-Neustart von oben nach unten ausführen. Die Übungs-API startet das Notebook selbst (nur auf diesem Rechner, 127.0.0.1, Port 8712 oder ein freier) und beendet sie am Ende wieder. Der Lauf dauert rund 40 Sekunden, denn jeder Abzug wartet 1 Mal 1 Sekunde auf die 429.
Gemessen mit Python 3.13.12, pandas 3.1.1, pyarrow 26.0.1 und requests 2.32.5. Zu installieren: pandas, pyarrow und requests.

Der Abzug holt die Bestellungen von der Übungs-API ab: 6 Anfragen (Seite 1 bis 5, bei Seite 4 einmal 429 mit Retry-After 1), 112 Datensätze eingesammelt, 1 Transport-Dublette entfernt (Bestellung 4050), 111 Zeilen und 7 Spalten im Roh-Artefakt artefakte/01_ingest.parquet, 4 Bestellungen ohne E-Mail-Adresse (4017, 4046, 4078 und 4103). Das Protokoll artefakte/01_ingest_protokoll.json hat 16 Felder.
SHA-256 der Übungsdaten api_bestand_april.csv: siehe PRUEFSUMMEN.sha256.

Nicht in diesem öffentlichen Repository: api_bestand_april.csv und artefakte/01_ingest.parquet (die Spalte kunde_email enthält E-Mail-Adressen). Beide liegen der Moodle-Abgabe bei. Das Protokoll und das Notebook enthalten keine Adresse. Der Ordner laufreste/ (verschobene Artefakte früherer Läufe) gehört ebenfalls nicht ins Repository.

Prüfsumme (sortierter Export des Roh-Artefakts: nach bestell_id sortiert, Zeilenende \n, UTF-8, preis_eur mit 2 Nachkommastellen):
Abzug 1: d865100b9c8e170698fc06c55d70416cbdc97ae19e4442aa0bd34cc7b1209ee0
Abzug 2: d865100b9c8e170698fc06c55d70416cbdc97ae19e4442aa0bd34cc7b1209ee0

Beide Abzüge sind gleich (jeder ab leerem Ordner artefakte/): die Prüfsumme des Exports und der Vergleich der vollen Tabellen ohne Rundung. Der Export schreibt eine erste Zeile mit der Art jeder Spalte, einen fehlenden Wert als <fehlt> (ein leerer Text ist davon verschieden) und sortiert nach allen Spalten. Gemessen im Notebook (12 Proben zur Prüfsumme): Ein fehlender Wert gegen einen leeren Text, eine Zahl gegen einen Text, 1 Cent beim Preis sowie Zeilenumbruch, Anführungszeichen und Leerzeichen im Text ändern die Prüfsumme. Grenzen: Preise, die auf denselben 2-stelligen Wert runden, bleiben ihr verborgen (der Vergleich ohne Rundung sieht sie), die Größe des Zahlentyps (int32 gegen int64) und die Reihenfolge von Zeilen und Spalten gehen nicht ein. Dass die API an einem anderen Tag dasselbe liefert, belegt das nicht.

Wenn der Abzug abbricht: Die Meldung nennt den Grund. Steht dort "Seite 4: 5 Versuche mit Status 429, Abbruch" (die Zahl der Seite kann eine andere sein), sperrt die API dauerhaft: nicht weiter anfragen, später neu starten. Steht dort "Vertrag verletzt", stimmt die Zeilenzahl nicht mit gesamt laut meta überein oder bestell_id ist nicht eindeutig: nichts putzen, zuerst die Ursache klären, dann neu starten. Das Schreiben des Roh-Artefakts steht im Code nach der Schleife und nach der Prüfung des Vertrags, ein Abbruch davor schreibt also kein Artefakt (aus der Reihenfolge im Code gelesen, nicht eigens als Probe gemessen). Ein neuer Abzug beginnt immer ab leerem Ordner artefakte/: Was dort liegt, wird nach laufreste/ verschoben, nie gelöscht. Belege sind die Proben im Notebook: Dauer-429 (Probe 7), Vertrag (Proben 2, 3 und 6).

Die Adressen der Kursdaten sind laut Kursmaterial erfunden. Gemessen ist, dass alle auf den reservierten Beispieldomains example.org und example.net liegen.
