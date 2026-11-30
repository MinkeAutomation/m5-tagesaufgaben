# Versionsmatrix m5-tagesaufgaben

Je abgegebenem Kurstag eine Zeile. Die Spalte Version trägt die Kennung des Kurstags `wNNtMM` (Woche, Tag), dieselbe Kennung steht im [CHANGELOG](../CHANGELOG.md), auf der Tagesseite und als Git-Tag. Jede Zelle ist ein Link auf eine Datei im Repository oder ein Satz „gab es nicht: <Grund>“. Stand: w01t01 vom 30.11.2026.

In Modul 5 ist das Ergebnis eines Kurstags ein Notebook mit sichtbaren Ausgaben, kein Workflow. Das Notebook steht deshalb dort, wo in einem Workflow-Projekt der Export stünde, und die Prüfungen liegen als Prüfzellen im Notebook statt in einer eigenen Testtabelle. Die Prüfsumme der Datendatei steht vollständig in `Woche_N/Daten/PRUEFSUMMEN.sha256`, hier die ersten 12 Zeichen.

| Version | Datum | Thema | Notebook (statt Workflow-Export) | Daten (Datei, SHA256 kurz) | Prüfungen im Notebook (statt Testtabelle) | Plan | Tagesseite | Git-Tag |
|---|---|---|---|---|---|---|---|---|
| w01t01 | 30.11.2026 | Einrichtung und erstes Profil einer CSV-Datei | [Woche1_Tag1.ipynb](../Woche_1/Notebooks/Woche1_Tag1.ipynb), Einrichtung: [Woche1_Tag1_Einrichtung.ipynb](../Woche_1/Notebooks/Woche1_Tag1_Einrichtung.ipynb) | [kickoff_bestellungen.csv](../Woche_1/Daten/kickoff_bestellungen.csv), `8c3db0b180d2` ([Prüfsummen](../Woche_1/Daten/PRUEFSUMMEN.sha256)) | 7, je mit sichtbarer Ausgabe ([Notebook](../Woche_1/Notebooks/Woche1_Tag1.ipynb)) | [plan-w01t01-v01.png](plan/plan-w01t01-v01.png) ([Excalidraw](plan/plan-w01t01-v01.excalidraw)) | [w01t01.html](w01t01.html) | [w01t01](https://github.com/MinkeAutomation/m5-tagesaufgaben/tree/w01t01) |

Der Dateiname des Plans endet auf die Fassungsnummer des Plans (`plan-wNNtMM-vNN.png`). `v01` ist die erste Fassung des Plans zum Kurstag w01t01, keine eigene Version des Repositorys.
