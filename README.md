# m5-tagesaufgaben

Tägliche Aufgaben aus Modul 5 „KI-Datenintegration, Pipeline-Automatisierung & Governance“ (Syntax Institut, Kurs KI_DPG_26-02, Start 30.11.2026). Je Kurstag ein Jupyter Notebook mit sichtbaren Ausgaben und eine Tagesseite, je Woche eine Wochenseite. Die Daten in den Aufgaben sind erfunden, die Mailadressen darin enden auf `example.com`.

**Stand 30.11.2026: Woche 1 Tag 1 abgegeben.**

## In 2 Minuten

1. [Modulseite](https://minkeautomation.github.io/m5-tagesaufgaben/): alle Wochen von Modul 5 auf einen Blick
2. [Woche 1](https://minkeautomation.github.io/m5-tagesaufgaben/woche1.html): die 5 Kurstage der Woche und die Abgabe-PDFs
3. [Tag 1 (W01T01)](https://minkeautomation.github.io/m5-tagesaufgaben/w01t01.html): erstes Profil einer CSV-Datei, 7 Auffälligkeiten mit Beleg
4. [Notebook Woche1_Tag1.ipynb](Woche_1/Notebooks/Woche1_Tag1.ipynb): dieselbe Datei wie in der Abgabe, mit allen Ausgaben
5. [CHANGELOG](CHANGELOG.md): was sich an welchem Tag geändert hat; Dateien je Stand in der [Versionsmatrix](docs/versionsmatrix.md)

## Tage

| Woche | Tag | Datum | Status | Thema | Notebook | Tagesseite |
|---|---|---|---|---|---|---|
| 1 | 1 | Mo 30.11.2026 | ✅ abgegeben | Einrichtung und erstes Profil einer CSV-Datei | [Woche1_Tag1.ipynb](Woche_1/Notebooks/Woche1_Tag1.ipynb), Einrichtung: [Woche1_Tag1_Einrichtung.ipynb](Woche_1/Notebooks/Woche1_Tag1_Einrichtung.ipynb) | [W01T01](https://minkeautomation.github.io/m5-tagesaufgaben/w01t01.html) |
| 1 | 2 | Di 01.12.2026 | ⏳ folgt | folgt | folgt | folgt |
| 1 | 3 | Mi 02.12.2026 | ⏳ folgt | folgt | folgt | folgt |
| 1 | 4 | Do 03.12.2026 | ⏳ folgt | folgt | folgt | folgt |
| 1 | 5 | Fr 04.12.2026 | ⏳ folgt | folgt | folgt | folgt |

Status: ✅ abgegeben, 🧪 in Arbeit, ⏳ folgt.

## Aufbau

```
m5-tagesaufgaben/
  README.md                  diese Seite, mit der Tagestabelle
  CHANGELOG.md               je Kurstag ein Eintrag (Kennung wNNtMM)
  LICENSE                    nur Lesen erlaubt, Kursmaterial Dritter ausgenommen
  requirements.txt           feste Versionen der Arbeitsumgebung
  Woche_1/
    Daten/                   Datendateien des Kurses, unverändert, mit PRUEFSUMMEN.sha256
    Notebooks/               ein Notebook je Kurstag, Name WocheN_TagM.ipynb
  docs/                      GitHub Pages
    index.html               Modulseite mit 1 Kachel je Woche
    woche1.html              Wochenseite Woche 1
    w01t01.html              Tagesseite (wNNtMM.html), mit Knopf „Als PDF speichern“
    assets/doku.css          gemeinsame Gestaltung, auch für den Druck
    bilder/                  Bildschirmfotos zu den Tagen
    plan/                    Datenfluss-Plan je Tag (Excalidraw und PNG)
    versionsmatrix.md        je Kurstag Notebook, Daten, Prüfungen, Plan, Tagesseite, Git-Tag
```

Jede weitere Woche bekommt einen eigenen Ordner `Woche_N` und eine eigene Wochenseite `docs/wocheN.html`. Pfade ohne Leerzeichen, damit sie auch auf der Kommandozeile ohne Anführungszeichen funktionieren.

Je Kurstag markiert 1 Git-Tag `wNNtMM` den abgegebenen Stand. Am Ende jeder Woche kommt der Git-Tag `wNN` mit einem Release dazu, an dem die Abgabe-PDFs der Woche hängen.

## Notebooks lokal starten

Voraussetzung ist Python 3. Einmal im Repo-Ordner:

```
python -m venv .venv
.venv\Scripts\activate          (macOS oder Linux: source .venv/bin/activate)
pip install -r requirements.txt
jupyter lab
```

JupyterLab öffnet sich im Browser. Dann das Notebook unter `Woche_1/Notebooks/` öffnen und alle Zellen der Reihe nach laufen lassen (Menü *Kernel*, *Restart Kernel and Run All Cells*). Die erste Code-Zelle sucht die CSV-Datei neben dem Notebook und sonst in `../Daten/`, deshalb läuft das Notebook im Repo und auch als einzelne Datei mit der CSV daneben.

## Umgang mit den Daten

- Rohdaten bleiben unverändert. Die Dateien unter `Woche_N/Daten/` liegen so, wie der Kurs sie ausgegeben hat; ihre Prüfsummen stehen in `Woche_N/Daten/PRUEFSUMMEN.sha256`. Abgeleitete Daten erzeugt das Notebook, oder sie liegen getrennt unter `Woche_N/Daten/abgeleitet/`.
- CSV-Dateien nie mit Excel bearbeiten. Excel stellt beim Speichern Trennzeichen, Zeichenkodierung und Dezimalzeichen nach der eigenen Ländereinstellung um. Die Fehler in den Aufgabendateien sind Absicht. Zum Ansehen die Datei in JupyterLab mit der rechten Maustaste anklicken und im Menü *Open With* den *Editor* wählen.

## Arbeitsweise

Copilot (Claude) hilft nach einem festen Ablauf: Aufgabe, Prompt mit ein paar Zeilen der Daten, Vorschlag, Prüfen an der ganzen Datei, Übernehmen oder Korrigieren. Der Copilot sieht immer nur einen kleinen Ausschnitt, die vollständige Datei bleibt im Notebook. Jede Aussage des Copiloten gilt als These, bis eine Ausgabe im Notebook sie bestätigt.

## Lizenz

Öffentlich zum Lesen und Lernen, jede andere Nutzung nur nach Absprache. Aufgabenstellungen, Notebook-Vorlagen und Datendateien des Kurses fallen nicht darunter. Einzelheiten in [LICENSE](LICENSE).
