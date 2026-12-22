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

## w04t02 (2026-12-22)

Repo-Status: abgegeben. Abgegebene Dateifassung: v05. Aktuelle Dateifassung: v06, Test wie in VERSIONEN.md. Zellnummern in den Einträgen gelten für diese Fassung.

### Neu

- Der Härtetest: Schaden des naiven Ingests gemessen (49 von 120 Bestellungen, Exit-Code 0, 71 fehlen ohne Meldung); robuster Ingest mit Zeitlimit von 2 Sekunden, höchstens 3 Wiederholungen mit wachsender Wartezeit, sofortigem Abbruch bei 4xx außer 429, Quarantäne mit Grund und Rohdaten und Report (14 Aufrufe, 6 Wiederholungen, 114 plus 6 ergibt 120, Exit-Code 0, Umsatz 51.960,70 Euro).
- Härtetest mit kaputter Quelle: Abbruch nach 1 Aufruf mit Exit-Code 2, beide Ergebnisdateien bytegleich; der naive Ingest meldet 0 Bestellungen mit Exit-Code 0. Prüfrezept: 5 von 5 (robust) gegen 2 von 5 (naiv) Prüfungen in Ordnung.
- Auffällige Bestellung mit 250 Stück (62,07 Prozent vom Umsatz) benannt; sie bleibt übernommen, das Skript markiert sie nicht.
- Copilot: 152 aufgeführte Aussagen: 128 gemessen und richtig, 15 gemessen und falsch, 9 nicht gemessen. Die Liste ist eine mit Ergebnis eingeordnete Auswahl ohne Anspruch auf Vollständigkeit; eine unabhängige Gegenzählung hat nicht stattgefunden.
- Tagesseite, Wochenseite Woche 4 und Modulseite ergänzt, Plan, 5 Abbildungen der gespeicherten Ausgaben, Durchklick-Kopie, README und Versionsmatrix ergänzt.

### Geändert

- 2026-12-22, Nachbesserung nach Abgabe (Überarbeitung `w04t02.1`, Stand v06): In der Aussagen-Tabelle (Zelle 125, Zeile 19) und auf der Tagesseite stand als Messung „8 Zahlen je Seite und ihre Summe“; richtig ist 1 Anzahl je Seite, insgesamt 8 Seitenwerte und ihre Summe. Nur Text, Code und Ausgaben unverändert, kein neuer Lauf. Die Seite von Tag 1 führt jetzt mit Verweis und Knopf zu Tag 2.
- 2026-12-22, Nachbesserung v05 nach Prüfung Runde 6: nur Texte geändert (Selbsttest-Antwort 3 in Zelle 124 berichtigt, Handzählung der Mengen in Zelle 93, Zeilen der Aussagen-Tabelle in Zelle 125: 152 aufgeführte Aussagen: 128 gemessen und richtig, 15 gemessen und falsch, 9 nicht gemessen); Code und Ausgaben des Notebooks sind gleich v03.
- 2026-12-22, Nachbesserung v04 nach Prüfung Runde 5: nur Texte geändert (auffällige Bestellung, Selbsttest, Einheit und Gegenrechnung, Bezeichnung der Aussagen-Liste, Angaben zum Copilot, finally-Block, Zellverweise, Prüfsummen je Tag); Code und Ausgaben des Notebooks sind gleich v03.
- 22.12.2026, Prüfung Runde 4: vor dem Lesen abgebrochen, weil die Angabe zum geprüften Stand fehlte; keine Änderung.
- 22.12.2026, Nachtrag nach Prüfung Runde 3: In `versionen/VERSIONEN.md` stehen die Summen der aufgeführten Aussagen jetzt ausgeschrieben; alle anderen Dateien des Tagesordners sind unverändert.
- 22.12.2026, Nachbesserung v03 nach Prüfung Runde 2: Aufräumen der Hilfsdateien mit 8. Probe in Zelle 106, Zählregel der Aussagen-Liste als Auswahl gefasst (damals 152 aufgeführt: 130 gemessen und richtig, 14 gemessen und falsch, 8 nicht gemessen), beide .tmp-Namen in .gitignore.
- 22.12.2026, Nachbesserung v02 nach Prüfung Runde 1: Schreiben über Hilfsdateien, Vorhersage des Copilot auf seine eigene Fassung eingegrenzt, Aufstellung der Aussagen neu aufgebaut (damals 145 aufgeführt), 2 Zellen neu als Ergänzung gekennzeichnet, freigegebene Reflexion eingesetzt.

### Behoben

- Die erste Fassung mit 114 plus 6 leerte bei HTTP 401 beide Ergebnisdateien und druckte „Wiederholungen: -7“; mit dem Copilot korrigiert (der alte finally-Block, der auch nach einem Abbruch Dateien und Report schrieb, ist weg; finally räumt jetzt nur noch Hilfsdateien auf; Dateien und Report entstehen erst nach allen Seiten), nachgemessen mit bytegleichen Dateien.
- Die Fassung danach schrieb noch direkt in die echten Dateien, ein Schreibfehler oder eine nicht aufgehende Rechnung traf damit die Dateien des letzten guten Laufs. Jetzt erst Hilfsdateien, Prüfung der Rechnung, dann Ersetzen.
- Scheiterte das Entfernen der 1. Hilfsdatei, blieb die 2. unbemerkt liegen; jetzt wird jede einzeln entfernt und ein Fehlschlag mit Datei und Grund gemeldet. 8 Proben an Kopien in Zelle 106 wie erwartet.

### Bricht Bisheriges

- Nichts.

Belege: gespeicherte Ausgaben des Notebooks vom 22.12.2026, Prüfsummen in `Aufgaben/Woche_4/Tag_02/PRUEFSUMMEN.sha256`. Offen bleibt das kurze Fenster zwischen den 2 Ersetzungen: Scheitert die 2. Ersetzung oder bricht der Lauf dazwischen ab, passt die neue Ergebnisdatei nicht zur alten Quarantäne-Datei. Ein hart beendeter Prozess lässt .tmp-Dateien liegen.

### Dateifassungen

| Fassung | Datum | Status | Änderung und Grund | Notebook |
|---|---|---|---|---|
| v06 | 2026-12-22 | 🧪 Test | Nur Text in Zelle 125 (Messung in Zeile 19 genauer gefasst) und die README; Code und Ausgaben gleich v03. | [v06](Aufgaben/Woche_4/Tag_02/versionen/v06_2026-12-22_test_Woche4_Tag2.ipynb) |
| v05 | 2026-12-22 | 🗄️ Archiviert | Nur Text in den Zellen 93, 124 und 125 (Handzählung, Berichtigung zu Antwort 3, Zeilen der Aussagen-Tabelle) und die README; Code und Ausgaben gleich v03. | [v05](Aufgaben/Woche_4/Tag_02/versionen/v05_2026-12-22_test_Woche4_Tag2.ipynb) |
| v04 | 2026-12-22 | 🚫 Verworfen | Nur Text in den Zellen 8, 83, 89, 93, 124, 125 und 130 (Einordnungen, Einheit, Gegenrechnung, Angabe zum Copilot), die README und die Kopfzeile des Gesprächsdokuments; Code und Ausgaben gleich v03. | [v04](Aufgaben/Woche_4/Tag_02/versionen/v04_2026-12-22_test_Woche4_Tag2.ipynb) |
| v03 | 2026-12-22 | 🚫 Verworfen | Jede Hilfsdatei wird einzeln entfernt und ein Fehlschlag gemeldet (8. Probe in Zelle 106), Aussagen als eingeordnete Auswahl ohne Anspruch auf Vollständigkeit, Durchklick-Seite mit 30 Schritten. | [v03](Aufgaben/Woche_4/Tag_02/versionen/v03_2026-12-22_test_Woche4_Tag2.ipynb) |
| v02 | 2026-12-22 | 🚫 Verworfen | Schreiben über Hilfsdateien mit Prüfung der Rechnung und Ersetzen, Proben an Kopien, Aussagen-Prüfung neu aufgebaut, 2 Zellen neu als Ergänzung gekennzeichnet, freigegebene Reflexion eingesetzt, Durchklick-Seite mit 30 Schritten. | [v02](Aufgaben/Woche_4/Tag_02/versionen/v02_2026-12-22_test_Woche4_Tag2.ipynb) |
| v01 | 2026-12-22 | 🚫 Verworfen | Erste vollständige Fassung: alle 94 Zellen des Kursmaterials, die Zellen des Copilot, gekennzeichnete Ergänzungen, Korrektur nach dem Härtetest, Reflexion noch als Platzhalter. | [v01](Aufgaben/Woche_4/Tag_02/versionen/v01_2026-12-22_test_Woche4_Tag2.ipynb) |

## w04t01 (2026-12-21)

Repo-Status: abgegeben. Dateifassung: v03, Test wie in VERSIONEN.md. Alle Stände v01 bis v03 sind unten aufgeführt. Zellnummern in den Einträgen gelten für die Fassung v03.

### Neu

- Die Störungsinventur: Referenzlauf mit 48 gelesenen, 45 bereinigten und 45 gespeicherten Zeilen und 8.411,75 Euro Umsatz; 4 Störungen mit je 1 Abbruch (FileNotFoundError, EmptyDataError, KeyError, ValueError) bei unveränderter Ergebnisdatei; 1 stille Störung (Bestellung 4033 mit Menge -3 statt 4, Umsatz 7.508,75 Euro statt 8.411,75 Euro, 903,00 Euro weniger); Prüfrezept in 2 Fassungen.
- Copilot-Aussagen: 98 aufgezählt: 81 gemessen und richtig, 5 gemessen und falsch, 12 nicht gemessen. Keine als vollständig behauptete Aufzählung, eine unabhängige Gegenzählung hat nicht stattgefunden. Die gespeicherte Ausgabe der Zelle 51 zählt noch den früheren Stand (96, 80, 5 und 11) und ist im Notebook so offengelegt.
- Tagesseite, Wochenseite Woche 4 (neu), Kachel der Modulseite, Plan, 5 Abbildungen der gespeicherten Ausgaben, Durchklick-Kopie, README-Zeile und Versionsmatrix ergänzt. 3 der 4 Dateien enthalten erfundene E-Mail-Adressen und liegen nicht im Repository.

### Geändert

- 21.12.2026, Nachbesserung v03 nach der 2. Prüfung und der Freigabe: Die Reflexion ist eingesetzt (mit Hilfe der KI entworfen, vom Verfasser freigegeben). Die Einordnung der leeren Datei (S2) steht als „Daten, Grenzfall“ ohne Entwurfsvermerk, die Begründung ist unverändert. Die README nennt die Aufstellung als Tabelle vor Zelle 51; die Geldbeträge der eigenen Texte tragen Euro und den Tausenderpunkt; 2 Sätze sagen nur noch, was belegt ist (keine Rückfrage vor der Lieferung der Zelle; Dateiname und Rechnung standen in früheren Prompts). In Zelle 10 und im Gesprächsdokument steht „Ordner“ statt eines internen Begriffs; 2 Sätze in den Zellen 51 und 93 und 1 Satz der Tages-README sind anders formuliert. Nach der 3. Prüfung: die letzten Geldbeträge der eigenen Texte tragen Euro und Tausenderpunkt, Zelle 113 nennt den Inhalt der Prompts statt einer Wissenszuschreibung, Zelle 131 gibt die Kursregel zu den vorbereiteten Fassungen genau wieder, die Tagesseite nennt die Aussagen des Copilot aufgezählt, aber nicht alle gemessen, und Notebook, Plan und PDF nennen bei den Zeilenzahlen und Rezeptzahlen die Bedeutung (Zeilen, Prüfungen in Ordnung, April-Export und Arbeitskopie). Die Antworten des Selbsttests sind schriftlich gegeben. Nur Markdown-Zellen, README und Gesprächsdokument; Codezellen, Ausgaben und Ausführungszähler gleich v02 (54 von 54 Zellen, gemessen).
- 21.12.2026, Nachbesserung v02 nach der 1. Prüfung: Aufstellung der Aussagen des Copilot neu gezählt (98 aufgezählt: 81 gemessen und richtig, 5 gemessen und falsch, 12 nicht gemessen), 1 Bewertung von richtig auf falsch, 1 auf nicht gemessen, 1 Zeile in 3 geteilt, Verweise und Kurzfassungen berichtigt, Dezimalkomma im Fließtext. Nur Markdown-Zellen.

### Behoben

- Die 3 Dateien mit E-Mail-Adressen liegen nicht im Repository; die Ausgaben im Notebook enthalten keine Adresse (Suche mit Positivprobe, 0 Treffer für das Adressmuster).

### Bricht Bisheriges

- Nichts. Das Notebook nutzt dieselben Ordner und Dateien wie die Tage davor; die Prüfsummen der Datendateien stehen in `PRUEFSUMMEN.sha256`.

### Dateifassungen

| Fassung | Datum | Status | Änderung und Grund | Notebook |
|---|---|---|---|---|
| v03 | 2026-12-21 | 🧪 Test | Freigegebene Reflexion eingesetzt, Einordnung der leeren Datei (S2) als Daten, Grenzfall ohne Entwurfsvermerk, 5 niedrige Funde der 2. Prüfung behoben (Verweis auf die Tabelle vor Zelle 51, Tausenderpunkt und Euro an den Geldbeträgen, Rückfrage vor Lieferung der Zelle, Inhalt früherer Prompts); nur Markdown-Zellen, Codezellen und Ausgaben gleich v02. | [v03](Aufgaben/Woche_4/Tag_01/versionen/v03_2026-12-21_test_Woche4_Tag1.ipynb) |
| v02 | 2026-12-21 | 🗄️ Archiviert | Nachbesserung nach der 1. Prüfung: Aufstellung der Aussagen neu gezählt (98 aufgezählt), 1 Bewertung berichtigt, Verweise und Kurzfassungen berichtigt, Dezimalkomma im Fließtext; nur Markdown-Zellen. Durch v03 abgelöst. | [v02](Aufgaben/Woche_4/Tag_01/versionen/v02_2026-12-21_test_Woche4_Tag1.ipynb) |
| v01 | 2026-12-21 | 🗄️ Archiviert | Erste vollständige Fassung: 74 Zellen des Kursmaterials, 17 Zellen des Copilot, Ergänzungen, Reflexion als Platzhalter; 2 Läufe mit neuem Kernel, Exitcode 0. Durch v02 abgelöst. | [v01](Aufgaben/Woche_4/Tag_01/versionen/v01_2026-12-21_test_Woche4_Tag1.ipynb) |

## w03t05 (2026-12-18)

Repo-Status: abgegeben. Abgegebene Dateifassung: v10. Aktuelle Dateifassung: v11, Entwurf wie in VERSIONEN.md, Nachbesserung nach der Abgabe (Überarbeitung `w03t05.1`). Alle Stände v01 bis v11 sind unten aufgeführt. Zellnummern in den Einträgen unten gelten für die Fassung, die der jeweilige Eintrag beschreibt, nicht für die aktuelle Fassung (wie in versionen/VERSIONEN.md); die Nummern der aktuellen Fassung stehen im Notebook und in der Tages-README.

### Neu

- Die Übergabe: 126 Ergebniszeilen und gleiche Prüfsummen auf den gemessenen Daten, 7 Hygiene-Befundgruppen, 5 Module mit Runbook und Übergabeprobe. Der eigene Warnungszusatz prüft Prozessstatus, 0 Ergebniszeilen und das Alter des letzten Erfolgs. Ein unabhängiger Prüftakt ist noch einzurichten.
- 58 Copilot-Aussagen aufgezählt: 47 gemessen und richtig, 1 gemessen und falsch, 10 nicht gemessen. Keine als vollständig behauptete Aufzählung.
- Tagesseite, Plan, Durchklick-Kopie (df-Erklärung in v09 berichtigt), README-Zeile und Versionsmatrix ergänzt. Die 3 CSV enthalten erfundene Bestellungen mit Kundennummern.

### Geändert

- 2026-12-22, Nachbesserung nach Abgabe (Überarbeitung `w03t05.1`, Stand v11): Bei 1 Export mit Punkt statt Komma lief die Pipeline bis v10 mit Exitcode 0 durch; mit dem Export von Tag 1 blieben 42 Preise leer und der Umsatz brutto war 7.808,04 statt 11.341,58 Euro. `clean.py` bricht jetzt ab, wenn beim Umwandeln der Preise gefüllte Werte leer würden, mit der Zahl der Werte in der Meldung; der Warnungs-Zusatz meldet leere Werte in `menge`, `preis_eur`, `umsatz_brutto` und `umsatz_netto` mit Exitcode 2 (vorher nur 0 Ergebniszeilen). Geändert sind die Codezellen 35, 56, 67, 99, 101 und 119, das Runbook (6 statt 5 Zeilen), die Durchklick-Seite und die Tagesseite. Bei den normalen Exporten sind alle 3 Ergebnisdateien vor und nach der Änderung gleich (SHA256). Steht in keinem Export ein Preis mit Komma, bricht `clean.py` ebenfalls mit eigener Meldung ab (mit allen 3 Exporten mit Punkt: 132 Zeilen); bis v10 kam hier nur die `.str`-Meldung von pandas ohne Zahl. 2 Läufe mit neuem Kernel, Exitcode 0.
- 20.12.2026, Nachtrag Gegenprüfung Runde 3i v10 (nur Text, Codezellen, Ausgaben und PDF unverändert; die Tagesseite ändert 1 Satz): Die Markdown-Zelle 118 sagte, die Zelle 119 ende mit „27 von 27“; die letzte Zeile der Ausgabe ist die abgewiesene Gegenprobe der Vollständigkeitsprüfung, „27 von 27“ steht davor. Eine Satzinventur über alle 75 Markdown-Zellen, das Tages-README und die Prosa der Tagesseite (Satz gegen gespeicherte Ausgabe oder Code der gemeinten Zelle gemessen) fand außerdem: Zelle 1 behauptete, jede eigene Zelle trage das Wort „Ergänzung“ (nun „meist“, mit den anderen Kennzeichnungen); Zelle 83 und die Tagesseite sagten, es erscheine keine Datenzeile, Probe 4 druckt aber die erste abweichende Zeile ohne die Spalte `kunde_id` (nun genau so gesagt); Zelle 97 nannte die vorletzte Ausgabezeile der Zelle 96 „letzte“; Zelle 113 ordnete die Liste der 11 eingepackten Dateien der Zelle 112 zu (sie steht in Zelle 111, Zelle 112 zählt); Zelle 115 sagte „Datenzeilen nicht in den Ausgaben“ (nun „mit kunde_id“); im Tages-README hieß es, Zelle 84 nehme „3 Gegenproben“ an (Probe 0 ist die Annahme-Probe), und die Aufzählung der Code-Stellen der Runbook-Zeilen ließ config.py:6 aus. Die Zellen 1, 68, 83, 97, 104, 113, 115 und 118 stehen jetzt in den Listen der nach Lauf 2 geänderten Markdown-Zellen. Das Notebook ist dafür nicht neu ausgeführt.

- 20.12.2026, Nachtrag Gegenprüfung Runde 3h v10 (nur Text, Codezellen, Ausgaben, Tagesseite und PDF unverändert): Die Markdown-Zelle 68 sagte, die Zelle 69 lege 2 Umgebungen an und installiere 2 Mal. Die Zelle 69 installiert 3 Mal (Quelltextzeilen 63, 82 und 92) und startet die Pipeline 5 Mal; der Satz sagt jetzt 3 Mal und 5 Mal und nennt die Aufteilung. Die Zelle 68 steht damit in den Listen der geänderten Markdown-Zellen (Zelle 104, Tages-README, VERSIONEN.md) und in der Aussage zu den Änderungen nach Lauf 2. Im Tages-README ist die Aussage zu den Läufen mit und ohne Farbausgabe für die Zelle 69 genau gefasst: der Lauf nach der Installation von pyarrow läuft nur ohne Farbausgabe. Weitere Zahlen zu Installationen, Umgebungen und Aufrufen in Notebook-Markdown, Tages-README, Tagesseite, Plan und PDF-Bauquelle wurden gegen den Code gezählt; keine weitere Abweichung. Das Notebook ist dafür nicht neu ausgeführt.

- 20.12.2026, Nachtrag Gegenprüfung Runde 3e v10 (nur Text, Notebook, Tagesseite und PDF unverändert): Die Prüfung der Zellverweise erfasste nur die Wörter Zelle, Zellen und Probezelle(n), jetzt jede Wortform auf Zelle oder Zellen (zum Beispiel Codezellen, Suchzellen, Prüfzelle) ohne Beachtung der Groß- und Kleinschreibung. Alle dadurch neu erfassten Verweise wurden gegen das Notebook geprüft. Einer war ungenau: Im Tages-README stand „Suchzellen 16 bis 23“, obwohl Zelle 17 eine Markdown-Zelle ist. Er lautet jetzt „Suchzellen 16 und 18 bis 23“, wie in der Markdown-Zelle 24.

- 20.12.2026, Nachtrag Gegenprüfung Runde 3d v10 (nur Text, Notebook, Tagesseite und PDF unverändert): Das Tages-README (2 Stellen) und die Versionsübersicht sagten, nach den Läufen sei am Notebook nichts mehr geändert worden. Das stimmte nicht mehr, seit der Nachtrag Runde 3c den Text von 3 Markdown-Zellen berichtigt hat. Die 3 Sätze nennen jetzt genau diese 3 Zellen und sagen, dass IDs, Codezellen, Ausgaben und Ausführungszähler gleich sind.

- 20.12.2026, Nachtrag Gegenprüfung Runde 3c v10 (nur Text, Codezellen und Ausgaben unverändert): In der Beschreibung der Prüfzelle für die Fehlermeldungen steht jetzt, dass die Zelle selbst 3 Abbruchmeldungen hat und nur die erste eine Gegenprobe auslöst (vorher „ihre eine“). In der Tabelle der Abweichungen vom Kursmaterial steht beim Browser-Upload, dass sich die Schritte 3 bis 8 auf das Kursmaterial beziehen; die Zelle zum Ablageweg hat keine nummerierten Schritte. Der Schlusssatz der Tagesseite sagt, die Vorschläge des Copilot seien eingeordnet (47 gemessen und richtig, 1 gemessen und falsch, 10 nicht gemessen), nicht pauschal „geprüft“. Die Liste der Markdown-Zellen, die an v10 angepasst sind, nennt die Tabelle der Abweichungen mit. Das Notebook ist dafür nicht neu ausgeführt; das PDF bleibt unverändert, es nennt keine dieser Stellen.

- 20.12.2026, Nachtrag Zell-IDs v10: 4 Zell-IDs des Notebooks trugen Umschreibungen (ue statt ü) und lösten bei der Umlautprüfung Treffer aus, weil die Tagesseite den Quelltext der Fehlermeldungs-Prüfzelle zeigt, der sie als Suchschlüssel nennt. Sie heißen jetzt `erg-abgabeprobe`, `erg-abgabeprobe_text`, `erg-abgabeprobe_grenze` und `v06-kanalprobe`. Geändert sind nur die id-Felder dieser 4 Zellen, die Zeichenketten im Quelltext der Fehlermeldungs-Prüfzelle und deren Anzeige auf der Tagesseite; alle anderen Quelltexte und alle Texte sind gleich. Das Notebook ist dafür in 2 neuen Läufen mit neuem Kernel ausgeführt (Execute und Coalesce je Exitcode 0, gleiche CSV-SHA256); die Ausgaben ändern sich nur in den Zeitstempeln. Das PDF bleibt unverändert, es nennt diese IDs nicht.

- 20.12.2026, Nachtrag Fehlermeldungen v10 nach der Gegenprüfung Runde 3b: Die Aussage, jede selbst geschriebene Fehlermeldung des Notebooks werde 1 Mal ausgelöst, galt nur für 7 ausgewählte Meldungen. Zelle 119 sucht jetzt per `ast` selbst alle 27 Meldungen (20 in Codezellen, 7 in den Moduldateien des Warnungs-Zusatzes) und löst jede 1 Mal aus; die Markdown-Zelle 118 beschreibt das Verfahren und nennt die erwartete Zahl, die Markdown-Zelle 104 verweist auf die gespeicherte Ausgabe der Zelle 119. Das Notebook ist dafür in 2 neuen Läufen mit neuem Kernel ausgeführt (Execute und Coalesce je Exitcode 0, gleiche CSV-SHA256 wie in den Läufen davor); die Ausgaben ändern sich nur in Zelle 119 und, wegen der Zeitstempel, in den Zellen 53 und 72. Außerdem berichtigt: Der Satz der Tagesseite zur Übergabeprobe nennt Zelle 67 statt Zelle 69 als Zelle mit der berichtigten Meldung.

- 20.12.2026, Nachtrag Lektüre v10 (nur Text, Codezellen und Notebook unverändert): Eine Lektüre der gedruckten Texte fand 5 Stellen, die behoben sind. Der Absatz zu v06 in der Tages-README zählt die Zellen durchgehend nach v10, ein Satz am Kopf dieses Abschnitts sagt, dass Zellnummern älterer Einträge für ihre Fassung gelten, die Gegenprüfungen dieses Abschnitts tragen die im Repository übliche Bezeichnung, die Tabellen-Prüfsumme steht im PDF nur noch bei den Zellen 14 und 43, und der Schlusssatz der Tagesseite nennt den Copilot und spricht in der Ich-Form. Das PDF gehört zur Lieferung; die SHA256 des gedruckten PDF steht im Eintrag zur Nachbesserung v10 unten.

- 20.12.2026, Nachbesserung v10: 9 niedrige Funde der Prüfung von v09 behoben. Die Codezellen 67 (Hinweis auf die 2. Fehlerzeile des Runbooks und Zelle 69) und 99 (beschriftete Ausgabe der .gitignore statt der nackten Zahl 22) sind berichtigt, in den Codezellen 56, 77, 87, 111, 119 und 124 nennen Runbook-Text, Kommentare und Meldungen die Zellnummern dieser Fassung, in den v06-Archiven README und PLANTABELLE ist der interne Belegverweis entfernt (SHA256 alt und neu in VERSIONEN.md), die Tagesseite beginnt mit `<!doctype html>` und zeigt für alle 51 Codezellen den Zellkopf mit Ausführungszähler, die 4 Ausgabebilder stammen aus den aktuellen Zellen 69, 101, 79 und 81 sowie 124, Zelle 25 verweist für die Land-Probe auf Zelle 79, Zelle 83 nennt, dass 7 von 10 Proben je 1 Fehler einbauen. Am 20.12.2026 in 2 Läufen mit neuem Kernel ausgeführt (Execute und Coalesce je Exitcode 0, gleiche CSV-SHA256); gegenüber v09 sind nur die Codezellen 56, 67, 77, 87, 99, 111, 119 und 124 geändert. Der PDF-Druck (3 Seiten, SHA256 `40efe08c95eaff31b8b079d5272e80c891c2bf9b65c6711581f505ddad975372`) gehört zur Lieferung.

- 20.12.2026, Nachbesserung v09 nach der Gegenprüfung Runde 1 zu v08: Länderaggregation mit Handrechenweg und assert in neuen Zellen 46 und 47 vorbereitet; Notiz in PDF-Bauquelle ergänzt; Navigation, Versionsgrund, Zähleinheiten, df-Erklärung und Wocheneinleitung berichtigt. Bestehende Codezellen bleiben unverändert; F6 und F7 sind direkt daneben in Markdown erklärt. Am 20.12.2026 in 2 Läufen mit neuem Kernel ausgeführt (Execute und Coalesce je Exitcode 0, gleiche CSV-SHA256); Zelle 47 meldet 4 von 4 stimmenden Handwerten. Danach nur Markdown-Zellen 1, 46, 104, 113 und 115 sowie Tagesseite, Plan, Tages-README, Plantabelle, Matrix und VERSIONEN.md an den Lauf angepasst. v08 vom 20.12.2026 bleibt die historische Fassung „nur Markdown, Textprüfung“.

- 17.12.2026, Gegenprüfung Runde 1 zum Paket: v01 durch v02 abgelöst, weil Übergabeprobe und Abhilfen fehlten und Aussagen zu grob gezählt waren.
- 17.12.2026, Gegenprüfung Runde 2 zum Paket: v02 durch v03 abgelöst, weil die Preisfehler-Ursache und die Zählregel noch ungenau beschrieben waren. v04 ergänzt eindeutige Pfadbindung, Fundstellen und Praxisbezug.
- 18.12.2026, Gegenprüfung Runde 1 zum Warnungszusatz v05: Ausführungsstand und Plantabelle berichtigt, weil sie noch einen alten Vorabstand nannten.
- 18.12.2026, Gegenprüfung Runde 2 zum Warnungszusatz v05: Dokumentationskorrektur bestätigt, keine weitere Änderung am Paket; die offenen Prüfermeldungen sind dadurch nicht behoben.
- 19.12.2026, Nachbesserung v06: v05 durch v06 abgelöst, weil der Grund für die Trennung des Warnungszusatzes fehlte, die Ausgabekanäle nach dem Wechsel zu Logging nicht getrennt geprüft waren, die 6 Hygiene-Fragen keine eigene Zuordnung hatten und die Pfadprüfung einen Pfad mit Datenordner nicht meldete. Neu sind die Kanalprüfung (Zellen 121 und 122) und 3 Pfadproben (Zellen 81 bis 83); die Rohdaten-Schlussprüfung steht jetzt in Zelle 124.
- 20.12.2026, Nachbesserung v08: nur Markdown, Textprüfung. Zellen 10, 38 und 52 eigenständig formuliert, Zelle 111 beschreibt die eigene Ablage und Übergabe. Codezellen und gespeicherte Ausgaben bleiben gleich v07; kein neuer Lauf.
- 19.12.2026, Nachbesserung v07: v06 durch v07 abgelöst, weil Zelle 121 die Beträge im Fließtext mit Dezimalpunkt schrieb, die Statuszeile der Tages-README die 2 Läufe ohne Fundstelle nannte und für v05 und v06 keine Archivkopien unter versionen/ lagen. v07 ändert nur Text: Codezellen, Ausgaben und das Runbook sind gleich v06, es gab keinen neuen Lauf.

### Behoben

- Der Übungsschlüssel trägt nur den Ersatzwert ???. In der gespeicherten Schlüsselprobe werden die untersuchten Muster an Beispielen erkannt; im gelesenen Paket gibt es für diese Muster 0 Treffer.

### Bricht Bisheriges

- Auf den gemessenen Ausgangsdaten bleiben die Prüfsummen gleich. Die 2 Grenzproben zeigen anderes Verhalten bei unsauberem Land und Dubletten über Tage. Der Warnungszusatz ist ein eigener Start nach dem Refactoring.

### Dateifassungen

| Fassung | Datum | Status | Änderung und Grund | Notebook |
|---|---|---|---|---|
| v11 | 2026-12-22 | Entwurf | Abbruch in `clean.py`, wenn beim Umwandeln gefüllte Preise leer würden oder die Preise schon als Zahl gelesen wurden; Warnungs-Zusatz meldet leere Zahlen; Runbook, Proben und Seiten angepasst; 2 Läufe am 22.12.2026 mit Exitcode 0. | [v11](Aufgaben/Woche_3/Tag_05/versionen/v11_2026-12-22_entwurf_Woche3_Tag5.ipynb) |
| v10 | 2026-12-20 | Entwurf | berichtigte Codezellen (56, 67, 77, 87, 99, 111, 119 und 124) und Textkorrekturen nach v09; 2 Läufe am 20.12.2026 mit Exitcode 0; Nachtrag Lektüre 20.12.2026: nur Text; Nachtrag Fehlermeldungen 20.12.2026: Zelle 119 neu, 2 neue Läufe mit Exitcode 0; Nachtrag Runde 3c 20.12.2026: nur Text; Nachtrag Runde 3d 20.12.2026: nur Text; Nachtrag Runde 3e 20.12.2026: nur Text; Nachtrag Runde 3h 20.12.2026: nur Text; Nachtrag Runde 3i 20.12.2026: nur Text. | [v10](Aufgaben/Woche_3/Tag_05/versionen/v10_2026-12-20_entwurf_Woche3_Tag5.ipynb) |
| v09 | 2026-12-20 | Entwurf | Länder-Handrechnung und Textkorrekturen nach v08; 2 Läufe am 20.12.2026 mit Exitcode 0. | [v09](Aufgaben/Woche_3/Tag_05/versionen/v09_2026-12-20_entwurf_Woche3_Tag5.ipynb) |
| v08 | 2026-12-20 | Entwurf | Nur Markdown, Textprüfung: Kopiestellen und Anleitungston in Zellen 10, 38, 52 und 111 überarbeitet; Code und Ausgaben gleich v07. | [v08](https://github.com/MinkeAutomation/m5-tagesaufgaben/blob/w03t05/Aufgaben/Woche_3/Tag_05/versionen/v08_2026-12-20_entwurf_Woche3_Tag5.ipynb) |
| v07 | 2026-12-19 | Entwurf | Textfassung von v06 ohne neuen Lauf: deutsche Schreibweise der Beträge in Zelle 121, Statuszeile der Tages-README mit Fundstelle, Archivkopien v05 bis v07 unter versionen/. | [v07](https://github.com/MinkeAutomation/m5-tagesaufgaben/blob/w03t05/Aufgaben/Woche_3/Tag_05/versionen/v07_2026-12-19_entwurf_Woche3_Tag5.ipynb) |
| v06 | 2026-12-19 | Entwurf | Grund der Trennung des Warnungszusatzes in Zusatzkopf und Runbook, getrennte Prüfung der Ausgabekanäle, Tabelle der 6 Hygiene-Fragen, Pfadprüfung mit Abgleich aufgelöster Pfade und 10 Proben. 2 Notebook-Läufe mit Exitcode 0. | [v06](https://github.com/MinkeAutomation/m5-tagesaufgaben/blob/w03t05/Aufgaben/Woche_3/Tag_05/versionen/v06_2026-12-19_entwurf_Woche3_Tag5.ipynb) |
| v05 | 2026-12-18 | Entwurf | Gesonderter Warnungszusatz mit Prozessstatus, Alarmdatei und Totmannschalter. Die 5 Pipeline-Module bleiben unverändert. Nach 2 grünen Notebook-Läufen Status und Plantabelle berichtigt. | [v05](https://github.com/MinkeAutomation/m5-tagesaufgaben/blob/w03t05/Aufgaben/Woche_3/Tag_05/versionen/v05_2026-12-18_entwurf_Woche3_Tag5.ipynb) |
| v04 | 2026-12-17 | Test | Eindeutige Ergebnisdateipfade in der Übergabeprobe, Fundstellen der Fehlerursachen im Runbook, freigegebener Praxissatz als Ergänzung zur Reflexion. | [v04](https://github.com/MinkeAutomation/m5-tagesaufgaben/blob/w03t05/Aufgaben/Woche_3/Tag_05/versionen/v04_2026-12-17_test_Woche3_Tag5.ipynb) |
| v03 | 2026-12-17 | Test | Ursache des Preisverlusts im Runbook berichtigt und Euro ergänzt. Copilot-Bilanz auf 58 Aussagen berichtigt, weil eine ausgeschlossene Aussage zuvor mitgezählt wurde. | [v03](https://github.com/MinkeAutomation/m5-tagesaufgaben/blob/w03t05/Aufgaben/Woche_3/Tag_05/versionen/v03_2026-12-17_test_Woche3_Tag5.ipynb) |
| v02 | 2026-12-17 | Test | Frische Python-Umgebung, Abhilfe der Runbook-Fehler, genauere Zählung der Copilot-Aussagen, Reflexion und Notiz, Auslöser eigener Fehlermeldungen sowie Farbproben ergänzt. | [v02](https://github.com/MinkeAutomation/m5-tagesaufgaben/blob/w03t05/Aufgaben/Woche_3/Tag_05/versionen/v02_2026-12-17_test_Woche3_Tag5.ipynb) |
| v01 | 2026-12-17 | Test | Erste Paketfassung mit Refactoring, Messungen und Durchklick-Seite; Reflexion und Notiz noch nicht eingesetzt. | [v01](https://github.com/MinkeAutomation/m5-tagesaufgaben/blob/w03t05/Aufgaben/Woche_3/Tag_05/versionen/v01_2026-12-17_test_Woche3_Tag5.ipynb) |

Belege: [Notebook](https://github.com/MinkeAutomation/m5-tagesaufgaben/blob/w03t05/Aufgaben/Woche_3/Tag_05/Woche3_Tag5.ipynb), [Versionen](https://github.com/MinkeAutomation/m5-tagesaufgaben/blob/w03t05/Aufgaben/Woche_3/Tag_05/versionen/VERSIONEN.md), [Tagesseite](https://minkeautomation.github.io/m5-tagesaufgaben/woche3/w03t05.html), [Plan](docs/plan/plan-w03t05-v01.png).

Nachtrag 21.12.2026 (Dokumentation, kein neuer Stand von Notebook oder Tagesseite): Das Wochen-Release [w03](https://github.com/MinkeAutomation/m5-tagesaufgaben/releases/tag/w03) ist veröffentlicht. Die Spalte „Wochen-Release“ der README nennt es jetzt, die Wochenseite `docs/woche3/index.html` verlinkt die 5 Abgabe-PDFs (`Woche3_Tag1_Abgabe.pdf` bis `Woche3_Tag5_Abgabe.pdf`) als Anhänge des Releases und nennt den Git-Tag `w03`. In `Aufgaben/Woche_3/Tag_05/versionen/VERSIONEN.md` steht der Lauf vom 18.12.2026 ohne Angabe der Ausführungsumgebung; der Tag `w03t05` bleibt unverändert.

## w03t04 (2026-12-17)

Status: ✅ Live, abgegeben am Do 17.12.2026. Dieser Eintrag führt alle Stände v01 bis v10, der jüngste zuerst.

### Neu
- Der Sechs-Uhr-Doppelstart: Eine Bestell-Pipeline lädt 4 überlappende CSV-Lieferungen (27, 26, 26 und 25 Zeilen, zusammen 104 Zeilen mit 52 verschiedenen Bestellnummern, Kontrollwert 6042.3 Euro) und 1 Nachlieferung im JSON-Format (6 Zeilen) in SQLite. Die naive Pipeline ergibt nach Lauf 1 104 Zeilen und nach Lauf 2 208 Zeilen, die Pipeline mit Schlüssel und `INSERT OR REPLACE` nach beiden Läufen je 52 Zeilen.
- Testzeilen mit vorab gerechnetem Ergebnis für `upsert` (5 von 5 Schritten wie vorab gerechnet) und 6 Fehlerproben mit vorab notierter Erwartung: 1 Annahme-Probe ohne Fehler und 5 Proben mit absichtlich eingebautem Fehler (kein `PRIMARY KEY`, kein `commit`, leere `bestell_id`, einfaches `INSERT`, vertauschte Spalten). Alle 6 Proben treffen ihre Erwartung.
- `pipeline.py` mit Zustand `state.json`, Lauf-ID und Protokollzeile (6 Lücken gefüllt). Nach 3 Läufen, mit gelöschtem Zustand vor dem 3. Lauf, hat die Tabelle jedes Mal 52 Zeilen, die 3 Prüfsummen über den Tabelleninhalt sind gleich (Anfang `d946294f9f9e`). Die Nachlieferung ergibt 54 Zeilen und 6171.0 Euro, Bestellung 6001 kostet 169.0 statt 189.0 und Bestellung 6028 kostet 44.0 statt 59.0 (Anfang der Prüfsumme `f9afb1b97077`). Der Hash der Datei `shop.db` ist kein Beleg, die Prüfsumme gilt für 7 Spalten mit `preis_eur` auf 2 Nachkommastellen.
- Gemessene Grenzen, jeweils in Kopien und mit unverändertem `pipeline.py`: Eine Korrektur unter älterem Dateinamen ergibt ohne Zustand 6221.0 statt 6171.0 Euro (2 von 2 Fällen wie erwartet). Der Abbruch in Datei 3 nach 5 Zeilen ist in 4 Fällen gemessen, 3 mit Abbruch und 1 ohne Abbruch und ohne `commit`. Beim gleichzeitigen Start von 2 Prozessen (20 Versuche je Fall) stimmen Zeilenzahl und Umsatz in 20 von 20 Versuchen mit den Sollwerten überein (52 Zeilen, 6042.3 Euro), die Lauf-ID kommt bei der abgegebenen Datei in 11 von 20 Versuchen doppelt vor (Messwert dieses Laufs) und bei der gehärteten Fassung im Ordner `proben/` in 0 von 20. Dazu kommen eine halb geschriebene Zustandsdatei, `REPLACE` gegen `DO UPDATE` (4 Messungen), die Fälle C und D der Übung und der Zusatz zum Datums-Wasserzeichen (6221.0 statt 6171.0 Euro).
- 2 Copilot-Runden mit Prompt und Antwort im Wortlaut. Runde 1 zum Gerüst mit 6 Lücken: 27 Aussagen aufgezählt, 24 gemessen und richtig, 3 nicht gemessen, die Gegenzählung kommt auf 20 und die Aufzählung gilt deshalb nicht als vollständig. Runde 2 misst die Vorhersage von 32 Zeilen nach 2 Läufen ohne Schlüssel (in 1 Versuch gemessen: 32).
- Zusatz: Seite `pipeline-durchklicken.html` zum Skript (33 Schritte, ohne Netz, 33 von 33 Sprechblasen mit Zeilenbezug und Kennwort), im Tagesordner und als bytegleiche Kopie unter `docs/assets/durchklick/`; die Notiz nennt 1 klare und 1 ungenaue Stelle.
- Die 5 Datendateien des Tages (4 CSV und 1 JSON) enthalten die Spalte `kunde_email` (110 Adresswerte, 24 verschiedene Adressen). Sie liegen nicht im Repository, hier stehen ihre Prüfsummen in `PRUEFSUMMEN.sha256`; in Moodle liegen sie zusammen mit dem PDF. `shop.db`, `naiv.db` und `state.json` entstehen bei jedem Lauf neu und stehen in der `.gitignore`.
- Tagesseite `docs/woche3/w03t04.html`, Wochenseite und Modulseite nachgezogen, Plan, 10 Notebook-Abbildungen, die Zeile in der Versionsmatrix und die README-Tabelle.

### Geändert
- 2026-12-20, Berichtigung nach der Gegenprüfung der Buchführung Runde 1 (0 hohe, 1 mittlerer, 0 niedrige Funde, Stand v10 bleibt): Das README sagte, die SHA256 der Laufdateien `naiv.db`, `shop.db` und `state.json` änderten sich bei jedem neuen Lauf des Notebooks. Gemessen ist das nicht. Jetzt steht dort, dass die SHA256 für den gespeicherten Lauf gelten, dass nicht gemessen ist, ob ein neuer Lauf sie ändert, und dass sie nach jedem neuen Lauf neu gerechnet werden. Alter Wert: README-SHA256 `17d17e52…` (README v07 vor der Berichtigung), neue README-SHA256 `937638f7…`; Notebook, Code und Ausgaben unverändert.
- 2026-12-19, Nachbesserung nach Abgabe (Überarbeitung `w03t04.1`, Commit `78cb230`, Stand v09; Formberichtigung am 20.12.2026, Stand v10): In Zelle 73 des Notebooks steht jetzt, dass der Umsatzwert `6221.0` Euro in den 2 Proben verschiedene Ursachen hat (Zelle 59: die später gelesenen CSV-Dateien überschreiben die Korrekturen, Zelle 72: das Datums-Wasserzeichen schließt sie aus), Zelle 79 ergänzt ein nicht ausgeführtes Gedankenspiel zur Erkennung einer unter demselben Namen berichtigten Datei, und das README nennt die Nachbesserung. Grund: Die Ursachen des Umsatzwerts `6221.0` Euro in den 2 Proben waren im Text nicht getrennt, und die Erkennung einer später berichtigten Datei war nicht angesprochen. Stand v10 (20.12.2026): In Zelle 73 steht `6221.0` im Code-Format, die Reflexionen in den Zellen 75 und 77 tragen das Kennzeichen „Eure Notiz“ (Wortlaut unverändert), `PRUEFSUMMEN.sha256` nennt zusätzlich die 4 Laufdateien `lieferung_2026-04-08.json`, `naiv.db`, `shop.db` und `state.json`, das README ist angeglichen. Code, gespeicherte Ausgaben und Ausführungszähler des Notebooks sind unverändert, es gab keinen neuen Lauf. Alter Wert: Notebook-SHA256 `94d8d720…` und README-SHA256 `7e5e5ee0…` (Abgabestand, Notebook v08 und README v05), Zelle 73 ohne die Trennung der Ursachen.
- 2026-12-17, Nachbesserung nach der Gegenprüfung der Abgabe Runde 2 (0 hohe, 0 mittlere, 5 niedrige Funde, tragfähig, Stand v08): Umsatz und Preise tragen auf der Tagesseite und in den Zellen 22, 58 und 60 Euro, in der Aussagenliste (Zelle 85) steht hinter 3 Werten des Copilot ihre Bedeutung, die Bildbeschreibung der Wochenseite sagt, dass der Zustand nur vor Lauf 3 gelöscht wird, und 3 Links der Tagesseite zeigen auf den festen Stand `w03t04`. Grund: Werte ohne Einheit oder Erklärung und Links auf den beweglichen Stand. Alter Wert: zum Beispiel „nach 2 Läufen `2 4`“ ohne Erklärung, Links auf `main`. Der 5. Fund („1 Zeilen“ in einer gespeicherten Ausgabe) bleibt, weil Code und Ausgaben unverändert sind.
- 2026-12-17, Nachbesserung nach der Gegenprüfung der Abgabe Runde 1 (0 hohe, 2 mittlere, 5 niedrige Funde, Stand v07): Tagesseite und PDF sagten, die naive Pipeline starte zweimal jeweils ab leerer Datenbank. Richtig ist: Die Datenbank wird 1 Mal geleert, danach läuft die Pipeline 2 Mal hintereinander, und Lauf 2 hängt an die 104 vorhandenen Zeilen an (208). Der gleichzeitige Start vergleicht nur Zeilenzahl und Umsatz mit den Sollwerten (52 Zeilen, 6042.3 Euro) und nicht den vollständigen Tabelleninhalt; die Texte sagten „Tabelle richtig“, jetzt steht die gemessene Aussage da und die Grenze in Notebook und Tagesseite. Dazu: Zahlenpaare mit Zuordnung zu Lauf 1 und Lauf 2 oder zu REPLACE und DO UPDATE, „gleich“ mit Gegenstand (5 von 5 Schritten wie vorab gerechnet, 5 von 5 Prüfsummen stimmen mit der hinterlegten überein), die Wochenseite zu Tag 3 (19 aufgezählt, 18 gemessen und richtig, 1 nicht gemessen) und Einheiten (Euro, Zeilen) in Plan, Wochenseite, Tagesseite und README. Notebook: nur die Textzellen 22, 45, 58, 60, 62, 69 und 88 geändert, Code und Ausgaben gleich v06; Plan, Tagesseite und README (v04) nachgezogen. Alter Wert: „jedes Mal ab leerer Datenbank“, „Die Tabelle war in allen 20 Versuchen richtig“, „104 und 208“, „52 und 52“, „5 von 5 Schritten gleich“, „18 gemessen, alle 18 stimmen“.
- 2026-12-17 (Stand v06, nur Text): Zelle 25 zählt die 6 Fehlerproben richtig auf (1 Annahme-Probe, 5 mit eingebautem Fehler), Zelle 79 nennt die gemessenen 32 Mausklicks auf „Weiter“, die Zellen 9 und 60 sind umformuliert. Alter Wert: „2 absichtlich eingebaute Fehler“ und „34 echte Mausklicks“. Code und Ausgaben unverändert. Auf der Wochenseite sagt die Zeile zu Tag 2 jetzt eindeutig, dass von 17 aufgezählten Aussagen 16 gemessen und richtig sind und 1 nicht gemessen ist. Alter Wert: „aufgezählt (17) und gemessen (16, alle stimmen)“.
- 2026-12-17 (Stand v05, Ergänzungen vom Kurstag): 3 weitere Fehlerproben zu `upsert` (leere `bestell_id`, einfaches `INSERT`, vertauschte Spalten, jetzt 6 Proben statt 3), der 4. Fall zum Abbruch ohne `commit` mit einem Satz dazu, ob der Zustand am Ende oder je Datei geschrieben wird, die Klärung, dass Upsert ein Vorgehen und kein Befehl ist, und 1 Lücke der Seite zum Durchklicken in der Notiz. Zusätzlich entfernt die Probe zum Zustand die Farbzeichen aus der Fehlermeldung, bevor sie die Fehlerklasse vergleicht. Alter Wert: 3 Proben und 3 Fälle zum Abbruch, bei farbiger Fehlerausgabe zählte die Probe 2 statt 3 von 3. Grund: Die Grenzen des Upserts und des Zustands sollten gezeigt werden, und die Probe musste in jeder Umgebung gleich messen. Die Zellnummern bleiben gleich.
- 2026-12-17 (Stand v04): Die 4 CSV-Lieferungen werden 1 Mal direkt gelesen, jede weitere Verwendung bekommt eine Kopie der gelesenen Tabelle, dabei ist eine falsche Fehlermeldung bei fehlenden Lieferungen behoben. Alter Wert: Laden über den Umweg von Dateikopien. Die Zahl der Versuche mit doppelter Lauf-ID beim gleichzeitigen Start ist ein Messwert und schwankt je Lauf (14 in v03, 13 in v04, 11 in v05, jeweils von 20 Versuchen).
- 2026-12-16, Reflexion eingesetzt (Stand v03): Die beiden Reflexionstexte ersetzen die Platzhalter in den Zellen 75 und 77, die Zeile dazu in der Tabelle der Abweichungen ist angepasst. Alter Wert: Platzhalter. Code und Ausgaben unverändert.
- 2026-12-16, Gegenprüfung Runde 2 zu v02 (0 hohe, 0 mittlere, 0 niedrige Funde, tragfähig): keine Änderung.
- 2026-12-16, Nachbesserung nach der Gegenprüfung Runde 1 (0 hohe, 1 mittlerer, 1 niedriger Fund, Stand v02): Die verlangte Nachmessung der Vorhersage zu Prompt 2 der Aufgabe (32 Zeilen nach 2 Läufen ohne Schlüssel) fehlte, und die Aussagenliste hatte die Zählregel bei 2 Zeilen nicht angewandt. Jetzt steht die Nachmessung in 6 neuen Zellen, und die Liste hat nach der Regel 27 Zeilen. Alter Wert: keine Nachmessung, Aussagenliste mit weniger Zeilen. Die Nummern der Zellen 1 bis 87 bleiben gleich.

### Stände
Jede Fassung hat 1 Zeile. Die Dateien der Fassungen v01 bis v09 liegen in `versionen/`, die Prüfsummen stehen in der [Versionstabelle](Aufgaben/Woche_3/Tag_04/versionen/VERSIONEN.md). Die Nummer der Dateifassung ist unabhängig vom Git-Tag `w03t04`. Die Zellnummern der Zeilen v01 bis v03 sind die der jeweiligen Fassung.

| Kennung | Datum | Status | Was | Warum |
|---|---|---|---|---|
| v10 | 2026-12-20 | ✅ Live | Notebook mit 99 Zellen, 3 Textzellen geändert (73, 75, 77: Messwert im Code-Format, Kennzeichen „Eure Notiz“), Code und Ausgaben gleich v09; README v07; `PRUEFSUMMEN.sha256` mit 9 Zeilen | Berichtigung von 2 Formfehlern an v09. Aktueller Stand. |
| v09 | 2026-12-19 | 🗄️ Archiviert | Notebook mit 99 Zellen, 2 Textzellen geändert (73 und 79: Ursachen von `6221.0` Euro getrennt, Gedankenspiel zur Erkennung einer berichtigten Datei), Code und Ausgaben gleich v08; README v06 | Nachbesserung nach der Abgabe (Überarbeitung `w03t04.1`, Commit `78cb230`). Durch v10 abgelöst. |
| v08 | 2026-12-17 | 🗄️ Archiviert | Notebook mit 99 Zellen, 4 Textzellen geändert (22, 58, 60, 85: Euro und Bedeutung von 3 Werten), Code und Ausgaben gleich v07; README v05 | Niedrige Funde der Gegenprüfung der Abgabe Runde 2. Abgabestand vom 17.12.2026. Durch v09 abgelöst. |
| v07 | 2026-12-17 | 🗄️ Archiviert | Notebook mit 99 Zellen, 7 Textzellen geändert (22, 45, 58, 60, 62, 69, 88: Einheiten, Zuordnung der Zahlenpaare, Prüfumfang beim gleichzeitigen Start), Code und Ausgaben gleich v06; README v04 | Nachbesserung nach der Gegenprüfung der Abgabe Runde 1 (2 mittlere, 5 niedrige Funde). Durch v08 abgelöst. |
| v06 | 2026-12-17 | 🗄️ Archiviert | Notebook mit 99 Zellen, 4 Textzellen berichtigt (9, 25, 60, 79), Code und Ausgaben gleich v05; README v03 | 2 Zahlen im Text passten nicht zur Messung. Durch v07 abgelöst, das Notebook liegt als v06 in `versionen/`. |
| v05 | 2026-12-17 | 🗄️ Archiviert | Notebook mit 99 Zellen, vollständig neu ausgeführt: 3 weitere Fehlerproben, 4. Fall zum Abbruch ohne `commit`, 2 klärende Sätze, 1 Lücke der Seite ergänzt, Farbzeichen aus der Fehlermeldung entfernt; README v03 | Grenzen des Upserts und des Zustands zeigen. Durch v06 abgelöst. |
| v04 | 2026-12-17 | 🗄️ Archiviert | Notebook mit 99 Zellen, die 4 CSV-Lieferungen werden 1 Mal gelesen und als Kopie weitergegeben | Einfacheres Laden, falsche Fehlermeldung behoben. Durch v05 abgelöst. |
| v03 | 2026-12-16 | 🗄️ Archiviert | Notebook mit 99 Zellen, die beiden Reflexionstexte in den Zellen 75 und 77 | Die Reflexion ersetzt die Platzhalter. Durch v04 abgelöst. |
| v02 | 2026-12-16 | 🗄️ Archiviert | Notebook mit 99 Zellen, Nachmessung der Vorhersage zu Prompt 2 der Aufgabe, Aussagenliste mit 27 Zeilen; README v02 | Gegenprüfung Runde 1 (1 mittlerer, 1 niedriger Fund). Durch v03 abgelöst. |
| v01 | 2026-12-16 | 🗄️ Archiviert | Erstes Notebook mit 93 Zellen, Reflexion als Platzhalter; README v01 | Erster Stand der Aufgabe. Durch v02 abgelöst. |

Änderungen nach dem Push bekommen einen Überarbeitungs-Tag `w03t04.1`, `w03t04.2` und so weiter, dazu hier unter „Geändert“ eine datierte Zeile mit Was, Warum, altem Wert und Commit. Ein gepushter Tag wird nie verschoben, es gibt kein `amend` und kein `reset`.

Belege: [Versionen mit SHA256](Aufgaben/Woche_3/Tag_04/versionen/VERSIONEN.md), [Notebook](Aufgaben/Woche_3/Tag_04/Woche3_Tag4.ipynb), [Skript](Aufgaben/Woche_3/Tag_04/pipeline.py), [Tagesseite](docs/woche3/w03t04.html).

## w03t03 (2026-12-16)

Status: ✅ Live, abgegeben am Mi 16.12.2026. Dieser Eintrag führt alle Stände v01 bis v08, der jüngste zuerst.

### Neu
- Der Frühdienst: Ein Ingest-Job läuft laut crontab-Zeile `*/15 5-8 * * *` auf einem Server in UTC. Am 15.12.2026 sind 16 Läufe geplant, 15 stehen im Lauf-Protokoll `lauf_protokoll.csv` (erfundene Daten, 5 Spalten). Teil 1 liest 6 Cron-Ausdrücke, Teil 2 schreibt 5 Zeilen: Die Winterzeile `0 5 * * *` läuft um 06:00 in Berlin, ab dem 29.03.2026 um 07:00.
- 6 Proben zu den Cron-Zeilen (1 Annahme-Probe mit den 5 eigenen Zeilen und 5 absichtlich falsche Zeilen, die abgewiesen werden, Erwartung vorher notiert, 30 Vergleiche) und 5 Fälle, in denen gemessen ist, wo die Prüfhilfe von der Regel im Quelltext von cronie abweicht: Fall 3 ergibt mit ODER 28 statt 3 Läufe, Fall 4 (`0 0 29 2 3`) ergibt 9 Läufe, `0 5 29 2 *` ergibt ohne Suchende 0 und mit Suchende 2 Läufe. Die Aussagen zu cron stützen sich auf gelesenen Quelltext, ein echter cron-Lauf ist nicht gemessen.
- Teil 3, die 3 Befunde im Protokoll: Es fehlt der Lauf von 06:15 UTC (Lauf 6 kommt 29 Minuten 59 Sekunden nach Lauf 5, ein zweiter Weg über den Zeitplan findet denselben Zeitpunkt), Lauf 8 überlappt den nächsten um 7 Minuten 8 Sekunden, und die Läufe 11 bis 15 melden ok mit 0 Zeilen, vorher kamen 4 bis 11. Die 3 Belege sind außerdem Funktionen, die am echten Protokoll dieselben Läufe finden und an 5 Proben mit 1 Testtabelle (20 Vergleiche; 3 mit eingebautem Fehler, 1 Annahme-Probe, 1 Gegenprobe mit einem Lauf im Status fehler) genau die eingebauten Fehler melden und sonst nichts.
- Der Mini-Scheduler `mini_scheduler.py` protokolliert 3 Läufe, alle ok, mit 6 statt 5 Sekunden Abstand. 5 Proben ohne Wartezeit (1 Annahme-Probe, 3 mit eingebautem Fehler: Ausnahme im 2. Lauf, 0 Zeilen und Abbruch im 2. Lauf, dazu 1 Probe mit 2 Aufrufen ohne Fehler im Job) treffen ihre vorab notierte Erwartung; nach einem Abbruch mit `KeyboardInterrupt` steht im Protokoll nur Lauf 1. 2 echte Läufe ergeben dieselbe `lauf_id`, denselben `status` und dieselben `zeilen`, die Uhrzeiten werden nicht verglichen.
- 1 Copilot-Runde zur Funktion `main` mit Prompt und Antwort im Wortlaut: Von 19 aufgezählten Aussagen sind 18 gemessen (alle 18 stimmen), 1 ist nicht gemessen.
- Zusatz: Seite `mini-scheduler-durchklicken.html` zum Skript (34 Schritte, ohne Netz), im Tagesordner und als bytegleiche Kopie unter `docs/assets/durchklick/`; die Notiz nennt 1 klare und 1 ungenaue Stelle.
- Die Daten des Tages sind erfunden und ohne Personenbezug, deshalb liegen sie im Repository und in Moodle liegt nur das PDF. `mein_lauf_protokoll.csv` entsteht bei jedem Lauf neu und steht in der `.gitignore`.
- Tagesseite `docs/woche3/w03t03.html`, Wochenseite und Modulseite nachgezogen, Plan, 9 Notebook-Abbildungen, die Zeile in der Versionsmatrix und die README-Tabelle.

### Geändert
- 2026-12-16, Nachbesserung nach der Gegenprüfung der Abgabe Runde 2 (0 hohe, 0 mittlere, 1 niedriger Fund, Stand v08, tragfähig): Die Textzelle zu den Proben der 3 Funktionen sagte „Jede Probe verändert eine Kopie einer kleinen Testtabelle“, die Annahme-Probe verändert die Tabelle aber nicht (`probe_1` gibt sie unverändert zurück). Jetzt steht dort „Jede Probe arbeitet mit einer eigenen, frisch gebauten Fassung der Testtabelle“, am Code gelesen stimmt das für alle 5 Proben, denn jede ruft `baue_t0()` neu auf. Dazu steht in der Notiz zu den Proben „(je Probe frisch gebaut)“ hinter „an 1 Testtabelle“, und die Tagesseite nennt den Satz ebenfalls. Alter Wert: „Jede Probe verändert eine Kopie einer kleinen Testtabelle“. Im Notebook sind nur die Textzellen 56 und 58 geändert (Code, Ausgaben und Zell-IDs unverändert, kein neuer Lauf), PDF und Plan sind unverändert.
- 2026-12-16, Gegenprüfung der Abgabe Runde 2 (Stand v07, 0 hohe, 0 mittlere, 1 niedriger Fund): Die 3 Funde der Runde 1 sind behoben, der neue Fund steht in der Zeile darüber.
- 2026-12-16, Nachbesserung nach der Gegenprüfung der Abgabe Runde 1 (0 hohe, 0 mittlere, 3 niedrige Funde, Stand v07, tragfähig): (1) Annahme-Proben zählten als Fehlerproben mit. Die Textzelle zu den Proben der 3 Funktionen sagte „Jede Probe baut den Fehler“, und Tagesseite, Wochenseite, CHANGELOG, PDF und Bauquelle nannten „6 Fehlerproben“ und „Proben mit absichtlich eingebautem Fehler“ für alle Proben. Jetzt steht die Aufteilung aus den gespeicherten Ausgaben da: 6 Proben zu den Cron-Zeilen (5 falsche Zeilen, 1 Annahme-Probe), 5 Proben zu den Funktionen (3 mit eingebautem Fehler, 1 Annahme-Probe, 1 Gegenprobe) und 5 Proben zum Mini-Scheduler (3 mit eingebautem Fehler, 1 Annahme-Probe, 1 mit doppeltem Aufruf ohne Fehler im Job). Im Notebook ist nur der Text der Zelle 56 geändert (Code, Ausgaben und Zell-IDs unverändert, kein neuer Lauf). (2) Das PDF schrieb in der Zeile zum Copilot „1 nicht“, jetzt „1 ist nicht gemessen“. (3) Im Plan fehlten 2 Einheiten, „Abstand 29:59“ heißt jetzt „Abstand 29 Minuten 59 Sekunden“ und „5 Pause plus 1 Job“ heißt „5 Sekunden Pause plus 1 Sekunde Job“, dazu „7 Minuten 8 Sekunden lang“ und „Läufe“ bei den Zahlen der Cron-Fälle. Alter Wert: Zelle 56 mit „Jede Probe baut den Fehler“, „6 Fehlerproben“, „1 nicht“, „Abstand 29:59“, „5 Pause plus 1 Job“. Messwerte unverändert.
- 2026-12-16, Gegenprüfung des Pakets Runde 2 (0 hohe, 0 mittlere, 0 niedrige Funde, Stand v06): keine Änderung. Ergebnis der Runde: tragfähig.
- 2026-12-16, Nachbesserung nach der Gegenprüfung des Pakets Runde 1 zu v05 (0 hohe, 0 mittlere, 2 niedrige Funde, Stand v06, tragfähig): In der Abweichungstabelle stand bei der Zeile „Nachweis“ ein Verweis „wie bei Zelle 26“, der nach der Zählung des Notebooks auf die Cron-Fehlerproben zeigte, und die Beschreibung von v05 in der Versionstabelle behauptete, die Proben hätten bisher nur den Erfolgsfall gezeigt, obwohl v04 schon Fehlerproben zum Mini-Scheduler hatte. Jetzt heißt es „wie bei Vorlagenzelle 26“ und Verweise auf Zellen der Aufgabenstellung heißen „Vorlagenzelle“, die Zeile v05 nennt als neu die Fehlerproben zu den Cron-Zeilen und die Probe mit dem nicht abgefangenen Programmabbruch. Dazu stehen die Zellen zur Zeitumstellung (Erwartung und Notiz) jetzt direkt hinter ihrer Prüfzelle und vor den Fehlerproben, damit Prüfung, Erwartung und Notiz zusammenbleiben. Alter Wert: Fehlerproben und Grenzen der Prüfhilfe zwischen Prüfzelle und Notiz zur Zeitumstellung, Verweis ohne Kennzeichnung. Messwerte unverändert.
- 2026-12-16 (Stand v05, Ergänzungen vom Kurstag): Fehlerproben zu den Cron-Zeilen, Fall 4 und Fall 5 bei den Grenzen der Prüfhilfe, die Probe mit `KeyboardInterrupt` im 2. Lauf (Zeilen „Verpasste Läufe“ und „Stiller Ausfall“ auf das Gemessene begrenzt, „Absturz“ heißt jetzt „Ausnahme im Job“), die Reflexion mit dem Abstand von 6 statt 5 Sekunden, ein Satz zur Seite in der Notiz und die Zeile zu Zeitzone und Fehlerfall der Seite. Alter Wert: 3 Fälle bei den Grenzen, keine Fehlerproben zu den Cron-Zeilen, Satz zum Absturz ohne Probe. Grund: Die Aussage zum Absturz war größer als die Messung, und Prüfungen sollen zeigen, dass sie Falsches abweisen.
- 2026-12-15, Reflexion eingesetzt (Stand v04): Die Reflexion zu den 4 Fallen fehlte im Notebook und steht jetzt in der Textzelle zur Reflexion. Alter Wert: Die Zelle trug nur den Vermerk, dass der Text noch fehlt. Code und Ausgaben unverändert.
- 2026-12-15, Gegenprüfung Runde 3 (0 hohe, 0 mittlere, 0 niedrige Funde, Stand v03): keine Änderung. Ergebnis der Runde: tragfähig.
- 2026-12-15, Nachbesserung nach der Gegenprüfung Runde 2 (0 hohe, 1 mittlerer, 1 niedriger Fund, Stand v03; der erste Start der Runde endete ohne Ergebnis und wurde wiederholt): Die Angabe „Der Prompt wurde 1 Mal gesendet“ stand in 2 Textzellen ohne Beleg in einer gespeicherten Ausgabe. Jetzt steht dort „Angabe zum Ablauf des Chats, außerhalb des Notebooks, keine gespeicherte Ausgabe“. Dazu nennt die Versionstabelle jetzt, dass der neue Lauf alle Zell-IDs erneuert hat. Alter Wert: Angabe ohne Kennzeichnung. Code, Ausgaben und Zell-IDs sind gegenüber v02 unverändert.
- 2026-12-15, Nachbesserung nach der Gegenprüfung Runde 1 (0 hohe, 2 mittlere, 0 niedrige Funde, Stand v02): Eine Zelle verglich die Startzeiten der 2 echten Läufe, obwohl der Text sagt, dass Uhrzeiten nicht verglichen werden, und die README nannte 4 Gesamtlaufzeiten (50, 55, 54 und 56 Sekunden) ohne gespeicherten Beleg. Jetzt vergleicht die Zelle nur `lauf_id`, `status` und `zeilen` über eine Prüfsumme, die README nennt die Dauer als grobe Angabe ohne Messanspruch (knapp 1 Minute, nicht im Notebook gemessen), Zahlen, die nur im Text stehen, sind als außerhalb des Notebooks ermittelt gekennzeichnet, und die Abstände der Starts stehen je Wert in einer Ausgabe. Alter Wert: Vergleich der Startzeiten, 4 Laufzeiten ohne Beleg.

### Stände
Jede Fassung hat 1 Zeile. Die Dateien der Fassungen v01 bis v07 liegen in `versionen/`, die Prüfsummen stehen in der [Versionstabelle](Aufgaben/Woche_3/Tag_03/versionen/VERSIONEN.md). Die Nummer der Dateifassung ist unabhängig vom Git-Tag `w03t03`. Die Zellnummern der Zeilen v01 bis v05 sind die der jeweiligen Fassung.

| Kennung | Datum | Status | Was | Warum |
|---|---|---|---|---|
| v08 | 2026-12-16 | ✅ Live | Notebook mit 90 Zellen, gegenüber v07 nur die Textzellen 56 und 58 geändert (Satz zur Testtabelle der Proben), Code, Ausgaben und Zell-IDs unverändert, kein neuer Lauf; PDF, Plan und README unverändert | Gegenprüfung der Abgabe Runde 2 (1 niedriger Fund, tragfähig). Aktueller Stand und Abgabestand. |
| v07 | 2026-12-16 | 🗄️ Archiviert | Notebook mit 90 Zellen, gegenüber v06 nur die Textzelle 56 geändert (Aufteilung der Proben nach Fehlerprobe, Annahme-Probe und Gegenprobe), Code, Ausgaben und Zell-IDs unverändert, kein neuer Lauf; PDF, Plan und Seiten mit der richtigen Aufteilung der Probenzahlen neu gebaut; README bleibt in der Fassung v06 | Gegenprüfung der Abgabe Runde 1 (3 niedrige Funde, tragfähig). Durch v08 abgelöst, das Notebook liegt als v07 in `versionen/`. |
| v06 | 2026-12-16 | 🗄️ Archiviert | Notebook mit 90 Zellen, vollständig neu ausgeführt, gleiche Messwerte wie v05; Zellen zur Zeitumstellung direkt hinter ihrer Prüfzelle, Verweise auf Zellen der Aufgabenstellung als „Vorlagenzelle“ gekennzeichnet; README nachgezogen | Gegenprüfung Runde 1 zu v05 (2 niedrige Funde, tragfähig). Durch v07 abgelöst, das Notebook liegt als v06 in `versionen/`. |
| v05 | 2026-12-16 | 🗄️ Archiviert | Notebook mit 90 Zellen, vollständig neu ausgeführt: Fehlerproben zu den Cron-Zeilen, Fall 4 und Fall 5, Probe mit `KeyboardInterrupt`, Reflexion mit dem Abstand von 6 Sekunden, Satz zur Seite | Ergänzungen vom Kurstag, Aussage zum Absturz auf eine Ausnahme im Job begrenzt. Durch v06 abgelöst, die Dateien liegen als v05 in `versionen/`. |
| v04 | 2026-12-15 | 🗄️ Archiviert | Notebook mit 87 Zellen, gegenüber v03 nur die Textzelle der Reflexion geändert, README mit der Dauer als grober Angabe | Reflexion eingesetzt, vorher fehlte sie. Durch v05 abgelöst. |
| v03 | 2026-12-15 | 🗄️ Archiviert | Notebook mit 87 Zellen, gegenüber v02 nur je 1 Zusatz in 2 Textzellen, Code und Ausgaben unverändert | Gegenprüfung Runde 2: Die Zahl der Prompt-Sendungen war nicht gekennzeichnet. Durch v04 abgelöst. |
| v02 | 2026-12-15 | 🗄️ Archiviert | Notebook mit 87 Zellen, Vergleich der Startzeiten entfernt, Abstände je Wert ausgegeben, Zahlen nur im Text gekennzeichnet; README ohne Laufzeitmessung | Gegenprüfung Runde 1: Startzeiten verglichen, Gesamtlaufzeit ohne Beleg. Durch v03 abgelöst. |
| v01 | 2026-12-15 | 🗄️ Archiviert | Erstes Notebook mit 87 Zellen und der Startanleitung mit 4 Laufzeiten | Erster Stand der Aufgabe. Durch v02 abgelöst. |

Änderungen nach dem Push bekommen einen Überarbeitungs-Tag `w03t03.1`, `w03t03.2` und so weiter, dazu hier unter „Geändert“ eine datierte Zeile mit Was, Warum, altem Wert und Commit. Ein gepushter Tag wird nie verschoben, es gibt kein `amend` und kein `reset`.

Belege: [Versionen mit SHA256](Aufgaben/Woche_3/Tag_03/versionen/VERSIONEN.md), [Notebook](Aufgaben/Woche_3/Tag_03/Woche3_Tag3.ipynb), [Skript](Aufgaben/Woche_3/Tag_03/mini_scheduler.py), [Tagesseite](docs/woche3/w03t03.html).

## w03t02 (2026-12-15)

Status: ✅ Live, abgegeben am Di 15.12.2026. Dieser Eintrag führt alle Stände v01 bis v08, der jüngste zuerst.

### Neu
- Der April-Abzug: Die Bestellungen vom April werden von einer Übungs-API abgeholt. Die Funktion `hole_alle_seiten(hole_seite, warte)` holt Seite für Seite, bis `naechste_seite` `None` ist, prüft den Status vor `.json()`, wartet bei 429 die Zeit aus `Retry-After` und holt dieselbe Seite noch einmal, höchstens 5 Versuche je Seite. Der echte Abzug braucht 6 Anfragen (1 mal 429 bei Seite 4, 1 Sekunde gewartet) und sammelt 112 Datensätze. Die Tabelle hat 112 Zeilen, `meta` nennt 111: Die Bestellung 4050 steht doppelt (Seite 2 und 3). Entfernt wird nur die exakte Kopie, danach stimmen Zeilenzahl und eindeutige Nummern, und `pruefe_vertrag` erzwingt das im Code.
- Roh-Artefakt `01_ingest.parquet` (111 Zeilen, 7 Spalten, 4 Bestellungen ohne Adresse bleiben leer) und Protokoll `01_ingest_protokoll.json` mit 16 statt 13 Feldern (zusätzlich `ablauf`, `gewartet_sekunden`, `pruefsumme_export`), geschrieben über eine Hilfsdatei und `os.replace`.
- Die Funktion ist an einer Attrappe ohne Server geprüft: Handwahrheit vorher notiert (4 Anfragen, 1 mal 429, 6 Datensätze, `warte(1)` genau 1 Mal), dazu Dauer-429 (5 Anfragen, 4 mal `warte`, `RuntimeError`) und der Zähler je Seite. Ein Vergleich mit 0 statt `None` ist gemessen: `while seite != 0` endet nie von selbst (Notbremse nach 12 Anfragen), `while seite > 0` gibt nach 4 Anfragen einen `TypeError`.
- 8 Proben mit vorab notierter Erwartung (6 absichtliche Fehler, Dauer-429, ein unveränderter Abzug, der angenommen wird), alle 8 treffen ein. Probe 5 zeigt zusätzlich die halb geschriebene Protokolldatei und den Fehler beim Zurücklesen.
- 2 Abzüge ab leerem Ordner ergeben dieselbe Prüfsumme des Exports (`d865100b…`) und denselben Vergleich der vollen Tabellen ohne Rundung. 35 Proben zur Prüfsumme (jede mit vorab notierter Erwartung) zeigen, was sie sieht und was nicht; in diesen Proben blieben 5 Arten von Unterschieden verborgen, andere Unterschiede sind nicht geprüft.
- Datenschutz-Beleg (0 Adressen im Protokoll und im Notebook, alle 35 Adressen der Übungsdaten auf `example.org` und `example.net`) und eine Messzeile zu Zugangsschlüsseln (`.env` in der `.gitignore`, 5 Muster mit Positivprobe, 0 Treffer).
- 1 Copilot-Runde mit Prompt und Antwort im Wortlaut: Von 17 aufgezählten Aussagen sind 16 gemessen (alle 16 stimmen), 1 ist nicht gemessen. Der 1. Versuch lieferte nur Werkzeugaufrufe als Text.
- Zusatz: Seite `einsammel-schleife-durchklicken.html` zur Funktion (66 Schritte, ohne Netz): 2 Sprechblasen mussten berichtigt werden. Die Seite liegt im Tagesordner und als bytegleiche Kopie unter `docs/assets/durchklick/`, damit die Tagesseite sie direkt öffnet.
- `artefakte/01_ingest.parquet` enthält E-Mail-Adressen und liegt nicht im Repository, sondern in der Moodle-Abgabe. Die Übungsdaten `api_bestand_april.csv` liegen ebenfalls nicht im Repository und werden laut Aufgabe nicht abgegeben. Im Repository stehen das Notebook, das Protokoll (ohne Adresse), die Zeilenzahl, die Prüfsumme des Exports und der Weg, die Dateien an ihren Platz zu legen. `.gitignore` schließt `api_bestand_april.csv`, das Roh-Artefakt, `laufreste/` und `von_null/` aus.
- Tagesseite `docs/woche3/w03t02.html`, Wochenseite und Modulseite nachgezogen, Plan, 8 Notebook-Abbildungen und die Zeile in der Versionsmatrix.

### Geändert
- 2026-12-15, Nachbesserung nach der Gegenprüfung Runde 1 (0 hohe, 1 mittlerer, 2 niedrige Funde, Stand v02): Die Prüfsumme des Exports unterschied einen fehlenden Wert nicht von einem leeren Text, weil `to_csv` beide als leeres Feld schrieb. Jetzt steht ein fehlender Wert als `<fehlt>` im Export, die erste Zeile nennt die Art jeder Spalte, sortiert wird nach allen Spalten, und die Aussagen zur Prüfsumme sind auf gemessene Proben begrenzt. Dazu die Messung der Aussage zu Regel 5 in der Copilot-Bilanz (zu weit gefasst mit „außer 200“, gemessen ist „außer 200 und 429“) und Kennungen in den Kommentarzeilen der `.gitignore`. Alter Wert: Prüfsumme `fb7cd387409d…`, jetzt `d865100b9c8e…` (die Daten sind dieselben, nur die Darstellung des Exports ist eine andere).
- 2026-12-15, Nachbesserung 2 (Ergänzungen vom Kurstag, Stand v03): Probe 5 zeigt die halb geschriebene Protokolldatei, `schreibe_protokoll` (Hilfsdatei, dann `os.replace`) steht im echten Code, 1 Satz zu gepushten Zugangsschlüsseln, 4 Klarstellungen (nur die exakte Kopie wird entfernt, das Ende der Seiten ist `None`, längere Wartepausen kommen laut Kursplan in Woche 4, belegt sind Anzahl und eindeutige Nummern, nicht jeder Wert), Reflexion eingefügt. Alter Wert: Probe 5 ohne die halbe Datei, das Protokoll direkt in die Zieldatei geschrieben. Die Prüfsumme blieb `d865100b9c8e…`.
- 2026-12-15, Nachbesserung nach der Gegenprüfung Runde 2 (1 mittlerer Fund, Stand v04): Die Grenzaussage zur Prüfsumme war nicht vollständig: `float_format` rundete jede Gleitkommaspalte, auch `menge`, und eine Zahl in einer Textspalte sah wie derselbe Text aus. Jetzt prüft `pruefe_typrahmen` vor dem Export einen festen Typrahmen und bricht mit `ValueError` und dem Spaltennamen ab, die Proben zur Prüfsumme wachsen von 12 auf 32. Alter Wert: Export ohne festen Typrahmen, 12 Proben. Die Prüfsumme der Abzüge blieb `d865100b9c8e…`.
- 2026-12-15, Nachbesserung nach der Gegenprüfung Runde 3 (1 mittlerer Randfall, Stand v05): Eine ganz leere Textspalte als `float64` bestand den Typrahmen, ihre Prüfsumme unterschied sich aber von der einer leeren `object`-Spalte. Jetzt verlangt der Typrahmen für die 4 Textspalten auch den Spaltentyp Text, und die Grenzaussage nennt nur noch, was in den Proben verborgen blieb, ohne Vollständigkeit zu behaupten. Alter Wert: 32 Proben, Aufzählung der verborgenen Unterschiede als allgemeine Aussage; jetzt 35 Proben. Die Prüfsumme der Abzüge blieb `d865100b9c8e…`.
- 2026-12-15, Nachbesserung 5 (Stand v06): Der Textabschnitt zur Abweichung bei der Abgabe im Notebook und die Tages-README sagten, die Übungsdaten `api_bestand_april.csv` lägen in der Moodle-Abgabe. Laut Aufgabe werden sie nicht abgegeben, in Moodle liegt nur das Roh-Artefakt `01_ingest.parquet`. Jetzt steht das so im Text, dazu in der Tages-README der Weg, die Dateien an ihren Platz zu legen. Alter Wert: Text mit den Übungsdaten in der Moodle-Abgabe. Code, Ausgaben, Durchklick-Seite und die Prüfsumme der Abzüge (`d865100b…`) sind unverändert.
- 2026-12-15, Nachbesserung nach der Gegenprüfung Runde 4 (0 hohe, 1 mittlerer, 0 niedrige Funde, Stand v07): Die Abgabeschritte der Aufgabe legten beide Dateien aus `artefakte` ins Repository. Jetzt steht in der Textzelle „Abgabe“ davor, dass das Roh-Artefakt nur in die Moodle-Abgabe kommt, und die Checkliste nennt für das Repository nur das Protokoll. Alter Wert: Abgabeschritte und letzter Punkt der Checkliste im Wortlaut der Aufgabe, mit beiden Dateien im Repository. Code, Ausgaben und die Prüfsumme der Abzüge (`d865100b…`) sind unverändert.
- 2026-12-15, Gegenprüfung Runde 5 (0 hohe, 0 mittlere, 0 niedrige Funde, Stand v07): keine Änderung. Ergebnis der Runde: tragfähig.
- 2026-12-15: Die Durchklick-Seite liegt jetzt als bytegleiche Kopie (SHA256 `f8260b43…`) unter `docs/assets/durchklick/einsammel-schleife-durchklicken.html`, die Tagesseite verlinkt sie direkt, der Link auf den Quelltext in GitHub bleibt zusätzlich. Alter Wert: Die Tagesseite verwies nur auf den Quelltext der Seite in GitHub, geöffnet werden konnte sie erst nach dem Herunterladen. Grund: Die Seite soll sich im Browser direkt durchklicken lassen.
- 2026-12-15: README der Repo-Wurzel, Satz zu den Kursdaten. Alter Wert: „Alle Namen und Adressen in den Kursdaten sind erfunden (`@example.com`).“ Jetzt: „Laut den Kursunterlagen sind Namen und Adressen in den Kursdaten erfunden. In Woche 3 Tag 2 liegen alle 35 Adressen auf den reservierten Domains `example.org` und `example.net`.“ Grund: Die Zeile behauptete mehr, als gemessen ist (Tag 2 liegt auf `example.org` und `example.net`, nicht auf `example.com`).
- 2026-12-15, Nachbesserung nach der Gegenprüfung der ganzen Abgabe Runde 1 (0 hohe, 1 mittlerer, 3 niedrige Funde): Die Tagesseite sagte im Kopf von Kapitel 3 „17 Aussagen gemessen“ und im Text „misst die nächste Zelle jede Aussage der Antwort“. Gemessen sind 16 von 17 aufgezählten Aussagen, so steht es jetzt an beiden Stellen. Dazu war die Aufzählung zur Prüfsumme im Abschnitt „Grenzen“ doppelt, und die Modulseite nannte W03T01 als aktuellen Stand. Beides ist berichtigt. Die Zählung der 66 Schritte der Durchklick-Seite bleibt als Messung außerhalb des Notebooks gekennzeichnet. Notebook und PDF sind unverändert.
- 2026-12-15, Nachbesserung nach der Gegenprüfung der ganzen Abgabe Runde 2 (0 hohe, 1 mittlerer, 1 niedriger Fund, Stand v08): Notebook (Zelle 68) und Tagesseite (Kapitel 8 und 9) sagten „Eine Prüfsumme belegt Gleichheit“. Der eigene Gegenbeleg zeigt die Grenze: Ein Preis plus 0,001 ändert die Prüfsumme nicht, der volle Vergleich sieht ihn. Jetzt steht dort, dass gleiche Prüfsummen denselben Export zeigen und der zusätzliche Vergleich die vollen Tabellen prüft. Dazu hieß es auf Tagesseite und Wochenseite „8 Proben mit absichtlichem Fehler“, es sind 6 absichtliche Fehler, Dauer-429 und ein unveränderter Abzug. Code, Ausgaben und PDF sind unverändert.

### Stände
Jede Fassung hat 1 Zeile. Die Dateien der Fassungen v01 bis v07 liegen in `versionen/`, die Prüfsummen stehen in der [Versionstabelle](Aufgaben/Woche_3/Tag_02/versionen/VERSIONEN.md). Die Nummer der Dateifassung ist unabhängig vom Git-Tag `w03t02`. Die Versionstabelle des Tages führt v08 als live.

| Kennung | Datum | Status | Was | Warum |
|---|---|---|---|---|
| v08 | 2026-12-15 | ✅ Live | Notebook mit 91 Zellen, gegenüber v07 nur 1 Satz in der Einleitung zu den Belegen geändert, Code und Ausgaben unverändert | Der Satz zur Prüfsumme war weiter gefasst als die Messung. Aktueller Stand und Abgabestand. |
| v07 | 2026-12-15 | 🗄️ Archiviert | Notebook mit 91 Zellen, gegenüber v06 nur die Textzellen „Abgabe“ und „Checkliste“ geändert, Code und Ausgaben unverändert | Die Abgabeschritte der Aufgabe legten beide Dateien aus `artefakte` ins Repository. Gegenprüfung Runde 5 ohne Funde (tragfähig). Durch v08 abgelöst, das Notebook liegt als v07 in `versionen/`. |
| v06 | 2026-12-15 | 🗄️ Archiviert | Notebook mit 91 Zellen und Tages-README, gegenüber v05 nur der Text zur Abweichung bei der Abgabe berichtigt, Code und Ausgaben unverändert | Der Text nannte die Übungsdaten als Teil der Moodle-Abgabe. Durch v07 abgelöst, die Dateien liegen als v06 in `versionen/`. |
| v05 | 2026-12-15 | 🗄️ Archiviert | Notebook mit 91 Zellen, Typrahmen mit Spaltentyp Text, 35 Proben zur Prüfsumme, Grenzaussage auf die Proben begrenzt, README des Tages angepasst | Eine ganz leere Textspalte als `float64` bestand den Typrahmen. Vollständig neu ausgeführt. Durch v06 abgelöst, die Dateien liegen als v05 in `versionen/`. |
| v04 | 2026-12-15 | 🗄️ Archiviert | Notebook mit festem Typrahmen vor dem Export und 32 Proben zur Prüfsumme | Die Grenzaussage der Prüfsumme war nicht vollständig. Durch v05 abgelöst, die Dateien liegen als v04 in `versionen/`. |
| v03 | 2026-12-15 | 🗄️ Archiviert | Notebook mit Probe 5 (halbe Protokolldatei), `schreibe_protokoll`, 4 Klarstellungen, Satz zum Schlüssel, Reflexion | Ergänzungen vom Kurstag. Durch v04 abgelöst. |
| v02 | 2026-12-15 | 🗄️ Archiviert | Notebook mit 91 Zellen, Export mit Art der Spalten und `<fehlt>`, 12 Proben zur Prüfsumme | Fehlender Wert und leerer Text ergaben dieselbe Prüfsumme. Durch v03 abgelöst. |
| v01 | 2026-12-15 | 📝 Entwurf | Erstes Notebook mit 87 Zellen und der Prüfsumme über `to_csv` ohne eigene Darstellung fehlender Werte | Erster Stand des Abzugs. Durch v02 abgelöst. |

Änderungen nach dem Push bekommen einen Überarbeitungs-Tag `w03t02.1`, `w03t02.2` und so weiter, dazu hier unter „Geändert“ eine datierte Zeile mit Was, Warum, altem Wert und Commit. Ein gepushter Tag wird nie verschoben, es gibt kein `amend` und kein `reset`.

Belege: [Versionen mit SHA256](Aufgaben/Woche_3/Tag_02/versionen/VERSIONEN.md), [Notebook](Aufgaben/Woche_3/Tag_02/Woche3_Tag2.ipynb), [Protokoll des Abzugs](Aufgaben/Woche_3/Tag_02/artefakte/01_ingest_protokoll.json), [Tagesseite](docs/woche3/w03t02.html).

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
