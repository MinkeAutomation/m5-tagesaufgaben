# Changelog: m5-tagesaufgaben

> Alle abgegebenen Stände dieses Repositorys, der jüngste zuerst. Je Kurstag ein Eintrag mit Datum und Kennung, darunter nur die Abschnitte, die es an diesem Tag gibt. Welche Dateien zu welchem Stand gehören, steht in der [Versionsmatrix](docs/versionsmatrix.md).

## Namensschema

| Teil | Schreibweise | So sieht es aus |
|---|---|---|
| Kennung | `wNNtMM` (Woche NN, Tag MM) | `w01t01` |
| Überarbeitung | `wNNtMM.N` | `w01t01.1` |
| Wochenstand | `wNN` | `w01` |

Dieselbe Kennung steht in der Versionsmatrix, auf der Tagesseite `docs/wocheN/wNNtMM.html` und als Git-Tag. Der Wochenstand `wNN` ist der Git-Tag am Ende der Woche, an ihm hängt das Release mit den Abgabe-PDFs.

### Statuswerte

| Status | Bedeutung |
|---|---|
| ✅ Live | der geltende Stand |
| 🧪 In Test | in Arbeit, noch nicht abgegeben |
| 🗄️ Archiviert | abgelöst durch eine spätere Überarbeitung |
| 🚫 Verworfen | ausprobiert, nicht übernommen |

---

## Unveröffentlicht

Noch nichts.

## w02 (2026-12-11)

Wochenstand: Woche 2, Kurstage 07.12. bis 11.12.2026, Git-Tag `w02` auf dem Stand von `w02t05`.

### Neu
- Die Wochenseite `docs/woche2/index.html` verlinkt die 5 Abgabe-PDFs (`Woche2_Tag1_Abgabe.pdf` bis `Woche2_Tag5_Abgabe.pdf`) als Anhänge des Releases `w02` und nennt den Git-Tag `w02`.

Belege: [Wochenseite](docs/woche2/index.html).

## w02t05 (2026-12-11)

Status: ✅ Live, abgegeben am Fr 11.12.2026.

### Neu
- Der Umzug: 3 saubere CSV-Dateien (180 Bestellungen, 40 Kunden, 12 Produkte) ziehen in die SQLite-Datenbank `shop.db` mit 3 Tabellen, 3 Primärschlüsseln und 2 Fremdschlüsseln. Vorher-Belege (Zeilen, Schlüssel, Referenzen), PK-Probe mit der Bestellung 5001 und Fremdschlüssel-Probe mit `kunde_id` 999: beide werden abgewiesen, danach hat die Tabelle weiter 180 Zeilen.
- Kontrollen in SQL und pandas, jeweils gleich: Zeilen je Tabelle (40, 12, 180), 100 Bestellungen ab dem 15.04.2026, Summe der Mengen 441. Zusatz mit `JOIN`: Umsatz 40.325,10 € in 4 Kategorien; der leise Fehler des `JOIN` ist an 34 von 40 Kunden mit Bestellung gezeigt.
- Prüfsumme je Tabelle über den sortierten Export: 3 gleiche Werte in 4 Läufen und im ganzen Notebook in 2 frischen Ordnern, jede gleich der SHA-256 der Quelldatei. Die Datei `shop.db` ist zusätzlich gemessen und nicht als Beweis benutzt.
- 7 Testzeilen mit vorher notierter Wahrheit (4 abgewiesen, 3 angenommen; das Schema erzwingt keinen Wertebereich), Plan mit 11 Zeilen und 25 von 25 Belegen, 4 Copilot-Runden mit Prompt und Antwort im Wortlaut.
- `Aufgaben/Woche_2/Tag_05/` mit Notebook, `bestellungen_clean.csv`, `produkte_clean.csv`, `PRUEFSUMMEN.sha256` (3 Dateien) und README. `kunden_clean.csv` enthält Namen und `shop.db` enthält dieselben Namen: Beide liegen nicht im Repository, im Repository stehen ihre Prüfsummen und die Anleitung, wie man sie an ihren Platz legt. Die Kundentabelle wird im Notebook ohne die Spalte `name` gezeigt. `.gitignore` schließt beide sowie `von_null/` aus.
- Tagesseite mit Notebook-Abbildungen, Datenfluss-Plan und Reflexion.

### Geändert
- 2026-12-11, Anpassung an die geänderte Aufgabenstellung: Kontrolle 3 ist jetzt die Summe der Mengen (`SELECT SUM(menge) FROM bestellungen`, Gegenprobe `.sum()` in pandas, 441). Vorher war sie eine Summe mit `JOIN` und lautete „Gesamtumsatz in Euro, 40.325,10“. Der `JOIN` mit Umsatz je Kategorie bleibt als freiwilliger Zusatz. Protokollzeile vorher „Gesamtumsatz in Euro“, jetzt „Summe der Mengen“. Zeitangabe vorher 60 bis 90 Minuten, jetzt 45 bis 75 Minuten. Das ist der Stand des Tags `w02t05`.
- 2026-12-11, Plan: Zeile 7 prüft jetzt die Summe der Mengen, neu ist Zeile 11 für den Zusatz mit `JOIN`. Vorher 23 von 23 Belegen in den Zeilen 1 bis 10, jetzt 25 von 25 in den Zeilen 1 bis 11. Grund: Folge der Änderung an Kontrolle 3.
- 2026-12-11, Notebook: Der Verweis in der Notiz zu Schritt 2 („in Kontrolle 3 auf 2 Nachkommastellen gerundet“) zeigt jetzt auf den Zusatz mit `JOIN`, weil dort gerundet wird. Der Hinweis „Entwurf, der noch auf Freigabe wartet“ in der Checkliste ist entfernt, weil beide Reflexionen fertig sind.
- 2026-12-11, Notebook: Die leere Zelle „Eure Notiz“ über der ausgefüllten Reflexion ist entfernt, weil sie nur ein Platzhalter war. Alle Zellnummern ab der Reflexion verschieben sich dadurch um 1 (vorher 114 und 116, jetzt 113 und 115), der Verweis in der Checkliste ist angepasst.
- 2026-12-11, Nachbesserung nach Gegenprüfung Runde 1: Handrechnung der Mengensumme an 3 Bestellungen ergänzt, Umsatzausgaben mit Euro beschriftet. Grund: Die Summe 441 war nur gegen pandas geprüft, und Umsatzausgaben wie „Gesamt: 40325.1“ nannten keine Währung. Neu steht in Kontrolle 3 die Rechnung 2 + 3 + 1 = 6 Stück für die Bestellungen 5001 bis 5003, in SQL und in pandas ebenfalls 6, und die Ausgaben heißen jetzt „Umsatz in Euro“ und „Gesamt in Euro“. Zellnummern und Zahl der Zellen bleiben gleich, Tagesseite und 3 Bilder sind nachgezogen.
- Die Tagesseiten von Tag 1 bis Tag 4, die Wochenseite und die Modulseite verlinken Tag 5. Die Wochenseite zeigt den Plan von Tag 5.

Änderungen nach dem Push bekommen einen Überarbeitungs-Tag `w02t05.1`, `w02t05.2` und so weiter, dazu hier unter „Geändert“ eine datierte Zeile mit Was, Warum, altem Wert und Commit. Ein gepushter Tag wird nie verschoben, es gibt kein `amend` und kein `reset`.

Belege: [Notebook](Aufgaben/Woche_2/Tag_05/Woche2_Tag5.ipynb), [Tagesseite](docs/woche2/w02t05.html).

## w02t04 (2026-12-10)

Status: ✅ Live, abgegeben am Do 10.12.2026.

### Neu
- Vom Chaos zum Beweis: Aus dem Chaos-Notebook eines Kollegen (5 Fehlerquellen mit Fundstelle) wird das Skript `clean_bestellungen.py` mit 7 Regeln. 7 Befunde an der Rohdatei mit 80 Zeilen auf 2 Wegen nachgezählt (Summe 67), Euro je Befund, Plan mit 11 Zeilen, 24 von 24 Belegen eingetroffen. Der betroffene Umsatz je Befund ist an je 3 Zeilen von Hand nachgerechnet.
- Ergebnis: 80 Zeilen werden 71 (6 Kopien, 3 Zeilen vor dem April), der Umsatz beträgt 10.602,60 € statt 11.861,20 €. Die Prüfsumme der Ausgabe `c07fcc37e185a64282aa9462191ca4bfd176df5ca06c82b951fe19d91ec98ce3` ist gleich in 2 Läufen im frischen Ordner, in 2 getrennten Ordnern und in einer frischen virtuellen Umgebung mit `pip install -r requirements.txt`.
- 8 Testzeilen mit bekannter Wahrheit (5 Zeilen, 93,00 €, alle 8 Spalten verglichen, je 1 Änderung in 1 Spalte wird bemerkt) und 3 absichtlich eingebaute Fehlerarten, die alle gemeldet werden. Gegenrechnung gegen das Chaos-Notebook an festen Stichtagen: Seine Zelle mit `today()` trifft den April nur am 29.06.2026.
- 4 Copilot-Runden mit Prompt und Antwort im Wortlaut, jede Aussage mit Umfang und Ergebnis eingeordnet (den vorgeschlagenen Fehlerblock selbst ausgeführt, den März 2027 an allen 31 Tagen gemessen). Die Aussage „kein Tag liefert genau den April“ war falsch (1 von 336 Tagen).
- `Aufgaben/Woche_2/Tag_04/` mit Notebook, Skript, `requirements.txt`, README, `chaos_notebook.txt` und `PRUEFSUMMEN.sha256`. Die Rohdatei mit erfundenen E-Mail-Adressen liegt nicht im Repository, nur ihre Prüfsumme. Zum Ausführen des Notebooks liegt sie neben dem Notebook. `.gitignore` schließt sie sowie `data/clean/` und `von_null/` aus.
- Tagesseite mit Notebook-Abbildungen, Datenfluss-Plan und Reflexion.

### Geändert
- Der Rabatt wird mit `astype(float)` gewandelt statt mit `astype(int)`, in der Ausgabedatei steht `10.00`. Die Prüfsumme der Ausgabe war vorher `44b8afcc667c74a6da5b765b7732ae34d1c518982b5bd8c0a11f5b1d705862f9`.
- Typangaben an den 5 Funktionen des Skripts, die Ausgabe bleibt gleich.
- Nachbesserung nach der Gegenprüfung: Ablageort der Rohdatei, Umfang der Prüfaussagen, Handrechnungen, Dateigrößen als Ausgabe, Begründung zu `reset_index`, Einheiten im Plan, Zählweise 80 Zeilen und Beschreibung des Copilot-Kontexts.
- Notebook: Tabelle „Die 4 Prinzipien“, Sätze zu den Testzeilen, zu `kunde_email`, zu `pip install`, zur Geisterausgabe und zum Abbruch ohne neue Ergebnisdatei. README mit den neuen Prüfsummen.
- Die Tagesseiten von Tag 1 bis Tag 3, die Wochenseite und die Modulseite verlinken Tag 4. Die Wochenseite zeigt den Plan von Tag 4.

Belege: [Notebook](Aufgaben/Woche_2/Tag_04/Woche2_Tag4.ipynb), [Tagesseite](docs/woche2/w02t04.html).

## w02t03 (2026-12-09)

Status: ✅ Live, abgegeben am Mi 09.12.2026.

### Neu
- Die PII-Inventur: Ein Export mit 80 Zeilen und 13 Spalten für 64 Personen, 10 Spalten mit Personenbezug, davon 7 entfernt oder ersetzt. 7 Zahlen der Inventur nachgezählt, je 1 Zelle, dazu 3 Befunde mit Euro (5.142,80 €, 4.465,70 € und 7.083,30 €), Plan mit 9 Zeilen, 31 von 31 Belegen eingetroffen.
- Wiedererkennung: 23 von 23 Personen sind allein über Postleitzahl und Geburtsdatum eindeutig, je Zeile gezählt wären es nur 18. Das Datum ist ein Quasi-Identifikator: Tag und Ort allein machen 63 von 80 Zeilen eindeutig.
- PII-Register mit 13 Zeilen: 5 Spalten entfernt, die E-Mail-Adresse zu 64 stabilen IDs mit Test an 3 Zeilen mit bekannter Wahrheit, das Geburtsdatum zu 4 Altersgruppen, 51 Zeilen als `unbekannt` behalten statt gelöscht.
- Gegenrechnung: Ohne die Regeln kämen 29, 64 oder 23 Zeilen statt 80 heraus, mit 5.142,80 €, 9.918,00 € oder 4.436,70 € statt 12.226,10 €. Ergebnis `bestellungen_analyse.parquet` mit 80 Zeilen und 8 Spalten und Rück-Test, 0 PII-Spalten, Umsatz vorher gleich nachher.
- 4 Copilot-Runden mit Prompt und Antwort im Wortlaut, jede Aussage mit Ergebnis eingeordnet, je Runde mindestens 1 Vorschlag gestrichen. Die Datei gilt als pseudonymisiert, nicht als anonym: `datum` und `ort` machen 53 von 64 Personen allein erkennbar.
- Tagesseite mit Notebook-Abbildungen, Datenfluss-Plan und Reflexion; `Aufgaben/Woche_2/Tag_03/PRUEFSUMMEN.sha256` mit 3 Dateien. Die Dateigrößen (10.596, 2.130 und 6.288 Byte) und die Zählung der Spalten mit Personenbezug (10 von 13, davon 7 entfernt oder ersetzt) stehen als eigene Ausgabe im Notebook.

### Geändert
- Die Tagesseiten von Tag 1 und Tag 2, die Wochenseite und die Modulseite verlinken Tag 3. Die Wochenseite zeigt den Plan von Tag 3.

### Behoben
- Im Eintrag w02t02 ist der Satzanfang „Doppelte Kunden“ großgeschrieben.

Belege: [Notebook](Aufgaben/Woche_2/Tag_03/Woche2_Tag3.ipynb), [Tagesseite](docs/woche2/w02t03.html).

## w02t02 (2026-12-08)

Status: ✅ Live, abgegeben am Di 08.12.2026.

### Neu
- Der Drei-Tabellen-Report: `bestellungen_april.csv` (80 Zeilen, 5 Spalten), `kunden.csv` (31 Zeilen, 5 Spalten) und `produkte.csv` (12 Zeilen, 4 Spalten) zu 1 Umsatz-Report verbunden. 4 Befunde mit Euro nachgezählt, für beide Joins ein Vertrag mit erwarteter Zeilenzahl vor dem Code, Plan mit 9 Zeilen, 27 von 27 Belegen eingetroffen.
- Schlüssel `kunde_id` von Zahl zu `K` plus 4 Stellen umgebaut; nur in Text gewandelt hätte der Join 0 von 80 Treffern gehabt. Doppelte Kunden durch Umzug im Stamm (31 auf 28 Zeilen): je Kunde die jüngste Zeile, 3 ausgeschlossene Zeilen samt Grund in einer Ausschlusstabelle, Delta im Umsatz je Land 0,00 €.
- Join 1 mit `validate="m:1"` und `indicator=True`: 80 Zeilen, 74 Treffer und 6 Bestellungen ohne passenden Stammsatz (767,60 €), die als eigene Länderzeile bleiben. 8 unsaubere Produktschlüssel bereinigt (19 auf 12 Schreibweisen), Join 2 mit 80 Zeilen und 0 fehlenden Preisen.
- Report: Umsatz 11.520,20 € gleich dem Kontrollwert, aufgeteilt in 5 Kategorien und nach Land mit AT 1.946,45 €, DE 8.806,15 € und ohne Stammsatz 767,60 €. Phantom-Umsatz ohne die Regel für die Umzüge 1.548,50 € (89 statt 80 Zeilen, 13.068,70 €).
- 4 Copilot-Runden mit Prompt und Antwort im Wortlaut, jede Aussage mit Ergebnis eingeordnet. Ergebnis `bestellungen_april_ergebnis.parquet` mit Rück-Test.
- Tagesseite mit Notebook-Abbildungen, Datenfluss-Plan und Reflexion; `Aufgaben/Woche_2/Tag_02/PRUEFSUMMEN.sha256` mit 3 CSV-Dateien und Parquet.

### Geändert
- Tagesseite von Tag 1, Wochenseite und Modulseite verlinken Tag 2. Die Wochenseite zeigt den Plan von Tag 2.
- README: Zeile für Woche 2 Tag 2 und Aufbau; der Satz zu den erfundenen Kursdaten nennt jetzt auch die Namen.

Belege: [Notebook](Aufgaben/Woche_2/Tag_02/Woche2_Tag2.ipynb), [Tagesseite](docs/woche2/w02t02.html).

## w02t01 (2026-12-07)

Status: ✅ Live, abgegeben am Mo 07.12.2026.

### Neu
- Der schwere Fall: `bestellungen_q1_roh.csv` (218 Zeilen, 9 Spalten) mit 14 Befundklassen profiliert, 15 Zahlen selbst nachgezählt, nach Impact und Aufwand priorisiert. Der Plan mit 12 Zeilen und erwartetem Beleg stand vor dem Code, 26 von 26 Belegen sind eingetroffen.
- 8 Kopien entfernt (218 auf 210 Zeilen), Preis von Text zu Zahl, Datum mit 2 festen Formaten statt Raten, 8 Schreibweisen für 3 Länder, 2 Quick Wins.
- 4 Entscheidungen mit Regel, Grund, Verworfen und Delta: Nummer 3077 beide Zeilen behalten (249,00 € oder 747,00 €), 7 Stornos nur im Report herausgefiltert (1.482,20 €), Menge 0 (0,00 €) und Menge 180 (1.791,00 €) behalten und markiert.
- Q1-Zahl 39.594,50 € über 203 Zeilen, mit Stornos 41.076,70 €. Ergebnis `bestellungen_q1_clean.parquet` mit Rück-Test, Hinweis zu den personenbezogenen Daten in `kunde_email`.
- 3 Copilot-Runden mit Prompt und Antwort im Wortlaut, jede Aussage mit Ergebnis eingeordnet.
- Tagesseite mit Notebook-Abbildungen, Datenfluss-Plan und Reflexion; `Aufgaben/Woche_2/Tag_01/PRUEFSUMMEN.sha256` mit CSV und Parquet.
- Wochenseite für Woche 2 mit allen 5 Tagen (Tag 2 bis 5 ausgegraut) und flache Weiterleitung `docs/woche2.html`.

### Geändert
- Modulseite und README verlinken Woche 2. Das README nennt jetzt ausdrücklich, dass alle Adressen in den Kursdaten erfunden sind.

### Behoben
- LICENSE nennt als Beispiele die aktuellen Pfade `Aufgaben/Woche_1/Tag_01/kickoff_bestellungen.csv` und `Aufgaben/Woche_1/Tag_01/Woche1_Tag1_Einrichtung.ipynb` statt der alten Ordner von Tag 1; der Lizenztext selbst bleibt gleich.

Belege: [Notebook](Aufgaben/Woche_2/Tag_01/Woche2_Tag1.ipynb), [Tagesseite](docs/woche2/w02t01.html).

## w01t05 (2026-12-04)

Status: ✅ Live, abgegeben am Fr 04.12.2026.

### Neu
- Bereinigung: `bestellungen_maerz_roh.csv` (60 Zeilen, 7 Spalten) entlang von 5 Befunden bereinigt, je Befund Regel, Grund und Beleg. Die 5 Zahlen der Befundliste vorher selbst nachgezählt, 5 von 5 gleich.
- 7 Dubletten entfernt (60 auf 53 Zeilen), Datum mit 2 festen Formaten statt Raten, Preis von Text zu Zahl, 6 Schreibweisen auf `DE` und `AT`, 5 fehlende E-Mails behalten und begründet.
- 3 Copilot-Runden mit Prompt und Antwort im Wortlaut, jede Aussage mit Ergebnis eingeordnet. 2 Mal ungefragtes `str.strip()` gestrichen, 0 Werte betroffen.
- Vorher-Nachher: Umsatz 7.026,30 €, Zeitraum 02.03. bis 31.03.2026, `DE` 39 und `AT` 14 Zeilen. Ergebnis `bestellungen_clean.parquet` mit Rück-Test.
- Tagesseite mit Notebook-Abbildungen, Datenfluss-Plan und Reflexion; `Aufgaben/Woche_1/Tag_05/PRUEFSUMMEN.sha256` mit CSV und Parquet.

### Geändert
- Navigation von Tag 1 bis 4, Wochenseite und Modulseite verlinken Tag 5. Die Wochenseite verlinkt die 5 Abgabe-PDFs am Release w01 und zeigt den Plan von Tag 5.

Belege: [Notebook](Aufgaben/Woche_1/Tag_05/Woche1_Tag5.ipynb), [Tagesseite](docs/woche1/w01t05.html).

## w01t04 (2026-12-03)

Status: ✅ Live, abgegeben am Do 03.12.2026.

### Neu
- Profil-Bericht: `profiling_bestellungen.csv` (168 Zeilen, 8 Spalten) nach 5 Prüfpunkten untersucht, 9 Befunde mit Zahl und Grund. 2 Copilot-Runden mit Prompt und Antwort im Wortlaut, jede Aussage des Copilot mit Ergebnis eingeordnet, der Code an allen 168 Zeilen, Headset mit 20 Stück von Hand nachgezählt.
- Zusatz: Umsatz je Befund. Die Zeile mit Menge 250 trägt 4.975,00 € von 39.752,50 € (12,5 %).
- Tagesseite mit Notebook-Abbildungen, Datenfluss-Plan und Reflexion; `Aufgaben/Woche_1/Tag_04/PRUEFSUMMEN.sha256`.

### Geändert
- Navigation von Tag 1 bis 3, Wochenseite und Modulseite verlinken Tag 4. Die Wochenseite zeigt die Pläne aller 4 Tage als Bild.
- Tag 2 und 3: Kopfzeile und Inhaltsverzeichnis wie bei den übrigen Tagen, der Plan steht vor den Quellen.

### Behoben
- Einzelner Punkt in eigener Zeile unter Bildunterschriften.
- Druck: Notebook-Abbildungen in voller Satzbreite, keine fast leere Schlussseite bei Tag 2 und 3, kein getrenntes Wort „Status“ im Tabellenkopf.

Belege: [Notebook](Aufgaben/Woche_1/Tag_04/Woche1_Tag4.ipynb), [Tagesseite](docs/woche1/w01t04.html).

## w01t03 (2026-12-02)

Status: ✅ Live, abgegeben am Mi 02.12.2026.

### Neu
- Loop-Protokoll: `bestellungen_maerz.csv` in 3 Copilot-Runden geladen, PLZ-Falle behoben (15 von 60 Postleitzahlen ohne führende Null, danach 60 von 60 fünfstellig), Umsatz je Ort für 12 Orte mit Assert gegen den Kontrollwert 9.292,40 €.
- Tagesseite mit Loop-Protokoll, Notebook-Abbildungen, Datenfluss-Plan und Reflexion; `Aufgaben/Woche_1/Tag_03/PRUEFSUMMEN.sha256`.

### Geändert
- Navigation von Tag 1, Tag 2 und Wochenseite verlinkt Tag 3.

Belege: [Notebook](Aufgaben/Woche_1/Tag_03/Woche1_Tag3.ipynb), [Tagesseite](docs/woche1/w01t03.html).

## w01t02 (2026-12-01)

Status: ✅ Live, abgegeben am Di 01.12.2026.

### Neu
- Format-Dreikampf: 4 CSV-Fallen, 72 JSON-Positionen, 2 Parquet-Dateien, Rücklesen und Zusatz-Benchmark mit 100.000 Zeilen.
- Tagesdokumentation mit Notebook-Abbildungen, Datenfluss-Plan und Reflexion.

### Geändert
- Notebook, Daten und Ergebnisse je Tag unter `Aufgaben/Woche_N/Tag_MM/`, Pages unter `docs/wocheN/`; alte Pages-Adressen leiten weiter.

Belege: [Notebook](Aufgaben/Woche_1/Tag_02/Woche1_Tag2.ipynb), [Tagesseite](docs/woche1/w01t02.html).

## w01t01 (2026-11-30)

Status: ✅ Live, abgegeben am Mo 30.11.2026.

### Neu

- Notebook `Woche1_Tag1.ipynb`: Profil von `kickoff_bestellungen.csv` im Loop mit Copilot (Claude), 7 Prüfungen mit sichtbarer Ausgabe, 7 Auffälligkeiten, Reflexion.
- Einrichtung: `Woche1_Tag1_Einrichtung.ipynb` ausgeführt, dazu `requirements.txt` mit festen Versionen.
- Modulseite, Wochenseite Woche 1, Tagesseite W01T01 mit Druckansicht „Als PDF speichern“, Datenfluss-Plan W01T01.
- `LICENSE`, `Aufgaben/Woche_1/Tag_01/PRUEFSUMMEN.sha256`, Versionsmatrix mit Notebook-Spalten.

Belege: [Notebook](Aufgaben/Woche_1/Tag_01/Woche1_Tag1.ipynb), [Tagesseite W01T01](https://minkeautomation.github.io/m5-tagesaufgaben/woche1/w01t01.html)
