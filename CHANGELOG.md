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

## w01t02 (2026-12-01)

Status: 🧪 In Test, fertig vorbereitet am Di 01.12.2026.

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
