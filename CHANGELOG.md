# Changelog: m5-tagesaufgaben

> Alle Stände dieses Repositorys ab W03T01, einschließlich Entwurf, Test und verworfenen Fassungen, der jüngste zuerst. Je Fassung 1 Eintrag mit Datum und Kennung, darunter die zugehörigen Änderungen. Die [Versionsmatrix](docs/versionsmatrix.md) beschreibt die veröffentlichten Abgaben; die Dateifassungen ab W03T01 stehen in der [Versionstabelle des Tages](Aufgaben/Woche_3/Tag_01/versionen/VERSIONEN.md).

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
| 📝 Entwurf | vorbereitet, noch nicht abgegeben |
| ✅ Live | der geltende Stand |
| 🧪 In Test | in Arbeit, noch nicht abgegeben |
| 🗄️ Archiviert | abgelöst durch eine spätere Überarbeitung |
| 🚫 Verworfen | ausprobiert, nicht übernommen |

---

## Unveröffentlicht

Die Einträge vor W03T01 führen nur Live-Stände.

## w03t01 (2026-12-14)

Status: ✅ Live, abgegeben am Mo 14.12.2026. Dieser Eintrag führt alle Stände v01 bis v08, der jüngste zuerst.

### Neu
- Eure erste Pipeline: `pipeline.py` mit 3 Schritten. `ingest` liest die Rohdatei (80 Zeilen), `clean` wendet 7 Regeln an (74 Zeilen, 6 doppelte entfernt, 11 `assert`), `store` schreibt die Tabelle `bestellungen` in `shop.db` (74 Zeilen). Jeder Schritt hinterlässt ein Artefakt und prüft vor dem Start, ob sein Eingangs-Artefakt da ist. Die Probe „ein Artefakt fehlt“ lässt `store` laut abbrechen, danach laufen nur `clean` und `store` neu. Derselbe Lauf im Terminal endet mit Exitcode 0.
- 8 Testzeilen mit vorher von Hand berechnetem Ergebnis (6 Zeilen mit 7 Spalten, 42 von 42 Werten und 7 von 7 Typen gleich) und 11 Proben mit absichtlichem Fehler, die alle mit der erwarteten Meldung abbrechen. Gemessene Grenze: Ein Text, der als Kategorie vorliegt, besteht die Textprüfung der Aufgabe.
- 2 Läufe ab leerem Ordner ergeben dieselbe Export-Prüfsumme für die bereinigten Daten und für die Tabelle, gleich den Werten vom 11.12.2026. Sie belegt einen gleichen Export, nicht gleiche Daten: Preise, die auf denselben 2-stelligen Wert runden, ergeben dieselbe Export-Prüfsumme (zum Beispiel 9,95 und 9,951), Preise, die auf verschiedene 2-stellige Werte runden (9,954 und 9,956), ergeben verschiedene. Ein Gegenbeleg zeigt das, ein Vergleich der vollen Tabellen ohne Rundung nennt die 2 Läufe in jedem Wert gleich.
- 3 Copilot-Runden mit Prompt und Antwort im Wortlaut. Aufgezählt sind 57 Aussagen der 3 Antworten, 54 davon gemessen (49 stimmen, 2 stimmen teilweise, 1 stimmt nicht, 2 hat der Copilot selbst als unsicher bezeichnet), 3 mit Grund nicht gemessen.
- Zusatz: Notebook als Skript exportiert, vom Copilot aufgeräumt, Ausgabe gleich dem Notebook (74 Zeilen, 9 gemessene Aussagen). Zusatz: Seite `pipeline-durchklicken.html` zu `pipeline.py` (25 Schritte): In der Fassung des Copilot waren 22 von 25 Sprechblasen genau, 3 und die Typanzeigen der Beispieltabellen sind von Hand berichtigt.
- Plan mit 12 Zeilen, 12 von 12 Belegen eingetroffen. `Aufgaben/Woche_3/Tag_01/` mit Notebook, `pipeline.py`, Durchklick-Seite, `README.md`, `PRUEFSUMMEN.sha256` und `versionen/`. `bestellungen_april_roh.csv` enthält E-Mail-Adressen und liegt nicht im Repository, im Repository stehen ihre Prüfsumme und der Weg, sie neben `pipeline.py` zu legen. `.gitignore` schließt sie sowie `artefakte/`, `ergebnis/` und `erkundung_*` aus.
- Tagesseite `docs/woche3/w03t01.html`, Wochenseite `docs/woche3/index.html`, Plan, 8 Notebook-Abbildungen und die Zeile in der Versionsmatrix.

### Geändert
- 2026-12-12: Die abgelösten Zwischenstände vom 11.12.2026 (v03 bis v05) nachträglich archiviert. Grund: Die bisherige Tabelle enthielt nur den Vorlauf und den aktuellen Entwurf, die früheren Zwischenstände fehlten.
- 2026-12-14: Pipeline, Notebook und Tages-README an die geänderte Aufgabenstellung angepasst (Stand v07): Name `pruefe_artefakt_vorhanden_fuer_schritt`, Startbefehl in `main()`, Regel 7 (Typen aller Spalten), 11 statt 6 `assert` in `clean`, Protokollzeile von `clean` mit Grund der Differenz („6 doppelte Zeilen entfernt“), jeder Schritt zuerst von Hand, Typentabelle vorher und nachher, Probe „ein Artefakt fehlt“ mit Wiederaufsetzen, 11 statt 8 Fehlerproben, Tabelle der 5 typischen Fehler und 3 Sätze „Wenn ein Schritt abbricht“ in der Tages-README. Alter Wert: Stand v02 mit 6 `assert` und 8 Fehlerproben. Grund: Die Aufgabenstellung wurde am 14.12.2026 geändert.
- 2026-12-14: Der eigene zusätzliche `assert` auf den Datumstyp aus v02 entfällt, weil die Aufgabe diese Prüfung jetzt selbst enthält. Probe 8 zeigt die Meldung der Aufgabe.
- 2026-12-14: Wurzel-README (Stand, Wochenübersicht, Aufbau, Zeile Woche 3 Tag 1 auf abgegeben, Hinweis zur Rohdatei) und Versionsmatrix für w03t01 nachgezogen. Grund: Sie nannten Woche 3 Tag 1 noch als in Arbeit.
- 2026-12-14, Nachbesserung nach der Gegenprüfung Runde 1 (2 mittlere, 3 niedrige Funde, Stand v08): Die Aussage zur Prüfsumme nennt ihre Reichweite (gleicher Export, nicht gleiche Daten), dazu ein Gegenbeleg und ein Vergleich der vollen Tabellen ohne Rundung. Die Bilanz der Copilot-Aussagen zählt zuerst alle Aussagen auf und danach die gemessenen, mit neuen Nachmessungen und nicht gemessenen Aussagen samt Grund. Die Abweichungstabelle ist vollständig (27 Zeilen), die Seite zum Durchklicken ist berichtigt (Typanzeigen, Datenbankansicht, Zeilenzahlen, 3 Sprechblasen), die Fassung des Copilot liegt archiviert vor. Das Notebook hat 164 statt 151 Zellen, `pipeline.py` blieb unverändert. Alter Wert: Stand v07 mit 38 gemessenen Aussagen (35 stimmen) und der Aussage „gleich“ ohne Rundungsgrenze. Grund: Die Prüfsumme des Exports rundet und belegt deshalb nur einen gleichen Export, und die Bilanz nannte „jede“ Aussage, obwohl einige nicht gemessen waren.
- 2026-12-14, Nachbesserung nach der Gegenprüfung Runde 2 (1 mittlerer, 1 niedriger Fund): 1 bedingte Vermutung fehlte in der Aufzählung der Copilot-Aussagen, der Rundungssatz war zu allgemein. Beides behoben in v08. Alter Wert: Aufzählung mit weniger Aussagen, Rundungssatz ohne Einschränkung auf Preise, die auf denselben 2-stelligen Wert runden.
- 2026-12-14, Nachbesserung nach der Gegenprüfung Runde 3 (1 niedriger Fund): Der Kommentar „bitgenau“ im Vergleich ohne Rundung war zu eng gefasst und heißt jetzt „exakt gleich, numerisch, nicht bitweise“. Behoben in v08, Ausgaben unverändert; Ergebnis der Runde: tragfähig.

### Stände
Jede Fassung hat 1 Zeile. Die Dateien der Fassungen v01 bis v07 liegen in `versionen/`, die Prüfsummen stehen in der [Versionstabelle](Aufgaben/Woche_3/Tag_01/versionen/VERSIONEN.md). Die Nummer der Dateifassung ist unabhängig vom Git-Tag `w03t01`.

| Kennung | Datum | Status | Was | Warum |
|---|---|---|---|---|
| v08 | 2026-12-14 | ✅ Live | Notebook mit 164 Zellen, Tages-README und Seite zum Durchklicken berichtigt, `pipeline.py` unverändert, siehe „Geändert“ vom 14.12.2026 (Nachbesserung) | Die Prüfsumme des Exports belegt nur einen gleichen Export, die Bilanz der Copilot-Aussagen war nicht vollständig, die Abweichungstabelle und die Seite zum Durchklicken hatten Lücken. Aktueller Stand, vollständig neu ausgeführt. |
| v07 | 2026-12-14 | 🗄️ Archiviert | Pipeline, Notebook mit 151 Zellen, Tages-README und neu `pipeline-durchklicken.html`, siehe „Geändert“ vom 14.12.2026 | Die Aufgabenstellung wurde am 14.12.2026 geändert und verlangt Typprüfungen, Handschritte und Wiederaufsetzen. Aktueller Stand, vollständig neu ausgeführt. Durch v08 abgelöst, die Dateien liegen als v07 in `versionen/`. |
| v06 | 2026-12-14 | 🗄️ Archiviert | Bytegleiche Archivkopie des Stands v02: Pipeline mit `brauche`, 6 Regeln, 6 `assert`, Notebook mit 104 Zellen und 8 Fehlerproben | Abgelöst durch v07. |
| v05 | 2026-12-11 | 📝 Entwurf | Frühere README an der Repo-Wurzel mit flacher Tagesliste, ohne Tages-Startanleitung | Durch die Wochenübersicht mit Aufklappbereichen ersetzt. |
| v04 | 2026-12-11 | 🚫 Verworfen | Korrigierter Notebook-Textstand des Zwischenpakets, frühere Ausgaben und Zellmetadaten erhalten, LF | Der vollständige Neulauf brach ab, danach durch v02 ersetzt. Kein neuer Laufnachweis. |
| v03 | 2026-12-11 | 🚫 Verworfen | Zwischenpaket mit Datumstyp-`assert`, ungenauen Erläuterungen in 2 Zellen und unvollständiger Bilanz | Durch die Textkorrektur ersetzt, kein freigegebener Endstand. |
| v02 | 2026-12-11 | 📝 Entwurf | In `clean` 1 zusätzlicher `assert` auf `datetime64` direkt nach `notna().all()`: 6 statt 5 `assert`, 8 statt 7 Fehlerproben. Abgelöste Fassungen liegen ab hier in `versionen/`, die README zeigt die Wochen aufklappbar | Reine Textwerte bestehen die Prüfung auf fehlende Werte, nicht aber die auf den Datumstyp. Durch v07 abgelöst. |
| v01 | 2026-12-11 | 📝 Entwurf | Erster Vorlauf mit `ingest`, `bereinige`, `clean` und `store`, ausgeführtem Notebook, 5 `assert` in `clean` und 7 Fehlerproben. Die Regeln stehen als `bereinige(df)` aus `clean()` herausgelöst | Die Regeln lassen sich an 8 erfundenen Testzeilen direkt prüfen. Durch v02 abgelöst. |

Änderungen nach dem Push bekommen einen Überarbeitungs-Tag `w03t01.1`, `w03t01.2` und so weiter, dazu hier unter „Geändert“ eine datierte Zeile mit Was, Warum, altem Wert und Commit. Ein gepushter Tag wird nie verschoben, es gibt kein `amend` und kein `reset`.

Belege: [Versionen mit SHA256](Aufgaben/Woche_3/Tag_01/versionen/VERSIONEN.md), [Notebook](Aufgaben/Woche_3/Tag_01/Woche3_Tag1.ipynb), [Pipeline](Aufgaben/Woche_3/Tag_01/pipeline.py), [Tagesseite](docs/woche3/w03t01.html).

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
