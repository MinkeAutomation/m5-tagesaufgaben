Status v06 vom 22.12.2026: Test, Nachbesserung nach der Abgabe (Abgabe war v05): in Zelle 125 ist die Messung in Zeile 19 genauer gefasst. Das Notebook ist am 22.12.2026 mit neuem Kernel vollständig ausgeführt (Execute und Coalesce je Exitcode 0), die gespeicherten Ausgaben stammen aus diesem Lauf. In v04 bis v06 sind nur Textzellen geändert, Code und Ausgaben sind gleich v03. Zellnummern zählen alle Zellen ab 1.

# Woche 4, Tag 2: Der Härtetest

Grundlage ist das Kursmaterial im Stand 743f659.

## Start

`Woche4_Tag2.ipynb` mit Kernel-Neustart von oben nach unten ausführen, in JupyterLab oder mit 2 Aufrufen von `jupyter nbconvert` (erst `--execute --inplace`, dann `--coalesce-streams --inplace`). Zu installieren sind pandas, pyarrow, requests und JupyterLab (`requirements.txt` im Hauptordner des Repositorys). Gemessen mit Python 3.13.12, pandas 3.1.1, pyarrow 26.0.1 und requests 2.32.5 unter Windows. Ein ganzer Lauf dauert rund 6 Minuten, die längste Zelle ist 106 mit ihren 8 Proben.

Die Zelle 73 (vorbereitete Stufe 3) wird nicht ausgeführt. `nbconvert` überspringt sie, weil sie das Schild `skip-execution` trägt. JupyterLab beachtet das Schild nicht: Wer dort alle Zellen startet, führt sie mit aus, dann prüft der Härtetest in Zelle 100 die vorbereitete Fassung. Für denselben Ablauf Zelle 73 dort überspringen.

## Die Schritte

| Schritt | Zellen | Ergebnis |
|---|---|---|
| 1 Schaden des naiven Ingests | 13 bis 27 | 49 von 120 Bestellungen, Exit-Code 0 |
| 2 Zeitlimit und enges try/except | 28 bis 41 | Abbruch mit Exit-Code 1 statt stillem Verlust |
| 3 Wiederholen mit wachsender Wartezeit | 42 bis 54 | 14-mal abgerufen (6 davon Wiederholungen), alle 120 Zeilen kommen an, dann Abbruch an `'abc'` |
| 4 Quarantäne und Report, mit Prompt-Werkstatt | 55 bis 83 | 114 übernommen, 6 in Quarantäne, zusammen 120, Exit-Code 0, Umsatz 51.960,70 Euro |
| Auffällige Bestellung | 84 bis 94 | eigene Antworten und Vergleich mit dem Copilot |
| 5 Härtetest und Prüfrezept | 95 bis 122 | 1 Aufruf, Exit-Code 2; der naive Ingest meldet 0 Bestellungen mit Exit-Code 0; Rezept 5 von 5 gegen 2 von 5 |
| Selbsttest | 123 und 124 | schriftlich beantwortet |

**Befund aus dem Härtetest:** Die erste Fassung, die 114 plus 6 erreichte, brach bei HTTP 401 richtig mit Exit-Code 2 ab, leerte dabei aber beide Dateien und druckte einen Report mit „Wiederholungen: -7“ (Zellen 100 bis 102). Sie stammt aus dem 2. Gespräch mit dem Copilot. Im 1. Gespräch hatte er vorher angekündigt, dass die Dateien liegen bleiben, ausdrücklich nur für seine eigene Fassung, nicht für diese (Zelle 96). Die abgegebene `ingest_robust.py` ist die korrigierte Fassung: Sie schreibt zuerst in Hilfsdateien, prüft die Rechnung und ersetzt dann die echten Dateien (Zellen 104 bis 106).

**Proben an Kopien (Zelle 106):** Bei Schreibfehler, nicht aufgehender Rechnung und geöffneter Ergebnisdatei bleiben beide Dateien unverändert, keine Hilfsdatei bleibt liegen. Lässt sich eine Hilfsdatei nicht entfernen, bleibt sie liegen und wird gemeldet, die andere wird trotzdem entfernt. Offen bleibt das kurze Fenster zwischen den 2 Ersetzungen: Ist die Quarantäne-Datei geöffnet oder bricht der Lauf dazwischen ab, passt die neue Ergebnisdatei nicht zur alten Quarantäne-Datei. Wird der Prozess hart beendet, bleiben Hilfsdateien ohne Meldung liegen, die echten Dateien sind dann unverändert, solange noch nichts ersetzt war. Die Proben mit geöffneter Datei gelten für Windows.

## Durchklick-Seite

`ingest-durchklicken.html` zeigt die abgegebene `ingest_robust.py` in 30 Schritten, einmal mit wackliger und einmal mit kaputter Quelle. Die Seite läuft ohne Netz. Gemessen außerhalb des Notebooks bei 375, 768 und 1280 Pixel Breite: 0 Netzabrufe, 0 Meldungen in der Konsole, kein seitliches Überlaufen, der angezeigte Code ist gleich der Datei. Die Bestellzeilen auf der Seite sind erfunden.

## Ergänzungen im Notebook

Zellen, die nicht zum Kursmaterial gehören, tragen den Vermerk „Ergänzung (nicht Teil der Kursvorlage)“ und das Schild `ergaenzung`: die Umgebung mit Versionen, die Läufe des Copilot, die Messungen dazwischen, der Befund aus dem Härtetest mit der Korrektur und den Proben an Kopien, die Prüfung aufgeführter Aussagen des Copilot, die Suche nach Adressen und die Schlusszelle. Unverändert übernommene Zellen des Copilot tragen das Schild `eigener-versuch`, ergänzte Zellen `ergaenzung`.

## Was die Belege sagen und was nicht

Die Zahlen gelten für diese Übungsquelle, diese Maschine und diese Versionen. Die Dauer eines Laufs schwankt. Die Zelle 125 führt Aussagen des Copilot mit ihrer Prüfung auf. Bilanz der aufgeführten Aussagen: 152, davon 128 gemessen und richtig, 15 gemessen und falsch, 9 nicht gemessen. Die Liste ist eine mit Ergebnis eingeordnete Auswahl ohne Anspruch auf Vollständigkeit. Dass die abgegebene Fassung bei HTTP 401 die Dateien nicht anfasst, ist gemessen (Zelle 106). Die Proben an Kopien gelten nur für die dort eingebauten Fehler; ein Stromausfall oder ein voller Datenträger ist nicht nachgestellt, der Schreibfehler ist simuliert.

## Wenn ein Schritt abbricht

Meldet eine Zelle `No module named 'flaky_quelle'`, ist die Zelle „Die Übungs-Quelle“ (Zelle 9) nicht gelaufen. Meldet eine Zelle `can't open file ... ingest_robust.py`, fehlt davor die Zelle mit `%%writefile ingest_robust.py`. Läufe mit einem Exit-Code ungleich 0 sind in den Schritten 2, 3 und 5 gewollt, sie sind die Belege. In Schritt 4 enden die Läufe der Fassungen 1 und 2 mit Exit-Code 1, das sind die Zwischenstände der Prompt-Werkstatt (Zellen 59 und 65).

## KI-Einsatz

Der Copilot dieser Abgabe war Claude (Modell `claude-sonnet-5-5`), die 28 Runden stehen wörtlich in `copilot-gespraech.md`. Mit Hilfe der KI entstanden sind auch die 3 Fassungen des Prompts in Schritt 4 (Entwürfe eines getrennten Gesprächs), die Notizen und Ergänzungen im Notebook, diese README und die Durchklick-Seite. Die Frage an den Copilot in Zelle 91 hat die KI aus den notierten Antworten formuliert. Die Antworten zur auffälligen Bestellung und zum Selbsttest sind selbst und schriftlich gegeben.

## Daten

Die Bestellungen stammen aus der Übungsquelle des Kursmaterials und sind erfunden. `quarantaene.csv` hat 6 Zeilen mit den Feldern Seite, bestell_id, Grund und Rohdaten; die Rohdaten enthalten nur bestell_id, datum, land, produkt, menge und preis_eur (Zelle 82). Die Suche in Zelle 127 nach E-Mail-Adressen, Straßenwörtern und Namensfeldern hat in 120 Werten 0 Treffer (Positivprobe: 2 Treffer für Adresse und Straßenwort). `flaky_quelle.py`, `ingest_naiv.py`, `pruefrezept.py` und `bestellungen_ingest.parquet` entstehen beim Lauf und liegen nicht im Repository. `PRUEFSUMMEN.sha256` führt die SHA256 von `bestellungen_ingest.parquet` und `quarantaene.csv`, Zelle 129 vergleicht sie (gemessen mit pyarrow 26.0.1).

## Abweichungen vom Kursmaterial

Sie stehen in der Zelle „Abweichungen vom Kursmaterial“ (Zelle 130): Ordnername `Aufgaben/Woche_4/Tag_02` statt `tag-17`, öffentliches statt privates Repository, Report als Ausgabe im Notebook, Exit-Code aus `starte()`, Copilot als aufgerufener Lauf, Prompt-Entwürfe, Reihenfolge der Stufen, nicht ausgeführte vorbereitete Stufe 3, Korrektur nach dem Härtetest mit sicherem Schreiben, Report ohne Umsatz, gekennzeichnete Zusätze.

## Offen

Die 2 Ersetzungen der Dateien laufen nacheinander (siehe oben). Ein leerer Text als bestell_id bliebe in der Quarantäne leer statt „(fehlt)“; in den Übungsdaten kommt das nicht vor. Auffällige Bestellungen markiert das Skript nicht.
