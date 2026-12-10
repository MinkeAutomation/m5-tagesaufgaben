Woche 2, Tag 4: Bereinigung der April-Bestellungen

Start: python clean_bestellungen.py
Zuerst: pip install -r requirements.txt (gemessen mit Python 3.13.12)

Liest data/raw/bestellungen_april_roh.csv (nur lesen) und schreibt data/clean/bestellungen_april_clean.csv mit 71 Zeilen.
SHA-256 der Rohdatei: 9f28d34cd16812d6f5e83eaf175929663413691b2ca1a5665e0fc9db7288b2cb
Die Rohdatei bestellungen_april_roh.csv liegt nicht in diesem öffentlichen Repo, weil sie die Spalte kunde_email enthält.
Sie liegt der Moodle-Abgabe bei: herunterladen, nach data/raw/bestellungen_april_roh.csv legen und mit der SHA-256 oben (auch in PRUEFSUMMEN.sha256) vergleichen.
Das Notebook Woche2_Tag4.ipynb sucht die Rohdatei neben sich selbst und kopiert sie in Zelle 41 nach data/raw/. Zum Ausführen des Notebooks liegt die Datei also neben dem Notebook, für das Skript allein in data/raw/.

Lauf 1: c07fcc37e185a64282aa9462191ca4bfd176df5ca06c82b951fe19d91ec98ce3
Lauf 2: c07fcc37e185a64282aa9462191ca4bfd176df5ca06c82b951fe19d91ec98ce3

Beide Läufe sind gleich (Von-Null-Test in einem neuen leeren Ordner, dazu 2 weitere Läufe in getrennten Ordnern).
Zusätzlich in einer frischen virtuellen Umgebung mit pip install -r requirements.txt gemessen: dieselbe Prüfsumme wie oben.
Alle Adressen in den Kursdaten sind erfunden (example.com, example.org, example.net).
