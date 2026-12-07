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
