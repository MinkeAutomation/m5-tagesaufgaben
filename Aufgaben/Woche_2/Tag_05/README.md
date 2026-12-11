Woche 2, Tag 5: Der Umzug (3 Tabellen in shop.db)

Start: Woche2_Tag5.ipynb mit Kernel-Neustart von oben nach unten ausführen.
Gemessen mit Python 3.13.12, pandas 3.1.1 und SQLite 3.50.4. Zu installieren gibt es nichts, sqlite3 steckt in Python.

Liest bestellungen_clean.csv, kunden_clean.csv und produkte_clean.csv (nur lesen) und baut shop.db mit 3 Tabellen neu: kunden (40 Zeilen), produkte (12 Zeilen), bestellungen (180 Zeilen).
SHA-256 der 3 Quelldateien: siehe PRUEFSUMMEN.sha256.

Nicht in diesem öffentlichen Repository: kunden_clean.csv (die Spalte name enthält Namen) und shop.db (sie enthält dieselben Namen).
Beide liegen der Moodle-Abgabe bei. Herunterladen, neben das Notebook legen und kunden_clean.csv mit der SHA-256 in PRUEFSUMMEN.sha256 vergleichen.
shop.db muss nicht eingespielt werden: Das Notebook baut sie bei jedem Lauf neu, ihr Inhalt ist durch die Prüfsummen der Tabellen-Exporte unten belegt.

Prüfsummen der Tabellen-Exporte (SELECT * ORDER BY Primärschlüssel, Zeilenende \n, UTF-8, preis_eur mit 2 Nachkommastellen):
kunden Lauf 1: 8d7a18d50188d65d2cd07f0ad8c481d94125a063f9b30c68bcf67fbebb42da50
kunden Lauf 2: 8d7a18d50188d65d2cd07f0ad8c481d94125a063f9b30c68bcf67fbebb42da50
produkte Lauf 1: 790a5b1ef8fb6428d2a42978095f1aa190ce0dd913e77051c3d7c5e2ba9ca944
produkte Lauf 2: 790a5b1ef8fb6428d2a42978095f1aa190ce0dd913e77051c3d7c5e2ba9ca944
bestellungen Lauf 1: b8868cdbbbb1c5ff396909836e0ec636e2e42d672d9af3c85985f21fdfeed9a8
bestellungen Lauf 2: b8868cdbbbb1c5ff396909836e0ec636e2e42d672d9af3c85985f21fdfeed9a8

Alle Läufe sind gleich (Lauf 2 im frischen Ordner ohne PK-Probe, dazu 2 weitere Läufe in getrennten frischen Ordnern).
Jede Prüfsumme eines Exports ist zugleich die SHA-256 der Quelldatei derselben Tabelle: Der Weg über die Datenbank hat nichts verändert.
Alle Kundendaten dieser Aufgabe sind erfunden.
