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
