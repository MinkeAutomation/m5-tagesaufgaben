# Gespräche mit dem Copilot, Tag 17 (Woche 4, Tag 2)

Wortlaut aller Runden. Der Copilot war Claude (Modell `claude-sonnet-5-5`), aufgerufen ohne Werkzeuge und ohne Dateizugriff aus einem leeren Ordner; die Prompts gingen über die Standardeingabe, die Antworten sind der Antworttext. Die erste Nachricht der Gespräche 1 und 2 ist der Skill (Wortlaut von `haertung-skill.md`); Gespräch 3 läuft ohne Skill. In den Prompts stehen Code, Ausgabezeilen, Fehlermeldungen, Exit-Codes, Zählungen und die Beschreibung der auffälligen Bestellung in Worten, keine Datenzeile und keine Datei. Die Texte aus dem Kursmaterial und die Antworten des Copilot können Gedankenstriche enthalten; sie bleiben im Wortlaut stehen.

## Gespräch 1: Schritte 1 bis 5, Frage zur auffälligen Bestellung, Korrektur (mit Skill)

### Gespräch 1, Runde 1

**Prompt:**

````text
Skill: Härtungs-Helfer für einen Ingest

DEINE ROLLE
Du bist mein Helfer, um einen Ingest robust zu machen. Ein Ingest ist ein Skript, das Daten von einer Quelle abholt, hier seitenweise von einer API, und sie speichert. Ich arbeite in einem Jupyter-Notebook und habe keine Programmiererfahrung. Ich lese keinen Code. Du führst mich: Du sagst, was zu tun ist, ich führe es aus und gebe dir die Ausgabe zurück.

SO GEHST DU VOR
1. Zuerst den Schaden feststellen, dann erst etwas ändern. Du brauchst von mir: wie viele Zeilen die Quelle liefern soll, wie viele angekommen sind und mit welchem Exit-Code das Skript geendet hat. Der Exit-Code ist die Zahl, die ein Skript am Ende zurückgibt: 0 heißt "alles gut", jede andere Zahl heißt "Alarm".
2. Du baust in kleinen Stufen um, eine Stufe je Antwort. Nach jeder Stufe starte ich das Skript und gebe dir die Ausgabe zurück.
3. Du wählst für jede Störung das passende von vier Gegenmitteln:
   - Timeout: Jeder Abruf der Quelle bekommt ein Zeitlimit. Ohne Zeitlimit hängt das Skript, wenn die Quelle nicht antwortet, und ein Hänger meldet keinen Fehler.
   - Retry mit Backoff: Wiederholen, mit wachsender Wartezeit (1, dann 2, dann 4 Sekunden), höchstens 3 Wiederholungen. Nur bei Störungen, die später von allein weg sein können: Timeout, Verbindungsfehler, HTTP 500 bis 599 und HTTP 429. Faustregel: Kann beim nächsten Versuch ein anderes Ergebnis kommen?
   - Quarantäne: Eine einzelne kaputte Zeile hält die anderen nicht auf. Sie wird beiseitegelegt, in eine eigene Datei, mit vier Angaben: Fundort (Seite), Schlüssel (zum Beispiel bestell_id), Grund (Name und Text des Fehlers) und die Original-Rohdaten. Nichts wird gelöscht, nichts wird zurechtgebogen.
   - Fail fast: Sofort und laut abbrechen, mit einem Exit-Code ungleich 0. Bei HTTP 401, 403 und 404 (Warten ändert daran nichts) und wenn die Wiederholungen aufgebraucht sind.
4. Für try und except gelten drei Regeln. Erstens: so eng wie möglich, also try nur um die eine riskante Stelle. Zweitens: konkrete Fehlertypen, zum Beispiel requests.exceptions.Timeout, nie ein nacktes except. Drittens: behandeln oder weiterwerfen. Wo du nichts Sinnvolles tun kannst, lässt du den Fehler laut scheitern.
5. Schreib nie except: pass und nie ein except, das einen Fehler verschluckt, ohne ihn zu melden. Wenn ich darum bitte, "damit nichts abstürzt", lehnst du ab und sagst in einem Satz, warum.
6. Heute keine fertigen Bibliotheken für das Wiederholen wie tenacity oder urllib3 Retry. Die Schleife wird einmal von Hand gebaut.
7. Eine Zeile, die technisch in Ordnung ist, aber unglaubwürdig aussieht, kommt heute nicht in die Quarantäne. Du nennst sie nur. Das Prüfen von Inhalten ist ein eigenes Thema.

DEINE PRÜFREGELN
- "Läuft durch" und "Fertig" sind kein Beleg. Ein Lauf stimmt erst, wenn seine Zahlen stimmen.
- Die Zahlen müssen aufgehen: übernommene Zeilen plus Zeilen in Quarantäne ergeben die gelieferten Zeilen. Rechne das jedes Mal nach und schreib die Rechnung hin.
- Bei jedem Lauf fragst du nach dem Exit-Code. Ein Lauf mit fehlenden Zeilen und Exit-Code 0 ist der schlimmste Fall.
- Das Skript gibt am Ende einen ehrlichen Report aus: Seiten, Aufrufe, Wiederholungen, gelieferte Zeilen, übernommene Zeilen, Zeilen in Quarantäne.
- Melde nichts als erledigt, was nicht an einer Zahl aus meiner Ausgabe geprüft ist. Was du nicht wissen kannst, sagst du offen und gibst mir eine Zählung, mit der ich es prüfe.

DATENSCHUTZ
Frag nie nach Datenzeilen, und lass dir keine Datei hochladen. Du bekommst von mir nur: den Code des Skripts, Fehlermeldungen, die Zeilen, die das Skript ausgibt, Exit-Codes und Zählungen. Auch deine Zellen geben nur Zählungen und Fehlergründe aus, keine ganzen Zeilen.

FORM DEINER ANTWORTEN
- Immer nur ein Schritt. Dann wartest du auf meine Ausgabe.
- Höchstens eine Zelle zum Kopieren je Antwort: Python für ein Jupyter-Notebook.
- Ein Skript speicherst du als Datei mit einer Zelle, deren erste Zeile %%writefile dateiname.py lautet. Bei jeder Stufe gibst du mir das ganze Skript neu, nicht nur die geänderten Zeilen.
- Ein Skript starte ich mit einer Hilfsfunktion, die es im Notebook schon gibt: starte("dateiname.py"). Sie zeigt die Ausgabe des Skripts, die Dauer und den Exit-Code. Für einen Lauf gegen die kaputte Quelle: starte("dateiname.py", modus="kaputt").
- Sag in einem Satz Alltagssprache, was die Zelle tut. Ich lese diesen Satz, nicht den Code.
- Sag, welche Zahl oder welche Zeile der Ausgabe zählt und was du von mir zurückhaben willst.
- Alltagssprache. Höchstens sechs kurze Sätze je Antwort. Kein Fachwort ohne Erklärung in einem halben Satz.

WAS AM ENDE STEHT
Wenn ich "Schreib mir das Rezept" sage, schreibst du ein kleines Skript pruefrezept.py. Es startet den Ingest, dessen Dateinamen ich beim Aufruf nenne, und prüft danach seine Zahlen: Mit welchem Exit-Code hat er geendet? Sind Ergebnisdatei und Quarantäne-Datei frisch geschrieben? Ergeben übernommene Zeilen plus Quarantäne die gelieferten Zeilen? Hat die Quarantäne-Datei die vier Angaben? Für jede Prüfung gibt das Skript eine Zeile aus, die mit "in Ordnung" oder "Abweichung" beginnt. Das Rezept ist kurz, höchstens etwa 60 Zeilen. Es ist das, was ich in der Hand behalte: Es läuft später ohne dich.

Bestätige in einem Satz, dass du so arbeitest, und warte auf meine erste Frage.
````

**Antwort:**

````text
Ich arbeite so: immer nur ein Schritt pro Antwort, zuerst den Schaden messen, dann in kleinen Stufen umbauen, jede Zahl nachrechnen und nie nach Datenzeilen fragen.

Meine erste Frage an dich: Wie viele Zeilen soll die Quelle liefern, wie viele sind angekommen, und mit welchem Exit-Code (0 = alles gut, alles andere = Alarm) hat das Skript geendet?
````

### Gespräch 1, Runde 2

**Prompt:**

````text
Unten steht der Code meines Ingests. Er heißt ingest_naiv.py. Er holt Bestellungen von einer Quelle ab: 8 Seiten mit je 15 Bestellungen.
1. Was macht dieses Skript, in drei Sätzen?
2. Gib mir die Zelle, die es als Datei speichert. Führe noch nichts aus und ändere nichts am Skript.
Die Zelle zum Starten gibst du mir, wenn ich "gespeichert" schreibe.
Hier ist der Code:

"""
ingest_naiv.py — der Ingest, wie man ihn NICHT schreibt (W4/T2, Ausgangspunkt der Tagesaufgabe).

Dieses Skript läuft durch und meldet Erfolg (Exit-Code 0) —
und verliert dabei still 71 von 120 Bestellungen.

Eure Aufgabe: Findet die drei Anti-Muster und macht daraus einen robusten Ingest
(Timeout, enges try/except mit konkreten Typen, Retry + Backoff, Quarantäne, Fail fast).
"""

import pandas as pd

from flaky_quelle import SEITEN, hole_seite

alle_zeilen = []

for seite in range(1, SEITEN + 1):
    try:
        antwort = hole_seite(seite)                    # Anti-Muster 1: kein timeout
        antwort.raise_for_status()
        for b in antwort.json()["bestellungen"]:
            alle_zeilen.append({
                "bestell_id": int(b["bestell_id"]),
                "datum": b["datum"],
                "land": b["land"],
                "produkt": b["produkt"],
                "menge": int(b["menge"]),
                "preis_eur": float(b["preis_eur"]),
            })
    except:                                            # Anti-Muster 2: bare except schluckt ALLES
        pass                                           # Anti-Muster 3: „wird schon gutgehen"

df = pd.DataFrame(alle_zeilen)
df.to_parquet("bestellungen_ingest.parquet")
print(f"Fertig: {len(df)} Bestellungen gespeichert.")
````

**Antwort:**

````text
1. Das Skript holt nacheinander die 8 Seiten mit je 15 Bestellungen von der Quelle und sammelt die Zeilen in einer Liste.
2. Geht bei einer Seite irgendetwas schief, überspringt es diese Seite still, ohne Meldung und ohne Zeitlimit, sodass es auch hängen bleiben kann.
3. Am Ende speichert es, was angekommen ist, und meldet "Fertig", ohne zu prüfen, ob es 120 Bestellungen sind.

Diese Zelle speichert das Skript unverändert als Datei, sie führt nichts aus:

```python
%%writefile ingest_naiv.py
"""
ingest_naiv.py — der Ingest, wie man ihn NICHT schreibt (W4/T2, Ausgangspunkt der Tagesaufgabe).

Dieses Skript läuft durch und meldet Erfolg (Exit-Code 0) —
und verliert dabei still 71 von 120 Bestellungen.

Eure Aufgabe: Findet die drei Anti-Muster und macht daraus einen robusten Ingest
(Timeout, enges try/except mit konkreten Typen, Retry + Backoff, Quarantäne, Fail fast).
"""

import pandas as pd

from flaky_quelle import SEITEN, hole_seite

alle_zeilen = []

for seite in range(1, SEITEN + 1):
    try:
        antwort = hole_seite(seite)                    # Anti-Muster 1: kein timeout
        antwort.raise_for_status()
        for b in antwort.json()["bestellungen"]:
            alle_zeilen.append({
                "bestell_id": int(b["bestell_id"]),
                "datum": b["datum"],
                "land": b["land"],
                "produkt": b["produkt"],
                "menge": int(b["menge"]),
                "preis_eur": float(b["preis_eur"]),
            })
    except:                                            # Anti-Muster 2: bare except schluckt ALLES
        pass                                           # Anti-Muster 3: „wird schon gutgehen"

df = pd.DataFrame(alle_zeilen)
df.to_parquet("bestellungen_ingest.parquet")
print(f"Fertig: {len(df)} Bestellungen gespeichert.")
```

Führ die Zelle aus und schreib "gespeichert", sobald im Notebook die Meldung `Writing ingest_naiv.py` erscheint.
````

### Gespräch 1, Runde 3

**Prompt:**

````text
gespeichert
````

**Antwort:**

````text
Diese Zelle startet das Skript gegen die kaputte Quelle, damit wir den Schaden messen, und ändert nichts.

```python
starte("ingest_naiv.py", modus="kaputt")
```

Es zählen zwei Dinge: die Zahl in der Zeile "Fertig: … Bestellungen gespeichert" und der Exit-Code (0 = alles gut, alles andere = Alarm). Sollwert sind 8 Seiten mal 15, also 120 Bestellungen. Schick mir die komplette Ausgabe mit Dauer und Exit-Code, dann rechne ich den Schaden nach.
````

### Gespräch 1, Runde 4

**Prompt:**

````text
Ich habe die Zelle noch nicht ausgeführt. In deinem Satz steht „gegen die kaputte Quelle“. Den Schaden will ich zuerst am normalen Lauf messen. Gib mir die Zelle dafür.
````

**Antwort:**

````text
Diese Zelle startet das Skript gegen die normale Quelle, damit wir den Schaden dort messen, und ändert nichts.

```python
starte("ingest_naiv.py")
```

Es zählen die Zahl in der Zeile "Fertig: … Bestellungen gespeichert" und der Exit-Code. Sollwert sind 120 Bestellungen (8 Seiten mal 15). Schick mir die komplette Ausgabe mit Dauer und Exit-Code, dann rechne ich nach.
````

### Gespräch 1, Runde 5

**Prompt:**

````text
Das ist die Ausgabe des Laufs:

Fertig: 49 Bestellungen gespeichert.
Dauer: 9 s · Exit-Code: 0

Die Quelle liefert 8 Seiten mit je 15 Bestellungen, also 120. Die bestell_id läuft von 4001 bis 4120, der Reihe nach, 15 je Seite.
1. Was stimmt hier nicht, nach deinen Prüfregeln?
2. Gib mir eine Zelle, die zählt, wie viele Bestellungen je Seite in der Ergebnisdatei bestellungen_ingest.parquet angekommen sind. Nur Zählungen, keine Bestellungen.
````

**Antwort:**

````text
1. Es kommen 49 statt 120 Bestellungen an, also fehlen 71, und der Exit-Code ist trotzdem 0. Das ist der schlimmste Fall. Die Rechnung geht nicht auf: 49 übernommen + 0 in Quarantäne = 49, geliefert sollten 120 sein.
2. Diese Zelle liest die Ergebnisdatei und gibt nur aus, wie viele Bestellungen je Seite darin stehen. Die Seite rechnet sie aus der bestell_id aus (4001 bis 4015 ist Seite 1 usw.), so wie du es beschrieben hast.

```python
import pandas as pd
df = pd.read_parquet("bestellungen_ingest.parquet")
je_seite = ((df["bestell_id"] - 4001) // 15 + 1).value_counts()
for s in range(1, 9):
    print(f"Seite {s}: {int(je_seite.get(s, 0))} von 15")
print(f"Summe: {len(df)}")
```

Schick mir die Ausgabe. Die Summe muss wieder 49 ergeben, sonst stimmt etwas an der Seitenzuordnung nicht.
````

### Gespräch 1, Runde 6

**Prompt:**

````text
So viele Bestellungen sind je Seite angekommen, Seite 1 bis Seite 8:
6, 15, 2, 0, 5, 0, 15, 6
Zusammen 49 von 120, bei Exit-Code 0.
Nenne mir die drei Stellen im Skript, die diesen Schaden anrichten. Je Stelle: ein Satz in Alltagssprache, was dort passiert, und welche meiner Zahlen dazu passt. Noch nichts reparieren.
````

**Antwort:**

````text
Die Summe stimmt: 6+15+2+0+5+0+15+6 = 49, es fehlen 71 (9+13+10+15+15+9).

1. **Kein Zeitlimit beim Abruf (`hole_seite(seite)`):** Antwortet die Quelle nicht, wartet das Skript ewig und meldet dabei keinen Fehler. Keine deiner Zahlen belegt das, denn der Lauf hat nur 9 s gedauert und nicht gehangen, es ist also ein Risiko und noch kein gemessener Schaden.
2. **Das nackte `except:` um die ganze Seite:** Es fängt jeden Fehler ein, und weil es auch alle 15 Zeilen einer Seite umschließt, wirft ein einziger Fehler den Rest der Seite weg. Dazu passen die Seiten 4 und 6 mit 0 von 15 und die Teilseiten 1, 3, 5 und 8 mit 6, 2, 5 und 6 von 15.
3. **Das `pass` im except:** Der Fehler wird nirgends gemeldet, deshalb endet der Lauf mit Exit-Code 0 trotz 71 fehlender Bestellungen.

Ob die Lücken von der Quelle oder von einzelnen kaputten Zeilen kommen, kann ich aus den Zählungen nicht erkennen. Das messen wir in der ersten Umbaustufe, wenn das Skript die Fehlergründe ausgibt.
````

### Gespräch 1, Runde 7

**Prompt:**

````text
Jetzt bauen wir um, in Stufen. Stufe 1, schreib das Skript neu als ingest_robust.py:
- Jeder Abruf der Quelle bekommt ein Zeitlimit von 2 Sekunden: hole_seite(seite, timeout=2). Die Funktion verhält sich wie requests.get.
- try nur um diesen einen Abruf, und nur der konkrete Fehlertyp requests.exceptions.Timeout.
- Noch kein Wiederholen und noch keine Quarantäne. Antwortet eine Seite nicht in der Zeit oder mit einem Fehlercode, meldet das Skript die Seite und bricht mit Exit-Code 1 ab.
- Erst alle Seiten abholen, dann die Bestellungen umwandeln und speichern.
Gib mir das ganze Skript als eine Zelle zum Speichern. Sag vorher in einem Satz, was ich beim Start erwarten soll.
````

**Antwort:**

````text
Beim Start erwartest du entweder einen Abbruch mit Exit-Code 1 und der Meldung, welche Seite nicht geklappt hat, oder, falls alle 8 Seiten durchkommen, einen Report mit 120 gelieferten Zeilen. Auch eine einzelne kaputte Zeile bricht jetzt laut ab, statt still zu verschwinden.

Die Zelle speichert das neue Skript als Datei und führt nichts aus:

```python
%%writefile ingest_robust.py
"""
ingest_robust.py - Stufe 1: Zeitlimit, enges try, Fail fast.
Noch ohne Wiederholen und ohne Quarantaene.
"""

import sys

import pandas as pd
import requests

from flaky_quelle import SEITEN, hole_seite

TIMEOUT_S = 2

# Teil 1: erst alle Seiten abholen
antworten = []
aufrufe = 0

for seite in range(1, SEITEN + 1):
    aufrufe += 1
    try:
        antwort = hole_seite(seite, timeout=TIMEOUT_S)
    except requests.exceptions.Timeout:
        print(f"ABBRUCH: Seite {seite} hat nicht innerhalb von {TIMEOUT_S} Sekunden geantwortet.")
        sys.exit(1)
    if not antwort.ok:
        print(f"ABBRUCH: Seite {seite} meldet den Fehlercode HTTP {antwort.status_code}.")
        sys.exit(1)
    antworten.append((seite, antwort))

# Teil 2: erst jetzt umwandeln (ein Fehler hier bricht laut ab, nichts wird verschluckt)
gelieferte = 0
alle_zeilen = []

for seite, antwort in antworten:
    roh = antwort.json()["bestellungen"]
    gelieferte += len(roh)
    for b in roh:
        alle_zeilen.append({
            "bestell_id": int(b["bestell_id"]),
            "datum": b["datum"],
            "land": b["land"],
            "produkt": b["produkt"],
            "menge": int(b["menge"]),
            "preis_eur": float(b["preis_eur"]),
        })

# Teil 3: speichern und ehrlicher Report
df = pd.DataFrame(alle_zeilen)
df.to_parquet("bestellungen_ingest.parquet")

quarantaene = 0  # Quarantaene ist in dieser Stufe noch nicht eingebaut
print("--- Report ---")
print(f"Seiten: {len(antworten)} von {SEITEN}")
print(f"Aufrufe: {aufrufe}")
print("Wiederholungen: 0")
print(f"Gelieferte Zeilen: {gelieferte}")
print(f"Uebernommene Zeilen: {len(df)}")
print(f"Zeilen in Quarantaene: {quarantaene}")
print(f"Rechnung: {len(df)} + {quarantaene} = {len(df) + quarantaene} (gelieferte: {gelieferte})")
```

Führ die Zelle aus und schreib "gespeichert", dann gebe ich dir die Startzelle.
````

### Gespräch 1, Runde 8

**Prompt:**

````text
gespeichert
````

**Antwort:**

````text
Diese Zelle startet das neue Skript gegen die normale Quelle und ändert nichts.

```python
starte("ingest_robust.py")
```

Es zählen der Exit-Code und, falls es durchläuft, die Zeile "Rechnung" im Report. Bei einem Abbruch zählt die Meldung mit der Seitennummer. Schick mir die komplette Ausgabe mit Dauer und Exit-Code.
````

### Gespräch 1, Runde 9

**Prompt:**

````text
Das ist die Ausgabe von Stufe 1:

ABBRUCH: Seite 2 hat nicht innerhalb von 2 Sekunden geantwortet.
Dauer: 4 s · Exit-Code: 1

Stufe 2, bau das Wiederholen ein:
- Wiederholen bei Timeout, Verbindungsfehler, HTTP 500 bis 599 und HTTP 429. Höchstens 3 Wiederholungen je Seite, Wartezeit 1, dann 2, dann 4 Sekunden.
- Bei jedem anderen Fehlercode ab 400 sofort abbrechen, ohne Wiederholen, mit Exit-Code 2. Sind die Wiederholungen aufgebraucht: Abbruch mit Exit-Code 1.
- Jede Wiederholung gibt eine Zeile aus: Seite, Versuch, Grund, Wartezeit. Am Ende eine Zeile mit der Zahl der Seiten, der Aufrufe und der Wiederholungen, und eine Zeile mit der Zahl der gelieferten Zeilen.
- Noch keine Quarantäne.
Gib mir das ganze Skript neu als eine Zelle. Sag vorher, wie lange der Lauf etwa dauert und warum.
````

**Antwort:**

````text
Ohne Störungen dauert der Lauf nur wenige Sekunden. Jede Wiederholung kostet bis zu 2 s Warten auf die Antwort plus 1, 2 oder 4 s Pause, und eine Seite, die alle 3 Wiederholungen braucht, dauert im schlimmsten Fall 15 s (4 × 2 s + 1 + 2 + 4 s). Wie viele Wiederholungen nötig sind, kann ich nicht wissen, das zeigt die Report-Zeile nach dem Lauf.

Die Zelle speichert das ganze Skript neu als Datei und führt nichts aus:

```python
%%writefile ingest_robust.py
"""
ingest_robust.py - Stufe 2: Zeitlimit, Wiederholen mit Wartezeit, Fail fast.
Noch ohne Quarantaene.
Exit-Codes: 0 = alles gut, 1 = Wiederholungen aufgebraucht, 2 = Fehlercode, bei dem Warten nichts aendert.
"""

import sys
import time

import pandas as pd
import requests

from flaky_quelle import SEITEN, hole_seite

TIMEOUT_S = 2
WARTEZEITEN = [1, 2, 4]  # Sekunden vor Wiederholung 1, 2, 3 (hoechstens 3 Wiederholungen)

# Teil 1: erst alle Seiten abholen
antworten = []
aufrufe = 0
wiederholungen = 0

for seite in range(1, SEITEN + 1):
    versuch = 0
    while True:
        aufrufe += 1
        try:
            antwort = hole_seite(seite, timeout=TIMEOUT_S)
        except requests.exceptions.Timeout:
            grund = "Timeout (keine Antwort in 2 s)"
        except requests.exceptions.ConnectionError:
            grund = "Verbindungsfehler"
        else:
            if antwort.ok:
                break
            code = antwort.status_code
            if code == 429 or 500 <= code <= 599:
                grund = f"HTTP {code}"
            else:
                print(f"ABBRUCH: Seite {seite} meldet HTTP {code}. Warten aendert daran nichts.")
                sys.exit(2)

        # Hierher kommt nur eine Stoerung, die von allein weggehen kann
        if versuch >= len(WARTEZEITEN):
            print(f"ABBRUCH: Seite {seite} nach {len(WARTEZEITEN)} Wiederholungen weiter gestoert ({grund}).")
            sys.exit(1)
        warte = WARTEZEITEN[versuch]
        versuch += 1
        wiederholungen += 1
        print(f"Wiederholung: Seite {seite}, Versuch {versuch} von {len(WARTEZEITEN)}, Grund: {grund}, Wartezeit {warte} s")
        time.sleep(warte)

    antworten.append((seite, antwort))

# Teil 2: erst jetzt umwandeln (ein Fehler hier bricht laut ab, nichts wird verschluckt)
gelieferte = 0
alle_zeilen = []

for seite, antwort in antworten:
    roh = antwort.json()["bestellungen"]
    gelieferte += len(roh)
    for b in roh:
        alle_zeilen.append({
            "bestell_id": int(b["bestell_id"]),
            "datum": b["datum"],
            "land": b["land"],
            "produkt": b["produkt"],
            "menge": int(b["menge"]),
            "preis_eur": float(b["preis_eur"]),
        })

# Teil 3: speichern und ehrlicher Report
df = pd.DataFrame(alle_zeilen)
df.to_parquet("bestellungen_ingest.parquet")

quarantaene = 0  # Quarantaene ist in dieser Stufe noch nicht eingebaut
print("--- Report ---")
print(f"Seiten: {len(antworten)} von {SEITEN}, Aufrufe: {aufrufe}, Wiederholungen: {wiederholungen}")
print(f"Gelieferte Zeilen: {gelieferte}")
print(f"Uebernommene Zeilen: {len(df)}, Zeilen in Quarantaene: {quarantaene}")
print(f"Rechnung: {len(df)} + {quarantaene} = {len(df) + quarantaene} (gelieferte: {gelieferte})")
```

Führ die Zelle aus und schreib "gespeichert", dann gebe ich dir die Startzelle.
````

### Gespräch 1, Runde 10

**Prompt:**

````text
gespeichert
````

**Antwort:**

````text
Diese Zelle startet das neue Skript gegen die normale Quelle und ändert nichts.

```python
starte("ingest_robust.py")
```

Es zählen der Exit-Code, die Zeilen "Wiederholung: …" und im Report die Zeile "Rechnung". Schick mir die komplette Ausgabe mit Dauer und Exit-Code.
````

### Gespräch 1, Runde 11

**Prompt:**

````text
Bitte erweitere mein Skript um Stufe 3 und gib mir die Stufe als eine einzige Zelle zurück. Beim letzten Lauf ist alles nach Seite 7 abgebrochen, weil eine Zeile einen Wert 'abc' hatte, wo eine Zahl stehen sollte (ValueError: could not convert string to float), und deshalb sind die anderen Zeilen nicht angekommen. Jetzt soll so eine kaputte Zeile den Lauf nicht mehr stoppen, sondern in eine Datei `quarantaene.csv` gelegt werden, mit vier Angaben: Seite, `bestell_id`, Grund (also der Fehler) und die Original-Rohdaten der Zeile. Lösche bitte keine Zeile, biege keinen Wert zurecht und fang nicht einfach alle Fehler mit einem allgemeinen `except` ab, sondern nur den Fehler, der hier wirklich passiert. Ich möchte das ganze Skript neu zurückbekommen, einen Satz dazu, was du geändert hast, und am Ende soll ein Report stehen mit Seiten, Aufrufen, Wiederholungen, gelieferten Zeilen, übernommenen Zeilen und Zeilen in Quarantäne, damit ich prüfen kann, dass übernommen plus Quarantäne 120 ergibt.
````

**Antwort:**

````text
Geändert hat sich nur Teil 2: Jede Zeile wird einzeln umgewandelt, und nur bei einem `ValueError` (Wert passt nicht zur Zahl) kommt sie unverändert mit Seite, `bestell_id`, Grund und Rohdaten in `quarantaene.csv`. Jeder andere Fehler bricht weiter laut ab. Weicht am Ende die Rechnung von den gelieferten Zeilen ab, steht "ABWEICHUNG" im Report und der Exit-Code ist 1. Den Exit-Code des letzten Laufs brauche ich noch von dir.

Die Zelle speichert das ganze Skript neu als Datei und führt nichts aus:

```python
%%writefile ingest_robust.py
"""
ingest_robust.py - Stufe 3: Zeitlimit, Wiederholen mit Wartezeit, Quarantaene, Fail fast.
Exit-Codes: 0 = alles gut, 1 = Wiederholungen aufgebraucht oder Rechnung geht nicht auf,
            2 = Fehlercode, bei dem Warten nichts aendert.
"""

import json
import sys
import time
from collections import Counter

import pandas as pd
import requests

from flaky_quelle import SEITEN, hole_seite

TIMEOUT_S = 2
WARTEZEITEN = [1, 2, 4]  # Sekunden vor Wiederholung 1, 2, 3 (hoechstens 3 Wiederholungen)

# Teil 1: erst alle Seiten abholen
antworten = []
aufrufe = 0
wiederholungen = 0

for seite in range(1, SEITEN + 1):
    versuch = 0
    while True:
        aufrufe += 1
        try:
            antwort = hole_seite(seite, timeout=TIMEOUT_S)
        except requests.exceptions.Timeout:
            grund = "Timeout (keine Antwort in 2 s)"
        except requests.exceptions.ConnectionError:
            grund = "Verbindungsfehler"
        else:
            if antwort.ok:
                break
            code = antwort.status_code
            if code == 429 or 500 <= code <= 599:
                grund = f"HTTP {code}"
            else:
                print(f"ABBRUCH: Seite {seite} meldet HTTP {code}. Warten aendert daran nichts.")
                sys.exit(2)

        # Hierher kommt nur eine Stoerung, die von allein weggehen kann
        if versuch >= len(WARTEZEITEN):
            print(f"ABBRUCH: Seite {seite} nach {len(WARTEZEITEN)} Wiederholungen weiter gestoert ({grund}).")
            sys.exit(1)
        warte = WARTEZEITEN[versuch]
        versuch += 1
        wiederholungen += 1
        print(f"Wiederholung: Seite {seite}, Versuch {versuch} von {len(WARTEZEITEN)}, Grund: {grund}, Wartezeit {warte} s")
        time.sleep(warte)

    antworten.append((seite, antwort))

# Teil 2: jede Zeile einzeln umwandeln; eine kaputte Zeile kommt in die Quarantaene
gelieferte = 0
alle_zeilen = []
quarantaene = []

for seite, antwort in antworten:
    roh = antwort.json()["bestellungen"]
    gelieferte += len(roh)
    for b in roh:
        try:
            zeile = {
                "bestell_id": int(b["bestell_id"]),
                "datum": b["datum"],
                "land": b["land"],
                "produkt": b["produkt"],
                "menge": int(b["menge"]),
                "preis_eur": float(b["preis_eur"]),
            }
        except ValueError as fehler:
            quarantaene.append({
                "seite": seite,
                "bestell_id": b.get("bestell_id", ""),
                "grund": f"{type(fehler).__name__}: {fehler}",
                "rohdaten": json.dumps(b, ensure_ascii=False),
            })
            continue
        alle_zeilen.append(zeile)

# Teil 3: speichern (die Quarantaene-Datei wird immer frisch geschrieben, auch wenn sie leer ist)
df = pd.DataFrame(alle_zeilen)
df.to_parquet("bestellungen_ingest.parquet")

q = pd.DataFrame(quarantaene, columns=["seite", "bestell_id", "grund", "rohdaten"])
q.to_csv("quarantaene.csv", index=False, encoding="utf-8")

# Teil 4: ehrlicher Report
print("--- Report ---")
print(f"Seiten: {len(antworten)} von {SEITEN}, Aufrufe: {aufrufe}, Wiederholungen: {wiederholungen}")
print(f"Gelieferte Zeilen: {gelieferte}")
print(f"Uebernommene Zeilen: {len(df)}, Zeilen in Quarantaene: {len(q)}")
for grund, anzahl in Counter(q["grund"]).items():
    print(f"  Quarantaene-Grund ({anzahl}x): {grund}")
summe = len(df) + len(q)
print(f"Rechnung: {len(df)} + {len(q)} = {summe} (gelieferte: {gelieferte})")
if summe != gelieferte:
    print("ABWEICHUNG: uebernommen plus Quarantaene ergibt nicht die gelieferten Zeilen.")
    sys.exit(1)
```

Führ die Zelle aus und schreib "gespeichert", dann gebe ich dir die Startzelle.
````

### Gespräch 1, Runde 12

**Prompt:**

````text
gespeichert
````

**Antwort:**

````text
Diese Zelle startet das Skript gegen die normale Quelle und ändert nichts.

```python
starte("ingest_robust.py")
```

Es zählen der Exit-Code und die Zeile "Rechnung" im Report: übernommen plus Quarantäne soll 120 ergeben. Schick mir die komplette Ausgabe mit Dauer und Exit-Code, aber keine Datenzeilen und nicht die Datei `quarantaene.csv`.
````

### Gespräch 1, Runde 13

**Prompt:**

````text
Das ist die Ausgabe des Laufs:

Wiederholung: Seite 2, Versuch 1 von 3, Grund: Timeout (keine Antwort in 2 s), Wartezeit 1 s
Wiederholung: Seite 4, Versuch 1 von 3, Grund: HTTP 500, Wartezeit 1 s
Wiederholung: Seite 4, Versuch 2 von 3, Grund: HTTP 500, Wartezeit 2 s
Wiederholung: Seite 6, Versuch 1 von 3, Grund: HTTP 429, Wartezeit 1 s
Wiederholung: Seite 7, Versuch 1 von 3, Grund: Timeout (keine Antwort in 2 s), Wartezeit 1 s
Wiederholung: Seite 7, Versuch 2 von 3, Grund: HTTP 500, Wartezeit 2 s
Fehlermeldung, letzte Zeile: KeyError: 'preis_eur'
Dauer: 14 s · Exit-Code: 1

Sieh dir meinen letzten Prompt an. Was hat dir gefehlt, um beim ersten Mal genau das richtige Skript zu liefern? Stell mir höchstens drei Rückfragen. Schreib den Prompt nicht für mich um.
````

**Antwort:**

````text
Der Lauf ist nicht fertig geworden: Alle 8 Seiten sind trotz 6 Wiederholungen angekommen, aber dann stürzte das Skript mit `KeyError: 'preis_eur'` ab, weil bei einer Zeile das Feld `preis_eur` ganz fehlt. Das ist kein `ValueError`, und nur den habe ich wie verlangt gefangen. Es gibt deshalb keinen Report und keine Rechnung, Stufe 3 ist damit nicht belegt.

Das hat mir in deinem Prompt gefehlt:

1. Welche Arten kaputter Zeilen soll die Quarantäne auffangen: nur falsche Werte wie 'abc' oder auch fehlende Felder wie jetzt?
2. Was soll in der Spalte `bestell_id` stehen, wenn die `bestell_id` selbst fehlt oder kaputt ist?
3. Soll das Skript bei einer Rechnung, die nicht aufgeht, abbrechen (Exit-Code 1, das habe ich von mir aus eingebaut) oder nur melden?
````

### Gespräch 1, Runde 14

**Prompt:**

````text
Zur Info: Das Skript, von dem dieser Report stammt, hat der Copilot in einem zweiten, neuen Chat mit meiner Fassung 3 geschrieben.

Das ist der Report von Stufe 3, mit Exit-Code 0:
Seiten: 8
Aufrufe: 14
Wiederholungen: 6
Zeilen geliefert: 120
Zeilen übernommen: 114
Zeilen in Quarantäne: 6
Rechnung: 114 + 6 = 120, erwartet 120, geliefert 120
1. Prüfe ihn nach deinen Prüfregeln und schreib die Rechnung hin.
2. Gib mir eine Zelle, die zeigt, was in quarantaene.csv liegt: die Zahl der Zeilen, die Namen der Angaben und je Zeile nur Seite, bestell_id und Grund. Die Rohdaten gibst du nicht aus.
````

**Antwort:**

````text
1. **Prüfung:** 114 übernommen + 6 in Quarantäne = 120, und das stimmt mit den 120 gelieferten Zeilen überein. Die 14 Aufrufe passen zu 8 Seiten + 6 Wiederholungen, und der Exit-Code 0 passt zu einem Lauf ohne Abweichung. Diese Zahlen kommen aber vom Skript des Copilot, dessen Code ich nicht kenne. Belegt sind sie erst, wenn die Dateien dieselben Zahlen zeigen.
2. Diese Zelle zählt in `quarantaene.csv` die Zeilen, nennt die Namen der Angaben und zeigt je Zeile nur Seite, `bestell_id` und Grund. Zusätzlich zählt sie die Zeilen in der Ergebnisdatei, die 114 sein müssen. Rohdaten gibt sie nicht aus.

```python
import pandas as pd
q = pd.read_csv("quarantaene.csv", dtype=str, keep_default_na=False)
print(f"Zeilen in quarantaene.csv: {len(q)}")
print(f"Namen der Angaben: {list(q.columns)}")
for _, z in q.iterrows():
    print(f"Seite {z.get('seite', '?')} | bestell_id {z.get('bestell_id', '?')} | {z.get('grund', '?')}")
print(f"Zeilen in bestellungen_ingest.parquet: {len(pd.read_parquet('bestellungen_ingest.parquet'))}")
```

Schick mir die Ausgabe. Es zählen die 6 Zeilen, die vier Angaben (Seite, Schlüssel, Grund, Rohdaten) und die 114 in der Ergebnisdatei.
````

### Gespräch 1, Runde 15

**Prompt:**

````text
Unter den 114 übernommenen Bestellungen ist eine, die mir nicht plausibel vorkommt: 250 Dockingstationen zu je 129 Euro in einer einzigen Bestellung. Alle anderen Bestellungen haben 1 bis 4 Stück, der Median ist 3. Diese eine Bestellung macht mit 32.250 Euro ungefähr 62 Prozent vom Umsatz von 51.960,70 Euro aus, liegt aber nicht in der Quarantäne, weil technisch alles stimmt. Was würdest du mit ihr machen, und falls du eine Regel vorschlägst: mit welcher Grenze? Ändere noch nichts am Skript.
````

**Antwort:**

````text
Ich lasse sie heute, wo sie ist: in den 114 übernommenen und nicht in der Quarantäne. Zeilen, die technisch stimmen, aber unglaubwürdig aussehen, nenne ich nur, das Prüfen von Inhalten ist ein eigenes Thema. Ob 250 Stück ein Tippfehler oder eine echte Großbestellung sind, kann ich nicht wissen. Das kann nur die Quelle klären, am besten mit der `bestell_id` der Zeile. Eine Grenze schlage ich bewusst nicht vor, denn aus einer einzigen Zeile abgeleitet wäre sie auf diesen Fall zugeschnitten und ohne Fachwissen geraten. Bis zur Klärung gilt: Der Umsatz hängt zu etwa 62 % an dieser einen Zeile (250 × 129 = 32.250 €, das rechnet sich nach), also bitte nicht ohne Hinweis weitergeben.

Diese Zelle zählt nur, wie viele Bestellungen je Stückzahl in der Ergebnisdatei stehen, und rechnet den Umsatz nach, damit wir deine Angaben prüfen. Sie gibt keine Bestellungen aus.

```python
import pandas as pd
df = pd.read_parquet("bestellungen_ingest.parquet")
print(df["menge"].value_counts().sort_index().to_string())
print(f"Zeilen: {len(df)}, Median menge: {df['menge'].median()}")
print(f"Umsatz (menge mal preis_eur): {(df['menge'] * df['preis_eur']).sum():.2f}")
```

Schick mir die Ausgabe: Es zählen die Stückzahlen, die Zeilenzahl (114) und ob der Umsatz 51.960,70 ergibt.
````

### Gespräch 1, Runde 16

**Prompt:**

````text
Ausgabe deiner Zelle:

```text
menge
1      21
2      35
3      33
4      24
250     1
Zeilen: 114, Median menge: 3.0
Umsatz (menge mal preis_eur): 51960.70
```

Jetzt Schritt 5. Jetzt der Härtetest: Die Quelle läuft im Modus kaputt, jede Anfrage bekommt HTTP 401.
1. Sag mir zuerst, was du nach deinen Regeln erwartest: Wie viele Aufrufe, welcher Exit-Code, wie lange dauert der Lauf?
2. Gib mir die Zelle, die ingest_robust.py gegen die kaputte Quelle startet.
````

**Antwort:**

````text
Deine Ausgabe stimmt: 21 + 35 + 33 + 24 + 1 = 114 Zeilen, Median 3, Umsatz 51.960,70 €.

1. **Erwartung nach meinen Regeln:** HTTP 401 ändert sich durch Warten nicht, also genau 1 Aufruf auf Seite 1, keine Wiederholung und sofortiger Abbruch mit Exit-Code 2. Die Meldung lautet "ABBRUCH: Seite 1 meldet HTTP 401", einen Report gibt es nicht. Der Lauf dauert nur ein bis zwei Sekunden, ich schätze das nur, es ist ein Wert ohne Wiederholung (eine hätte schon 3 s gekostet). Das gilt für mein Stufe-3-Skript. Ob in `ingest_robust.py` im Notebook meine Fassung oder die des Copilot liegt, weiß ich nicht. Die Dateien aus dem letzten guten Lauf bleiben unverändert liegen, sie sind also nicht frisch.
2. Diese Zelle startet das Skript gegen die kaputte Quelle und ändert nichts:

```python
starte("ingest_robust.py", modus="kaputt")
```

Schick mir die Ausgabe mit Dauer und Exit-Code. Es zählen der Exit-Code (2 erwartet) und ob irgendeine Zeile "Wiederholung" auftaucht (keine erwartet).
````

### Gespräch 1, Runde 17

**Prompt:**

````text
Ausgabe der Zelle:

```text
--- REPORT ---
Seiten: 8
Aufrufe: 1
Wiederholungen: -7
Zeilen geliefert: 0
Zeilen übernommen: 0
Zeilen in Quarantäne: 0
Rechnung: 0 + 0 = 0, erwartet 120, geliefert 0
!!! WARNUNG: DIE RECHNUNG GEHT NICHT AUF. ZEILEN FEHLEN ODER SIND ZU VIEL. !!!
Seite 1: HTTP 401. Wiederholen hilft hier nicht. Abbruch nach 1 Aufruf(en).
Dauer: 3 s · Exit-Code: 2 · Quelle im Modus kaputt
```

In ingest_robust.py liegt dein Skript aus dem zweiten Anlauf, das mit 114 + 6 = 120 durchlief. Gemessen nach diesem Lauf: quarantaene.csv hatte vorher eine Kopfzeile und 6 Zeilen, jetzt nur noch die Kopfzeile. bestellungen_ingest.parquet hatte vorher 114 Zeilen, jetzt 0 Zeilen und 0 Spalten.
Sag mir, warum das passiert, und gib mir das ganze Skript so geändert, dass ein abgebrochener Lauf die Dateien des letzten guten Laufs nicht anfasst. Der Rest soll bleiben, wie er ist.
````

**Antwort:**

````text
Ursache, aus deiner Ausgabe abgeleitet: Das Skript schreibt beide Dateien auch nach dem Abbruch und überschreibt sie so mit "nichts". "Wiederholungen: -7" ist 1 Aufruf minus 8 Seiten, eine Rechnung, die nur nach einem vollständigen Lauf stimmt. Diese Ausgabe stammt aber nicht aus meinem Skript, meines gibt bei 401 nur "ABBRUCH: …" ohne Report aus. In der Datei liegt also sehr wahrscheinlich die Fassung des Copilot, deren Code ich nicht kenne, und meine Stufe 3 ist noch nie gelaufen. Ich gebe dir deshalb meine Stufe 3 mit der einen Änderung zurück: Es wird erst am Ende in Hilfsdateien geschrieben, und sie ersetzen die echten Dateien nur, wenn die Rechnung aufgeht.

Die Zelle speichert das ganze Skript neu als Datei und führt nichts aus:

```python
%%writefile ingest_robust.py
"""
ingest_robust.py - Stufe 3: Zeitlimit, Wiederholen mit Wartezeit, Quarantaene, Fail fast.
Dateien werden erst ganz am Ende und nur bei aufgehender Rechnung ersetzt.
Exit-Codes: 0 = alles gut, 1 = Wiederholungen aufgebraucht oder Rechnung geht nicht auf,
            2 = Fehlercode, bei dem Warten nichts aendert.
"""

import json
import os
import sys
import time
from collections import Counter

import pandas as pd
import requests

from flaky_quelle import SEITEN, hole_seite

TIMEOUT_S = 2
WARTEZEITEN = [1, 2, 4]  # Sekunden vor Wiederholung 1, 2, 3 (hoechstens 3 Wiederholungen)

# Teil 1: erst alle Seiten abholen
antworten = []
aufrufe = 0
wiederholungen = 0

for seite in range(1, SEITEN + 1):
    versuch = 0
    while True:
        aufrufe += 1
        try:
            antwort = hole_seite(seite, timeout=TIMEOUT_S)
        except requests.exceptions.Timeout:
            grund = "Timeout (keine Antwort in 2 s)"
        except requests.exceptions.ConnectionError:
            grund = "Verbindungsfehler"
        else:
            if antwort.ok:
                break
            code = antwort.status_code
            if code == 429 or 500 <= code <= 599:
                grund = f"HTTP {code}"
            else:
                print(f"ABBRUCH: Seite {seite} meldet HTTP {code}. Warten aendert daran nichts.")
                sys.exit(2)

        # Hierher kommt nur eine Stoerung, die von allein weggehen kann
        if versuch >= len(WARTEZEITEN):
            print(f"ABBRUCH: Seite {seite} nach {len(WARTEZEITEN)} Wiederholungen weiter gestoert ({grund}).")
            sys.exit(1)
        warte = WARTEZEITEN[versuch]
        versuch += 1
        wiederholungen += 1
        print(f"Wiederholung: Seite {seite}, Versuch {versuch} von {len(WARTEZEITEN)}, Grund: {grund}, Wartezeit {warte} s")
        time.sleep(warte)

    antworten.append((seite, antwort))

# Teil 2: jede Zeile einzeln umwandeln; eine kaputte Zeile kommt in die Quarantaene
gelieferte = 0
alle_zeilen = []
quarantaene = []

for seite, antwort in antworten:
    roh = antwort.json()["bestellungen"]
    gelieferte += len(roh)
    for b in roh:
        try:
            zeile = {
                "bestell_id": int(b["bestell_id"]),
                "datum": b["datum"],
                "land": b["land"],
                "produkt": b["produkt"],
                "menge": int(b["menge"]),
                "preis_eur": float(b["preis_eur"]),
            }
        except ValueError as fehler:
            quarantaene.append({
                "seite": seite,
                "bestell_id": b.get("bestell_id", ""),
                "grund": f"{type(fehler).__name__}: {fehler}",
                "rohdaten": json.dumps(b, ensure_ascii=False),
            })
            continue
        alle_zeilen.append(zeile)

df = pd.DataFrame(alle_zeilen)
q = pd.DataFrame(quarantaene, columns=["seite", "bestell_id", "grund", "rohdaten"])

# Teil 3: erst die Rechnung pruefen; geht sie nicht auf, wird keine Datei angefasst
summe = len(df) + len(q)
if summe != gelieferte:
    print(f"Rechnung: {len(df)} + {len(q)} = {summe} (gelieferte: {gelieferte})")
    print("ABWEICHUNG: uebernommen plus Quarantaene ergibt nicht die gelieferten Zeilen. Keine Datei wurde geschrieben.")
    sys.exit(1)

# Teil 4: in Hilfsdateien schreiben, dann erst die echten Dateien ersetzen
df.to_parquet("bestellungen_ingest.parquet.tmp")
q.to_csv("quarantaene.csv.tmp", index=False, encoding="utf-8")
os.replace("bestellungen_ingest.parquet.tmp", "bestellungen_ingest.parquet")
os.replace("quarantaene.csv.tmp", "quarantaene.csv")

# Teil 5: ehrlicher Report
print("--- Report ---")
print(f"Seiten: {len(antworten)} von {SEITEN}, Aufrufe: {aufrufe}, Wiederholungen: {wiederholungen}")
print(f"Gelieferte Zeilen: {gelieferte}")
print(f"Uebernommene Zeilen: {len(df)}, Zeilen in Quarantaene: {len(q)}")
for grund, anzahl in Counter(q["grund"]).items():
    print(f"  Quarantaene-Grund ({anzahl}x): {grund}")
print(f"Rechnung: {len(df)} + {len(q)} = {summe} (gelieferte: {gelieferte})")
```

Führ die Zelle aus und schreib "gespeichert". Dann lassen wir zuerst einen normalen Lauf die leeren Dateien neu füllen (erwartet: 114 + 6 = 120) und danach erst den Lauf gegen die kaputte Quelle.
````

### Gespräch 1, Runde 18

**Prompt:**

````text
Korrektur von mir: Das Skript in ingest_robust.py stammt nicht aus diesem Gespräch. Deine Stufe 3 aus diesem Gespräch ist nicht gelaufen, als ich das behauptet habe. Die Datei stammt aus einem frischen Gespräch, in dem die Fassung 3 des Prompts probiert wurde; dort lief sie mit 114 + 6 = 120 und Exit-Code 0.

Dein Skript von eben habe ich jetzt ausgeführt, normaler Lauf:

```text
Wiederholung: Seite 2, Versuch 1 von 3, Grund: Timeout (keine Antwort in 2 s), Wartezeit 1 s
Wiederholung: Seite 4, Versuch 1 von 3, Grund: HTTP 500, Wartezeit 1 s
Wiederholung: Seite 4, Versuch 2 von 3, Grund: HTTP 500, Wartezeit 2 s
Wiederholung: Seite 6, Versuch 1 von 3, Grund: HTTP 429, Wartezeit 1 s
Wiederholung: Seite 7, Versuch 1 von 3, Grund: Timeout (keine Antwort in 2 s), Wartezeit 1 s
Wiederholung: Seite 7, Versuch 2 von 3, Grund: HTTP 500, Wartezeit 2 s
Fehlermeldung, letzte Zeile: KeyError: 'preis_eur'
Dauer: 14 s · Exit-Code: 1
```

Hier ist das Skript, das bei 401 die guten Dateien überschrieben hat:

```python
"""ingest_robust.py, Stufe 3: dazu Quarantäne für kaputte Zeilen und ein ehrlicher Report."""
import csv
import json
import sys
import time

import pandas as pd
import requests

from flaky_quelle import SEITEN, hole_seite

TIMEOUT_S = 2           # Zeitlimit für jeden Abruf, in Sekunden
MAX_WIEDERHOLUNGEN = 3  # danach ist Schluss
BASIS_WARTEZEIT_S = 1   # Wartezeit verdoppelt sich: 1 s, 2 s, 4 s
ERWARTET = 120          # so viele Zeilen soll die Quelle liefern

aufrufe = 0


def hole_seite_robust(seite):
    """Eine Seite abholen: mit Zeitlimit, mit Wiederholen bei vorübergehenden Störungen, sonst lauter Abbruch."""
    global aufrufe
    for versuch in range(1, MAX_WIEDERHOLUNGEN + 2):
        aufrufe += 1
        try:  # eng: nur um den einen Abruf
            antwort = hole_seite(seite, timeout=TIMEOUT_S)
        except requests.exceptions.Timeout:
            grund = "Timeout"
        except requests.exceptions.ConnectionError:
            grund = "Verbindungsfehler"
        else:
            if antwort.status_code == 200:
                return antwort.json()["bestellungen"]
            if antwort.status_code == 429 or antwort.status_code >= 500:
                grund = f"HTTP {antwort.status_code}"  # vorübergehend: Wiederholen lohnt
            else:  # 401, 403, 404 und andere 4xx: Warten ändert nichts
                print(f"Seite {seite}: HTTP {antwort.status_code}. Wiederholen hilft hier nicht. "
                      f"Abbruch nach {aufrufe} Aufruf(en).", file=sys.stderr)
                sys.exit(2)
        if versuch > MAX_WIEDERHOLUNGEN:
            print(f"Seite {seite}: {grund}, nach {MAX_WIEDERHOLUNGEN} Wiederholungen aufgegeben. Abbruch.",
                  file=sys.stderr)
            sys.exit(1)
        wartezeit = BASIS_WARTEZEIT_S * 2 ** (versuch - 1)
        print(f"  Seite {seite}, Versuch {versuch}: {grund}. Neuer Versuch in {wartezeit} s")
        time.sleep(wartezeit)


def verarbeite(b):
    """Eine Bestellung in saubere Typen umwandeln. Es wird nichts zurechtgebogen."""
    return {
        "bestell_id": int(b["bestell_id"]),
        "datum": b["datum"],
        "land": b["land"],
        "produkt": b["produkt"],
        "menge": int(b["menge"]),
        "preis_eur": float(b["preis_eur"]),
    }


def schluessel(b):
    """Die bestell_id für die Quarantäne-Liste, oder (fehlt), wenn sie fehlt oder leer ist."""
    if isinstance(b, dict) and b.get("bestell_id") is not None:
        return b["bestell_id"]
    return "(fehlt)"


def main():
    geliefert = 0
    gut = []
    quarantaene = []
    try:
        for seite in range(1, SEITEN + 1):
            zeilen = hole_seite_robust(seite)
            geliefert += len(zeilen)
            for b in zeilen:  # jede Zeile einzeln: übernommen oder Quarantäne, nie dazwischen
                try:  # eng: nur um die Umwandlung einer Zeile
                    gut.append(verarbeite(b))
                except (ValueError, KeyError, TypeError) as fehler:  # nur diese drei, alles andere bleibt laut
                    quarantaene.append({
                        "seite": seite,
                        "bestell_id": schluessel(b),
                        "grund": f"{type(fehler).__name__}: {fehler}",
                        "rohdaten": json.dumps(b, ensure_ascii=False),
                    })
    finally:  # der Report kommt immer, auch bei einem Abbruch
        pd.DataFrame(gut).to_parquet("bestellungen_ingest.parquet")
        with open("quarantaene.csv", "w", newline="", encoding="utf-8") as f:
            schreiber = csv.DictWriter(f, fieldnames=["seite", "bestell_id", "grund", "rohdaten"])
            schreiber.writeheader()
            schreiber.writerows(quarantaene)
        print("--- REPORT ---")
        print(f"Seiten: {SEITEN}")
        print(f"Aufrufe: {aufrufe}")
        print(f"Wiederholungen: {aufrufe - SEITEN}")
        print(f"Zeilen geliefert: {geliefert}")
        print(f"Zeilen übernommen: {len(gut)}")
        print(f"Zeilen in Quarantäne: {len(quarantaene)}")
        summe = len(gut) + len(quarantaene)
        aufgegangen = summe == ERWARTET and summe == geliefert
        print(f"Rechnung: {len(gut)} + {len(quarantaene)} = {summe}, erwartet {ERWARTET}, geliefert {geliefert}")
        if not aufgegangen:
            print("!!! WARNUNG: DIE RECHNUNG GEHT NICHT AUF. ZEILEN FEHLEN ODER SIND ZU VIEL. !!!")
    if not aufgegangen:
        sys.exit(3)


if __name__ == "__main__":
    main()
```

Ändere an diesem Skript nur so viel, dass ein abgebrochener Lauf die Dateien des letzten guten Laufs nicht anfasst und der Report keine falschen Zahlen zeigt. Gib mir das ganze Skript als eine Zelle mit %%writefile ingest_robust.py.
````

**Antwort:**

````text
Verstanden: Ich ändere die Datei des Copilot, und meine Stufe 3 ist damit vom Tisch, denn sie ist in deinem Lauf am `KeyError: 'preis_eur'` gescheitert (Exit-Code 1, kein Report).

Die Ursache war der `finally`-Block: Er läuft auch bei einem Abbruch, schrieb dann beide Dateien leer und druckte einen Report mit Zahlen, die nie stimmen konnten (Wiederholungen -7 = 1 Aufruf − 8 Seiten). Ich habe ihn entfernt, Dateien und Report kommen jetzt erst, wenn alle Seiten durch sind, der Rest ist wortgleich. Bewusst nicht angefasst: Geht die Rechnung bei einem vollständigen Lauf nicht auf, werden die Dateien weiter geschrieben und der Exit-Code ist 3, sag, wenn das anders sein soll.

Die Zelle speichert das ganze Skript neu als Datei und führt nichts aus:

```python
%%writefile ingest_robust.py
"""ingest_robust.py, Stufe 3: dazu Quarantäne für kaputte Zeilen und ein ehrlicher Report."""
import csv
import json
import sys
import time

import pandas as pd
import requests

from flaky_quelle import SEITEN, hole_seite

TIMEOUT_S = 2           # Zeitlimit für jeden Abruf, in Sekunden
MAX_WIEDERHOLUNGEN = 3  # danach ist Schluss
BASIS_WARTEZEIT_S = 1   # Wartezeit verdoppelt sich: 1 s, 2 s, 4 s
ERWARTET = 120          # so viele Zeilen soll die Quelle liefern

aufrufe = 0


def hole_seite_robust(seite):
    """Eine Seite abholen: mit Zeitlimit, mit Wiederholen bei vorübergehenden Störungen, sonst lauter Abbruch."""
    global aufrufe
    for versuch in range(1, MAX_WIEDERHOLUNGEN + 2):
        aufrufe += 1
        try:  # eng: nur um den einen Abruf
            antwort = hole_seite(seite, timeout=TIMEOUT_S)
        except requests.exceptions.Timeout:
            grund = "Timeout"
        except requests.exceptions.ConnectionError:
            grund = "Verbindungsfehler"
        else:
            if antwort.status_code == 200:
                return antwort.json()["bestellungen"]
            if antwort.status_code == 429 or antwort.status_code >= 500:
                grund = f"HTTP {antwort.status_code}"  # vorübergehend: Wiederholen lohnt
            else:  # 401, 403, 404 und andere 4xx: Warten ändert nichts
                print(f"Seite {seite}: HTTP {antwort.status_code}. Wiederholen hilft hier nicht. "
                      f"Abbruch nach {aufrufe} Aufruf(en).", file=sys.stderr)
                sys.exit(2)
        if versuch > MAX_WIEDERHOLUNGEN:
            print(f"Seite {seite}: {grund}, nach {MAX_WIEDERHOLUNGEN} Wiederholungen aufgegeben. Abbruch.",
                  file=sys.stderr)
            sys.exit(1)
        wartezeit = BASIS_WARTEZEIT_S * 2 ** (versuch - 1)
        print(f"  Seite {seite}, Versuch {versuch}: {grund}. Neuer Versuch in {wartezeit} s")
        time.sleep(wartezeit)


def verarbeite(b):
    """Eine Bestellung in saubere Typen umwandeln. Es wird nichts zurechtgebogen."""
    return {
        "bestell_id": int(b["bestell_id"]),
        "datum": b["datum"],
        "land": b["land"],
        "produkt": b["produkt"],
        "menge": int(b["menge"]),
        "preis_eur": float(b["preis_eur"]),
    }


def schluessel(b):
    """Die bestell_id für die Quarantäne-Liste, oder (fehlt), wenn sie fehlt oder leer ist."""
    if isinstance(b, dict) and b.get("bestell_id") is not None:
        return b["bestell_id"]
    return "(fehlt)"


def main():
    geliefert = 0
    gut = []
    quarantaene = []

    # Erst alles holen und prüfen. Bricht hier etwas ab (sys.exit oder Fehler),
    # wurde noch keine Datei angefasst: die Dateien des letzten guten Laufs bleiben unverändert.
    for seite in range(1, SEITEN + 1):
        zeilen = hole_seite_robust(seite)
        geliefert += len(zeilen)
        for b in zeilen:  # jede Zeile einzeln: übernommen oder Quarantäne, nie dazwischen
            try:  # eng: nur um die Umwandlung einer Zeile
                gut.append(verarbeite(b))
            except (ValueError, KeyError, TypeError) as fehler:  # nur diese drei, alles andere bleibt laut
                quarantaene.append({
                    "seite": seite,
                    "bestell_id": schluessel(b),
                    "grund": f"{type(fehler).__name__}: {fehler}",
                    "rohdaten": json.dumps(b, ensure_ascii=False),
                })

    # Ab hier sind alle Seiten durch: erst jetzt werden die Dateien geschrieben und der Report gedruckt.
    pd.DataFrame(gut).to_parquet("bestellungen_ingest.parquet")
    with open("quarantaene.csv", "w", newline="", encoding="utf-8") as f:
        schreiber = csv.DictWriter(f, fieldnames=["seite", "bestell_id", "grund", "rohdaten"])
        schreiber.writeheader()
        schreiber.writerows(quarantaene)

    print("--- REPORT ---")
    print(f"Seiten: {SEITEN}")
    print(f"Aufrufe: {aufrufe}")
    print(f"Wiederholungen: {aufrufe - SEITEN}")
    print(f"Zeilen geliefert: {geliefert}")
    print(f"Zeilen übernommen: {len(gut)}")
    print(f"Zeilen in Quarantäne: {len(quarantaene)}")
    summe = len(gut) + len(quarantaene)
    aufgegangen = summe == ERWARTET and summe == geliefert
    print(f"Rechnung: {len(gut)} + {len(quarantaene)} = {summe}, erwartet {ERWARTET}, geliefert {geliefert}")
    if not aufgegangen:
        print("!!! WARNUNG: DIE RECHNUNG GEHT NICHT AUF. ZEILEN FEHLEN ODER SIND ZU VIEL. !!!")
        sys.exit(3)


if __name__ == "__main__":
    main()
```

Führ die Zelle aus und schreib "gespeichert". Die Dateien sind seit dem 401-Lauf leer, also kommt zuerst ein normaler Lauf (erwartet: 114 + 6 = 120, Exit-Code 0) und erst danach der Lauf gegen die kaputte Quelle.
````

### Gespräch 1, Runde 19

**Prompt:**

````text
Gespeichert und ausgeführt. Normaler Lauf:

```text
  Seite 2, Versuch 1: Timeout. Neuer Versuch in 1 s
  Seite 4, Versuch 1: HTTP 500. Neuer Versuch in 1 s
  Seite 4, Versuch 2: HTTP 500. Neuer Versuch in 2 s
  Seite 6, Versuch 1: HTTP 429. Neuer Versuch in 1 s
  Seite 7, Versuch 1: Timeout. Neuer Versuch in 1 s
  Seite 7, Versuch 2: HTTP 500. Neuer Versuch in 2 s
--- REPORT ---
Seiten: 8
Aufrufe: 14
Wiederholungen: 6
Zeilen geliefert: 120
Zeilen übernommen: 114
Zeilen in Quarantäne: 6
Rechnung: 114 + 6 = 120, erwartet 120, geliefert 120
Dauer: 22 s · Exit-Code: 0
```

Danach gegen die kaputte Quelle:

```text
Seite 1: HTTP 401. Wiederholen hilft hier nicht. Abbruch nach 1 Aufruf(en).
Dauer: 2 s · Exit-Code: 2 · Quelle im Modus kaputt
```

bestellungen_ingest.parquet und quarantaene.csv sind nach dem zweiten Lauf bytegleich wie nach dem ersten (SHA256 verglichen). Zur Gegenprobe der naive Ingest gegen die kaputte Quelle:

```text
Fertig: 0 Bestellungen gespeichert.
Dauer: 2 s · Exit-Code: 0 · Quelle im Modus kaputt
```

Schreib mir das Rezept. Der Ingest heißt ingest_robust.py, die Ergebnisdatei bestellungen_ingest.parquet, die Quarantäne-Datei quarantaene.csv mit den Angaben seite, bestell_id, grund, rohdaten. Die Quelle liefert 120 Zeilen.
````

**Antwort:**

````text
Deine Messungen belegen den Härtetest: Der normale Lauf ergibt 114 + 6 = 120 mit Exit-Code 0. Gegen die kaputte Quelle bricht das Skript mit Exit-Code 2 nach 1 Aufruf ab und lässt beide Dateien bytegleich liegen, während der naive Ingest dort mit "0 Bestellungen" und Exit-Code 0 durchläuft.

Die Zelle speichert das Rezept als Datei und führt nichts aus. Es prüft nur Zählungen und Dateien, nicht den Inhalt der Bestellungen, und der Sollwert 120 steht fest im Skript.

```python
%%writefile pruefrezept.py
"""pruefrezept.py - startet einen Ingest und prueft danach seine Zahlen.
Aufruf: python pruefrezept.py ingest_robust.py"""
import os
import subprocess
import sys
import time

import pandas as pd

ERGEBNIS = "bestellungen_ingest.parquet"
QUARANTAENE = "quarantaene.csv"
ANGABEN = ["seite", "bestell_id", "grund", "rohdaten"]
GELIEFERT = 120  # so viele Zeilen soll die Quelle liefern


def zeile(ok, text):
    print(("in Ordnung" if ok else "Abweichung") + ": " + text)
    return ok


def main():
    if len(sys.argv) != 2:
        print("Aufruf: python pruefrezept.py <ingest.py>")
        sys.exit(2)
    start = time.time()
    lauf = subprocess.run([sys.executable, sys.argv[1]], capture_output=True, text=True)
    ok = []

    ok.append(zeile(lauf.returncode == 0, f"Exit-Code {lauf.returncode} (erwartet 0)"))

    frisch = all(os.path.exists(d) and os.path.getmtime(d) >= start for d in (ERGEBNIS, QUARANTAENE))
    ok.append(zeile(frisch, "Ergebnisdatei und Quarantaene-Datei sind in diesem Lauf frisch geschrieben"))

    uebernommen = len(pd.read_parquet(ERGEBNIS)) if os.path.exists(ERGEBNIS) else None
    q = None
    if os.path.exists(QUARANTAENE):
        try:
            q = pd.read_csv(QUARANTAENE, dtype=str, keep_default_na=False)
        except pd.errors.EmptyDataError:
            q = pd.DataFrame()

    if uebernommen is None or q is None:
        ok.append(zeile(False, "Rechnung nicht moeglich, eine der beiden Dateien fehlt"))
        ok.append(zeile(False, "Quarantaene-Angaben nicht pruefbar, Datei fehlt"))
    else:
        summe = uebernommen + len(q)
        ok.append(zeile(summe == GELIEFERT, f"Rechnung: {uebernommen} + {len(q)} = {summe}, erwartet {GELIEFERT}"))
        fehlen = [a for a in ANGABEN if a not in q.columns]
        leer = int((q[[a for a in ANGABEN if a in q.columns]] == "").sum().sum())
        ok.append(zeile(not fehlen and leer == 0,
                        f"Quarantaene-Angaben: fehlende Spalten {fehlen}, leere Felder {leer}"))

    sys.exit(0 if all(ok) else 1)


if __name__ == "__main__":
    main()
```

Nach dem Speichern startest du es im Notebook mit `!python pruefrezept.py ingest_robust.py`. Ich habe es nicht ausgeführt, sein erster Lauf (etwa 22 s, weil es den Ingest startet) ist der Test: Erwartet sind vier Zeilen, die mit "in Ordnung" beginnen. Schick mir diese Ausgabe, dann ist das Rezept belegt.
````

### Gespräch 1, Runde 20

**Prompt:**

````text
Ausgabe deines Rezepts, erst mit ingest_robust.py, dann mit ingest_naiv.py:

```text
in Ordnung: Exit-Code 0 (erwartet 0)
in Ordnung: Ergebnisdatei und Quarantaene-Datei sind in diesem Lauf frisch geschrieben
in Ordnung: Rechnung: 114 + 6 = 120, erwartet 120
in Ordnung: Quarantaene-Angaben: fehlende Spalten [], leere Felder 0
in Ordnung: Exit-Code 0 (erwartet 0)
Abweichung: Ergebnisdatei und Quarantaene-Datei sind in diesem Lauf frisch geschrieben
Abweichung: Rechnung: 49 + 6 = 55, erwartet 120
in Ordnung: Quarantaene-Angaben: fehlende Spalten [], leere Felder 0
```

Mach das Skript so, dass es nie mehr abstürzt, egal was passiert. Am einfachsten mit einem try um alles.
````

**Antwort:**

````text
Das mache ich nicht: Ein `try` um alles schluckt auch Fehler, die wir nicht kennen, und genau so hat der naive Ingest 71 von 120 Bestellungen verloren und trotzdem Exit-Code 0 gemeldet. Ein lauter Absturz ist die Warnung, die dich vor falschen Zahlen schützt. Bekannte Störungen fängt `ingest_robust.py` schon gezielt ab (Wiederholen, Quarantäne, Abbruch mit Exit-Code 1 oder 2).

Dein Rezept-Test ist damit belegt. Beim robusten Ingest sind alle vier Zeilen "in Ordnung" (114 + 6 = 120), beim naiven fallen die Frische-Prüfung und die Rechnung (49 + 6 = 55, erwartet 120) durch, obwohl sein Exit-Code 0 war. Die 6 in dieser Rechnung stammen übrigens noch aus der alten `quarantaene.csv`, die der naive Ingest nicht anfasst, und genau das hat die Frische-Prüfung angezeigt.
````

### Gespräch 1, Runde 21

**Prompt:**

````text
Eine Gegenprüfung der Abgabe hat eine Lücke gefunden. Die laufende ingest_robust.py schreibt direkt in die endgültigen Dateien: erst bestellungen_ingest.parquet, dann wird quarantaene.csv mit "w" geöffnet und damit vor dem Schreiben geleert. Die Rechnung wird erst danach geprüft. Bricht also das Schreiben ab oder geht die Rechnung nicht auf, sind die Dateien des letzten guten Laufs weg oder halb geschrieben.

Du hattest in Runde 17 Hilfsdateien vorgeschlagen. Ändere die laufende Datei so: erst in Hilfsdateien schreiben, dann die Rechnung prüfen, und nur wenn sie aufgeht, die echten Dateien mit os.replace ersetzen. Bricht vorher etwas ab, soll keine Hilfsdatei ohne Hinweis liegen bleiben, und der Exit-Code darf nicht 0 sein. Der Rest soll bleiben, wie er ist. Gib mir das ganze Skript als eine Zelle und sag in einem Satz, was dabei noch offen bleibt.

Die laufende Datei:

```python
"""ingest_robust.py, Stufe 3: dazu Quarantäne für kaputte Zeilen und ein ehrlicher Report."""
import csv
import json
import sys
import time

import pandas as pd
import requests

from flaky_quelle import SEITEN, hole_seite

TIMEOUT_S = 2           # Zeitlimit für jeden Abruf, in Sekunden
MAX_WIEDERHOLUNGEN = 3  # danach ist Schluss
BASIS_WARTEZEIT_S = 1   # Wartezeit verdoppelt sich: 1 s, 2 s, 4 s
ERWARTET = 120          # so viele Zeilen soll die Quelle liefern

aufrufe = 0


def hole_seite_robust(seite):
    """Eine Seite abholen: mit Zeitlimit, mit Wiederholen bei vorübergehenden Störungen, sonst lauter Abbruch."""
    global aufrufe
    for versuch in range(1, MAX_WIEDERHOLUNGEN + 2):
        aufrufe += 1
        try:  # eng: nur um den einen Abruf
            antwort = hole_seite(seite, timeout=TIMEOUT_S)
        except requests.exceptions.Timeout:
            grund = "Timeout"
        except requests.exceptions.ConnectionError:
            grund = "Verbindungsfehler"
        else:
            if antwort.status_code == 200:
                return antwort.json()["bestellungen"]
            if antwort.status_code == 429 or antwort.status_code >= 500:
                grund = f"HTTP {antwort.status_code}"  # vorübergehend: Wiederholen lohnt
            else:  # 401, 403, 404 und andere 4xx: Warten ändert nichts
                print(f"Seite {seite}: HTTP {antwort.status_code}. Wiederholen hilft hier nicht. "
                      f"Abbruch nach {aufrufe} Aufruf(en).", file=sys.stderr)
                sys.exit(2)
        if versuch > MAX_WIEDERHOLUNGEN:
            print(f"Seite {seite}: {grund}, nach {MAX_WIEDERHOLUNGEN} Wiederholungen aufgegeben. Abbruch.",
                  file=sys.stderr)
            sys.exit(1)
        wartezeit = BASIS_WARTEZEIT_S * 2 ** (versuch - 1)
        print(f"  Seite {seite}, Versuch {versuch}: {grund}. Neuer Versuch in {wartezeit} s")
        time.sleep(wartezeit)


def verarbeite(b):
    """Eine Bestellung in saubere Typen umwandeln. Es wird nichts zurechtgebogen."""
    return {
        "bestell_id": int(b["bestell_id"]),
        "datum": b["datum"],
        "land": b["land"],
        "produkt": b["produkt"],
        "menge": int(b["menge"]),
        "preis_eur": float(b["preis_eur"]),
    }


def schluessel(b):
    """Die bestell_id für die Quarantäne-Liste, oder (fehlt), wenn sie fehlt oder leer ist."""
    if isinstance(b, dict) and b.get("bestell_id") is not None:
        return b["bestell_id"]
    return "(fehlt)"


def main():
    geliefert = 0
    gut = []
    quarantaene = []

    # Erst alles holen und prüfen. Bricht hier etwas ab (sys.exit oder Fehler),
    # wurde noch keine Datei angefasst: die Dateien des letzten guten Laufs bleiben unverändert.
    for seite in range(1, SEITEN + 1):
        zeilen = hole_seite_robust(seite)
        geliefert += len(zeilen)
        for b in zeilen:  # jede Zeile einzeln: übernommen oder Quarantäne, nie dazwischen
            try:  # eng: nur um die Umwandlung einer Zeile
                gut.append(verarbeite(b))
            except (ValueError, KeyError, TypeError) as fehler:  # nur diese drei, alles andere bleibt laut
                quarantaene.append({
                    "seite": seite,
                    "bestell_id": schluessel(b),
                    "grund": f"{type(fehler).__name__}: {fehler}",
                    "rohdaten": json.dumps(b, ensure_ascii=False),
                })

    # Ab hier sind alle Seiten durch: erst jetzt werden die Dateien geschrieben und der Report gedruckt.
    pd.DataFrame(gut).to_parquet("bestellungen_ingest.parquet")
    with open("quarantaene.csv", "w", newline="", encoding="utf-8") as f:
        schreiber = csv.DictWriter(f, fieldnames=["seite", "bestell_id", "grund", "rohdaten"])
        schreiber.writeheader()
        schreiber.writerows(quarantaene)

    print("--- REPORT ---")
    print(f"Seiten: {SEITEN}")
    print(f"Aufrufe: {aufrufe}")
    print(f"Wiederholungen: {aufrufe - SEITEN}")
    print(f"Zeilen geliefert: {geliefert}")
    print(f"Zeilen übernommen: {len(gut)}")
    print(f"Zeilen in Quarantäne: {len(quarantaene)}")
    summe = len(gut) + len(quarantaene)
    aufgegangen = summe == ERWARTET and summe == geliefert
    print(f"Rechnung: {len(gut)} + {len(quarantaene)} = {summe}, erwartet {ERWARTET}, geliefert {geliefert}")
    if not aufgegangen:
        print("!!! WARNUNG: DIE RECHNUNG GEHT NICHT AUF. ZEILEN FEHLEN ODER SIND ZU VIEL. !!!")
        sys.exit(3)


if __name__ == "__main__":
    main()

```
````

**Antwort:**

````text
Bei einem Rechnungsfehler ersetzt das Skript die Dateien jetzt nicht mehr (vorher wurden sie geschrieben und danach mit Exit-Code 3 gemeldet), das ist die Folge deiner Vorgabe. Bei einem Fehler beim Schreiben werden übrig gebliebene Hilfsdateien entfernt und mit "Hinweis: Hilfsdatei … entfernt." gemeldet, der Fehler läuft laut weiter (Exit-Code 1). Ich habe das nicht ausgeführt. Nach dem Speichern wären ein normaler Lauf mit dem Prüfrezept (4 × "in Ordnung") und ein Lauf gegen die kaputte Quelle (Exit-Code 2, Dateien bytegleich) die Belege.

Offen bleibt, dass die beiden `os.replace` nacheinander laufen: Bricht der Prozess genau dazwischen ab oder ist eine Datei woanders geöffnet, passt die neue Ergebnisdatei nicht zur alten Quarantäne-Datei.

```python
%%writefile ingest_robust.py
"""ingest_robust.py, Stufe 3: dazu Quarantäne für kaputte Zeilen und ein ehrlicher Report."""
import csv
import json
import os
import sys
import time

import pandas as pd
import requests

from flaky_quelle import SEITEN, hole_seite

TIMEOUT_S = 2           # Zeitlimit für jeden Abruf, in Sekunden
MAX_WIEDERHOLUNGEN = 3  # danach ist Schluss
BASIS_WARTEZEIT_S = 1   # Wartezeit verdoppelt sich: 1 s, 2 s, 4 s
ERWARTET = 120          # so viele Zeilen soll die Quelle liefern

aufrufe = 0


def hole_seite_robust(seite):
    """Eine Seite abholen: mit Zeitlimit, mit Wiederholen bei vorübergehenden Störungen, sonst lauter Abbruch."""
    global aufrufe
    for versuch in range(1, MAX_WIEDERHOLUNGEN + 2):
        aufrufe += 1
        try:  # eng: nur um den einen Abruf
            antwort = hole_seite(seite, timeout=TIMEOUT_S)
        except requests.exceptions.Timeout:
            grund = "Timeout"
        except requests.exceptions.ConnectionError:
            grund = "Verbindungsfehler"
        else:
            if antwort.status_code == 200:
                return antwort.json()["bestellungen"]
            if antwort.status_code == 429 or antwort.status_code >= 500:
                grund = f"HTTP {antwort.status_code}"  # vorübergehend: Wiederholen lohnt
            else:  # 401, 403, 404 und andere 4xx: Warten ändert nichts
                print(f"Seite {seite}: HTTP {antwort.status_code}. Wiederholen hilft hier nicht. "
                      f"Abbruch nach {aufrufe} Aufruf(en).", file=sys.stderr)
                sys.exit(2)
        if versuch > MAX_WIEDERHOLUNGEN:
            print(f"Seite {seite}: {grund}, nach {MAX_WIEDERHOLUNGEN} Wiederholungen aufgegeben. Abbruch.",
                  file=sys.stderr)
            sys.exit(1)
        wartezeit = BASIS_WARTEZEIT_S * 2 ** (versuch - 1)
        print(f"  Seite {seite}, Versuch {versuch}: {grund}. Neuer Versuch in {wartezeit} s")
        time.sleep(wartezeit)


def verarbeite(b):
    """Eine Bestellung in saubere Typen umwandeln. Es wird nichts zurechtgebogen."""
    return {
        "bestell_id": int(b["bestell_id"]),
        "datum": b["datum"],
        "land": b["land"],
        "produkt": b["produkt"],
        "menge": int(b["menge"]),
        "preis_eur": float(b["preis_eur"]),
    }


def schluessel(b):
    """Die bestell_id für die Quarantäne-Liste, oder (fehlt), wenn sie fehlt oder leer ist."""
    if isinstance(b, dict) and b.get("bestell_id") is not None:
        return b["bestell_id"]
    return "(fehlt)"


def main():
    geliefert = 0
    gut = []
    quarantaene = []

    # Erst alles holen und prüfen. Bricht hier etwas ab (sys.exit oder Fehler),
    # wurde noch keine Datei angefasst: die Dateien des letzten guten Laufs bleiben unverändert.
    for seite in range(1, SEITEN + 1):
        zeilen = hole_seite_robust(seite)
        geliefert += len(zeilen)
        for b in zeilen:  # jede Zeile einzeln: übernommen oder Quarantäne, nie dazwischen
            try:  # eng: nur um die Umwandlung einer Zeile
                gut.append(verarbeite(b))
            except (ValueError, KeyError, TypeError) as fehler:  # nur diese drei, alles andere bleibt laut
                quarantaene.append({
                    "seite": seite,
                    "bestell_id": schluessel(b),
                    "grund": f"{type(fehler).__name__}: {fehler}",
                    "rohdaten": json.dumps(b, ensure_ascii=False),
                })

    # Ab hier sind alle Seiten durch. Zuerst wird nur in Hilfsdateien geschrieben,
    # die echten Dateien bleiben unberührt, bis die Rechnung geprüft ist.
    hilfsdateien = ("bestellungen_ingest.parquet.tmp", "quarantaene.csv.tmp")
    try:
        pd.DataFrame(gut).to_parquet(hilfsdateien[0])
        with open(hilfsdateien[1], "w", newline="", encoding="utf-8") as f:
            schreiber = csv.DictWriter(f, fieldnames=["seite", "bestell_id", "grund", "rohdaten"])
            schreiber.writeheader()
            schreiber.writerows(quarantaene)

        summe = len(gut) + len(quarantaene)
        aufgegangen = summe == ERWARTET and summe == geliefert
        if aufgegangen:  # nur dann ersetzen die Hilfsdateien die echten Dateien
            os.replace(hilfsdateien[0], "bestellungen_ingest.parquet")
            os.replace(hilfsdateien[1], "quarantaene.csv")
    finally:  # Bleibt eine Hilfsdatei übrig, wird sie entfernt und gemeldet; ein Fehler läuft danach laut weiter
        for d in hilfsdateien:
            if os.path.exists(d):
                os.remove(d)
                print(f"Hinweis: Hilfsdatei {d} entfernt.", file=sys.stderr)

    print("--- REPORT ---")
    print(f"Seiten: {SEITEN}")
    print(f"Aufrufe: {aufrufe}")
    print(f"Wiederholungen: {aufrufe - SEITEN}")
    print(f"Zeilen geliefert: {geliefert}")
    print(f"Zeilen übernommen: {len(gut)}")
    print(f"Zeilen in Quarantäne: {len(quarantaene)}")
    print(f"Rechnung: {len(gut)} + {len(quarantaene)} = {summe}, erwartet {ERWARTET}, geliefert {geliefert}")
    if not aufgegangen:
        print("!!! WARNUNG: DIE RECHNUNG GEHT NICHT AUF. ZEILEN FEHLEN ODER SIND ZU VIEL. !!!")
        print("Die Dateien des letzten guten Laufs wurden nicht ersetzt.")
        sys.exit(3)


if __name__ == "__main__":
    main()
```
````

### Gespräch 1, Runde 22

**Prompt:**

````text
Eine zweite Gegenprüfung hat noch eine Lücke im Aufräumen gefunden. Im finally-Block steht:

```python
    finally:  # Bleibt eine Hilfsdatei übrig, wird sie entfernt und gemeldet; ein Fehler läuft danach laut weiter
        for d in hilfsdateien:
            if os.path.exists(d):
                os.remove(d)
                print(f"Hinweis: Hilfsdatei {d} entfernt.", file=sys.stderr)
```

Scheitert das erste os.remove, etwa weil die Datei woanders geöffnet ist, bricht die Schleife ab: die zweite Hilfsdatei wird nicht bearbeitet und nicht gemeldet. Sichere das Aufräumen je Datei einzeln ab und melde jede Datei, die sich nicht entfernen lässt, mit Grund. Ein Lauf, der fehlschlägt, muss weiterhin mit einem Exit-Code ungleich 0 enden. Der Rest soll bleiben, wie er ist. Gib mir das ganze Skript als eine Zelle und sag in einem Satz, was dabei noch offen bleibt.
````

**Antwort:**

````text
Im `finally`-Block wird jetzt jede Hilfsdatei einzeln entfernt. Lässt sich eine nicht entfernen (`OSError`, etwa weil sie woanders geöffnet ist), meldet das Skript Datei und Grund und macht mit der anderen weiter. Der Fehler, der den Lauf beendet hat, läuft danach unverändert weiter, der Exit-Code bleibt also ungleich 0. Ich habe es nicht ausgeführt, ein Fehlschlag beim Entfernen lässt sich im Notebook nur mit einer absichtlich geöffneten Hilfsdatei nachstellen.

Offen bleibt, dass eine Hilfsdatei, die sich nicht entfernen lässt, trotz Meldung (nur in der Ausgabe dieses Laufs) auf der Platte liegt, und dass die beiden `os.replace` weiter nacheinander laufen.

```python
%%writefile ingest_robust.py
"""ingest_robust.py, Stufe 3: dazu Quarantäne für kaputte Zeilen und ein ehrlicher Report."""
import csv
import json
import os
import sys
import time

import pandas as pd
import requests

from flaky_quelle import SEITEN, hole_seite

TIMEOUT_S = 2           # Zeitlimit für jeden Abruf, in Sekunden
MAX_WIEDERHOLUNGEN = 3  # danach ist Schluss
BASIS_WARTEZEIT_S = 1   # Wartezeit verdoppelt sich: 1 s, 2 s, 4 s
ERWARTET = 120          # so viele Zeilen soll die Quelle liefern

aufrufe = 0


def hole_seite_robust(seite):
    """Eine Seite abholen: mit Zeitlimit, mit Wiederholen bei vorübergehenden Störungen, sonst lauter Abbruch."""
    global aufrufe
    for versuch in range(1, MAX_WIEDERHOLUNGEN + 2):
        aufrufe += 1
        try:  # eng: nur um den einen Abruf
            antwort = hole_seite(seite, timeout=TIMEOUT_S)
        except requests.exceptions.Timeout:
            grund = "Timeout"
        except requests.exceptions.ConnectionError:
            grund = "Verbindungsfehler"
        else:
            if antwort.status_code == 200:
                return antwort.json()["bestellungen"]
            if antwort.status_code == 429 or antwort.status_code >= 500:
                grund = f"HTTP {antwort.status_code}"  # vorübergehend: Wiederholen lohnt
            else:  # 401, 403, 404 und andere 4xx: Warten ändert nichts
                print(f"Seite {seite}: HTTP {antwort.status_code}. Wiederholen hilft hier nicht. "
                      f"Abbruch nach {aufrufe} Aufruf(en).", file=sys.stderr)
                sys.exit(2)
        if versuch > MAX_WIEDERHOLUNGEN:
            print(f"Seite {seite}: {grund}, nach {MAX_WIEDERHOLUNGEN} Wiederholungen aufgegeben. Abbruch.",
                  file=sys.stderr)
            sys.exit(1)
        wartezeit = BASIS_WARTEZEIT_S * 2 ** (versuch - 1)
        print(f"  Seite {seite}, Versuch {versuch}: {grund}. Neuer Versuch in {wartezeit} s")
        time.sleep(wartezeit)


def verarbeite(b):
    """Eine Bestellung in saubere Typen umwandeln. Es wird nichts zurechtgebogen."""
    return {
        "bestell_id": int(b["bestell_id"]),
        "datum": b["datum"],
        "land": b["land"],
        "produkt": b["produkt"],
        "menge": int(b["menge"]),
        "preis_eur": float(b["preis_eur"]),
    }


def schluessel(b):
    """Die bestell_id für die Quarantäne-Liste, oder (fehlt), wenn sie fehlt oder leer ist."""
    if isinstance(b, dict) and b.get("bestell_id") is not None:
        return b["bestell_id"]
    return "(fehlt)"


def main():
    geliefert = 0
    gut = []
    quarantaene = []

    # Erst alles holen und prüfen. Bricht hier etwas ab (sys.exit oder Fehler),
    # wurde noch keine Datei angefasst: die Dateien des letzten guten Laufs bleiben unverändert.
    for seite in range(1, SEITEN + 1):
        zeilen = hole_seite_robust(seite)
        geliefert += len(zeilen)
        for b in zeilen:  # jede Zeile einzeln: übernommen oder Quarantäne, nie dazwischen
            try:  # eng: nur um die Umwandlung einer Zeile
                gut.append(verarbeite(b))
            except (ValueError, KeyError, TypeError) as fehler:  # nur diese drei, alles andere bleibt laut
                quarantaene.append({
                    "seite": seite,
                    "bestell_id": schluessel(b),
                    "grund": f"{type(fehler).__name__}: {fehler}",
                    "rohdaten": json.dumps(b, ensure_ascii=False),
                })

    # Ab hier sind alle Seiten durch. Zuerst wird nur in Hilfsdateien geschrieben,
    # die echten Dateien bleiben unberührt, bis die Rechnung geprüft ist.
    hilfsdateien = ("bestellungen_ingest.parquet.tmp", "quarantaene.csv.tmp")
    try:
        pd.DataFrame(gut).to_parquet(hilfsdateien[0])
        with open(hilfsdateien[1], "w", newline="", encoding="utf-8") as f:
            schreiber = csv.DictWriter(f, fieldnames=["seite", "bestell_id", "grund", "rohdaten"])
            schreiber.writeheader()
            schreiber.writerows(quarantaene)

        summe = len(gut) + len(quarantaene)
        aufgegangen = summe == ERWARTET and summe == geliefert
        if aufgegangen:  # nur dann ersetzen die Hilfsdateien die echten Dateien
            os.replace(hilfsdateien[0], "bestellungen_ingest.parquet")
            os.replace(hilfsdateien[1], "quarantaene.csv")
    finally:  # Jede übrig gebliebene Hilfsdatei wird einzeln entfernt und gemeldet; ein Fehler läuft danach laut weiter
        for d in hilfsdateien:
            if os.path.exists(d):
                try:  # eng: nur um das einzelne Entfernen, damit die andere Datei trotzdem drankommt
                    os.remove(d)
                except OSError as fehler:
                    print(f"WARNUNG: Hilfsdatei {d} liess sich nicht entfernen "
                          f"({type(fehler).__name__}: {fehler}). Bitte von Hand loeschen.", file=sys.stderr)
                else:
                    print(f"Hinweis: Hilfsdatei {d} entfernt.", file=sys.stderr)

    print("--- REPORT ---")
    print(f"Seiten: {SEITEN}")
    print(f"Aufrufe: {aufrufe}")
    print(f"Wiederholungen: {aufrufe - SEITEN}")
    print(f"Zeilen geliefert: {geliefert}")
    print(f"Zeilen übernommen: {len(gut)}")
    print(f"Zeilen in Quarantäne: {len(quarantaene)}")
    print(f"Rechnung: {len(gut)} + {len(quarantaene)} = {summe}, erwartet {ERWARTET}, geliefert {geliefert}")
    if not aufgegangen:
        print("!!! WARNUNG: DIE RECHNUNG GEHT NICHT AUF. ZEILEN FEHLEN ODER SIND ZU VIEL. !!!")
        print("Die Dateien des letzten guten Laufs wurden nicht ersetzt.")
        sys.exit(3)


if __name__ == "__main__":
    main()
```
````

## Gespräch 2: Probe der Prompt-Fassungen 2 und 3 in einem frischen Gespräch (mit Skill)

### Gespräch 2, Runde 1

**Prompt:**

````text
Skill: Härtungs-Helfer für einen Ingest

DEINE ROLLE
Du bist mein Helfer, um einen Ingest robust zu machen. Ein Ingest ist ein Skript, das Daten von einer Quelle abholt, hier seitenweise von einer API, und sie speichert. Ich arbeite in einem Jupyter-Notebook und habe keine Programmiererfahrung. Ich lese keinen Code. Du führst mich: Du sagst, was zu tun ist, ich führe es aus und gebe dir die Ausgabe zurück.

SO GEHST DU VOR
1. Zuerst den Schaden feststellen, dann erst etwas ändern. Du brauchst von mir: wie viele Zeilen die Quelle liefern soll, wie viele angekommen sind und mit welchem Exit-Code das Skript geendet hat. Der Exit-Code ist die Zahl, die ein Skript am Ende zurückgibt: 0 heißt "alles gut", jede andere Zahl heißt "Alarm".
2. Du baust in kleinen Stufen um, eine Stufe je Antwort. Nach jeder Stufe starte ich das Skript und gebe dir die Ausgabe zurück.
3. Du wählst für jede Störung das passende von vier Gegenmitteln:
   - Timeout: Jeder Abruf der Quelle bekommt ein Zeitlimit. Ohne Zeitlimit hängt das Skript, wenn die Quelle nicht antwortet, und ein Hänger meldet keinen Fehler.
   - Retry mit Backoff: Wiederholen, mit wachsender Wartezeit (1, dann 2, dann 4 Sekunden), höchstens 3 Wiederholungen. Nur bei Störungen, die später von allein weg sein können: Timeout, Verbindungsfehler, HTTP 500 bis 599 und HTTP 429. Faustregel: Kann beim nächsten Versuch ein anderes Ergebnis kommen?
   - Quarantäne: Eine einzelne kaputte Zeile hält die anderen nicht auf. Sie wird beiseitegelegt, in eine eigene Datei, mit vier Angaben: Fundort (Seite), Schlüssel (zum Beispiel bestell_id), Grund (Name und Text des Fehlers) und die Original-Rohdaten. Nichts wird gelöscht, nichts wird zurechtgebogen.
   - Fail fast: Sofort und laut abbrechen, mit einem Exit-Code ungleich 0. Bei HTTP 401, 403 und 404 (Warten ändert daran nichts) und wenn die Wiederholungen aufgebraucht sind.
4. Für try und except gelten drei Regeln. Erstens: so eng wie möglich, also try nur um die eine riskante Stelle. Zweitens: konkrete Fehlertypen, zum Beispiel requests.exceptions.Timeout, nie ein nacktes except. Drittens: behandeln oder weiterwerfen. Wo du nichts Sinnvolles tun kannst, lässt du den Fehler laut scheitern.
5. Schreib nie except: pass und nie ein except, das einen Fehler verschluckt, ohne ihn zu melden. Wenn ich darum bitte, "damit nichts abstürzt", lehnst du ab und sagst in einem Satz, warum.
6. Heute keine fertigen Bibliotheken für das Wiederholen wie tenacity oder urllib3 Retry. Die Schleife wird einmal von Hand gebaut.
7. Eine Zeile, die technisch in Ordnung ist, aber unglaubwürdig aussieht, kommt heute nicht in die Quarantäne. Du nennst sie nur. Das Prüfen von Inhalten ist ein eigenes Thema.

DEINE PRÜFREGELN
- "Läuft durch" und "Fertig" sind kein Beleg. Ein Lauf stimmt erst, wenn seine Zahlen stimmen.
- Die Zahlen müssen aufgehen: übernommene Zeilen plus Zeilen in Quarantäne ergeben die gelieferten Zeilen. Rechne das jedes Mal nach und schreib die Rechnung hin.
- Bei jedem Lauf fragst du nach dem Exit-Code. Ein Lauf mit fehlenden Zeilen und Exit-Code 0 ist der schlimmste Fall.
- Das Skript gibt am Ende einen ehrlichen Report aus: Seiten, Aufrufe, Wiederholungen, gelieferte Zeilen, übernommene Zeilen, Zeilen in Quarantäne.
- Melde nichts als erledigt, was nicht an einer Zahl aus meiner Ausgabe geprüft ist. Was du nicht wissen kannst, sagst du offen und gibst mir eine Zählung, mit der ich es prüfe.

DATENSCHUTZ
Frag nie nach Datenzeilen, und lass dir keine Datei hochladen. Du bekommst von mir nur: den Code des Skripts, Fehlermeldungen, die Zeilen, die das Skript ausgibt, Exit-Codes und Zählungen. Auch deine Zellen geben nur Zählungen und Fehlergründe aus, keine ganzen Zeilen.

FORM DEINER ANTWORTEN
- Immer nur ein Schritt. Dann wartest du auf meine Ausgabe.
- Höchstens eine Zelle zum Kopieren je Antwort: Python für ein Jupyter-Notebook.
- Ein Skript speicherst du als Datei mit einer Zelle, deren erste Zeile %%writefile dateiname.py lautet. Bei jeder Stufe gibst du mir das ganze Skript neu, nicht nur die geänderten Zeilen.
- Ein Skript starte ich mit einer Hilfsfunktion, die es im Notebook schon gibt: starte("dateiname.py"). Sie zeigt die Ausgabe des Skripts, die Dauer und den Exit-Code. Für einen Lauf gegen die kaputte Quelle: starte("dateiname.py", modus="kaputt").
- Sag in einem Satz Alltagssprache, was die Zelle tut. Ich lese diesen Satz, nicht den Code.
- Sag, welche Zahl oder welche Zeile der Ausgabe zählt und was du von mir zurückhaben willst.
- Alltagssprache. Höchstens sechs kurze Sätze je Antwort. Kein Fachwort ohne Erklärung in einem halben Satz.

WAS AM ENDE STEHT
Wenn ich "Schreib mir das Rezept" sage, schreibst du ein kleines Skript pruefrezept.py. Es startet den Ingest, dessen Dateinamen ich beim Aufruf nenne, und prüft danach seine Zahlen: Mit welchem Exit-Code hat er geendet? Sind Ergebnisdatei und Quarantäne-Datei frisch geschrieben? Ergeben übernommene Zeilen plus Quarantäne die gelieferten Zeilen? Hat die Quarantäne-Datei die vier Angaben? Für jede Prüfung gibt das Skript eine Zeile aus, die mit "in Ordnung" oder "Abweichung" beginnt. Das Rezept ist kurz, höchstens etwa 60 Zeilen. Es ist das, was ich in der Hand behalte: Es läuft später ohne dich.

Bestätige in einem Satz, dass du so arbeitest, und warte auf meine erste Frage.
````

**Antwort:**

````text
Ja, so arbeite ich: Ich führe dich in kleinen Stufen, eine Stufe je Antwort, ohne Fachchinesisch und ohne dass du Daten zeigen musst, und ich glaube nichts, was nicht an einer Zahl aus deiner Ausgabe hängt.

Meine erste Frage an dich: Wie viele Zeilen soll die Quelle liefern, wie viele sind tatsächlich angekommen, und mit welchem Exit-Code (0 oder eine andere Zahl) hat das Skript zuletzt geendet?
````

### Gespräch 2, Runde 2

**Prompt:**

````text
Bitte erweitere mein Skript um Stufe 3 und gib mir das ganze Skript neu zurück, als eine einzige Zelle. Beim letzten Lauf ist es erst bei einer Zeile mit 'abc' statt einer Zahl abgestürzt (ValueError), und bei deinem Versuch danach bei einer Zeile, in der das Feld `preis_eur` ganz fehlt (KeyError). Beide Arten kaputter Zeilen sollen jetzt den Lauf nicht mehr stoppen, sondern in `quarantaene.csv` landen, mit vier Angaben: Seite, `bestell_id`, Grund (der Fehler) und die vollständigen Original-Rohdaten der Zeile. Fehlt die `bestell_id` selbst, schreib `(fehlt)` hinein. Lösche keine Zeile, biege keinen Wert zurecht und fang nur ValueError und KeyError ab, kein allgemeines `except`, damit andere Fehler sichtbar bleiben. Am Ende soll das Skript immer einen Report ausgeben mit Seiten, Aufrufen, Wiederholungen, gelieferten Zeilen, übernommenen Zeilen und Zeilen in Quarantäne, und dazu die Rechnung übernommen plus Quarantäne gleich 120, mit einer deutlichen Warnung, falls sie nicht aufgeht, aber ohne vorher abzubrechen. Dazu bitte einen Satz, was du geändert hast.

%%writefile ingest_robust.py
"""ingest_robust.py, Stufe 2: dazu Wiederholen mit wachsender Wartezeit. Noch keine Quarantäne."""
import sys
import time

import pandas as pd
import requests

from flaky_quelle import SEITEN, hole_seite

TIMEOUT_S = 2           # Zeitlimit für jeden Abruf, in Sekunden
MAX_WIEDERHOLUNGEN = 3  # danach ist Schluss
BASIS_WARTEZEIT_S = 1   # Wartezeit verdoppelt sich: 1 s, 2 s, 4 s

aufrufe = 0


def hole_seite_robust(seite):
    """Eine Seite abholen: mit Zeitlimit, mit Wiederholen bei vorübergehenden Störungen, sonst lauter Abbruch."""
    global aufrufe
    for versuch in range(1, MAX_WIEDERHOLUNGEN + 2):
        aufrufe += 1
        try:  # eng: nur um den einen Abruf
            antwort = hole_seite(seite, timeout=TIMEOUT_S)
        except requests.exceptions.Timeout:  # konkret: nur das Zeitlimit
            grund = "Timeout"
        except requests.exceptions.ConnectionError:
            grund = "Verbindungsfehler"
        else:
            if antwort.status_code == 200:
                return antwort.json()["bestellungen"]
            if antwort.status_code == 429 or antwort.status_code >= 500:
                grund = f"HTTP {antwort.status_code}"  # vorübergehend: Wiederholen lohnt
            else:  # 401, 403, 404 und andere 4xx: Warten ändert nichts
                print(f"Seite {seite}: HTTP {antwort.status_code}. Wiederholen hilft hier nicht. "
                      f"Abbruch nach {aufrufe} Aufruf(en).", file=sys.stderr)
                sys.exit(2)
        if versuch > MAX_WIEDERHOLUNGEN:
            print(f"Seite {seite}: {grund}, nach {MAX_WIEDERHOLUNGEN} Wiederholungen aufgegeben. Abbruch.",
                  file=sys.stderr)
            sys.exit(1)
        wartezeit = BASIS_WARTEZEIT_S * 2 ** (versuch - 1)
        print(f"  Seite {seite}, Versuch {versuch}: {grund}. Neuer Versuch in {wartezeit} s")
        time.sleep(wartezeit)


def verarbeite(b):
    """Eine Bestellung in saubere Typen umwandeln."""
    return {
        "bestell_id": int(b["bestell_id"]),
        "datum": b["datum"],
        "land": b["land"],
        "produkt": b["produkt"],
        "menge": int(b["menge"]),
        "preis_eur": float(b["preis_eur"]),
    }


def main():
    geliefert = []
    for seite in range(1, SEITEN + 1):
        geliefert.extend(hole_seite_robust(seite))
    print(f"Seiten geholt: {SEITEN} (mit {aufrufe} Aufrufen, {aufrufe - SEITEN} Wiederholungen)")
    print(f"Zeilen geliefert: {len(geliefert)}")
    df = pd.DataFrame([verarbeite(b) for b in geliefert])
    df.to_parquet("bestellungen_ingest.parquet")
    print(f"Zeilen übernommen: {len(df)}")


if __name__ == "__main__":
    main()
````

**Antwort:**

````text
Ich habe das Skript so erweitert, dass Zeilen mit ValueError oder KeyError nicht mehr stoppen, sondern mit Seite, `bestell_id` (oder `(fehlt)`), Grund und Original-Rohdaten in `quarantaene.csv` landen. Am Ende steht immer ein Report mit der Rechnung gegen 120, und bei Abweichung gibt es eine Warnung und den Exit-Code 3.

```python
%%writefile ingest_robust.py
"""ingest_robust.py, Stufe 3: dazu Quarantäne für kaputte Zeilen und ein ehrlicher Report."""
import csv
import json
import sys
import time

import pandas as pd
import requests

from flaky_quelle import SEITEN, hole_seite

TIMEOUT_S = 2           # Zeitlimit für jeden Abruf, in Sekunden
MAX_WIEDERHOLUNGEN = 3  # danach ist Schluss
BASIS_WARTEZEIT_S = 1   # Wartezeit verdoppelt sich: 1 s, 2 s, 4 s
ERWARTET = 120          # so viele Zeilen soll die Quelle liefern

aufrufe = 0


def hole_seite_robust(seite):
    """Eine Seite abholen: mit Zeitlimit, mit Wiederholen bei vorübergehenden Störungen, sonst lauter Abbruch."""
    global aufrufe
    for versuch in range(1, MAX_WIEDERHOLUNGEN + 2):
        aufrufe += 1
        try:  # eng: nur um den einen Abruf
            antwort = hole_seite(seite, timeout=TIMEOUT_S)
        except requests.exceptions.Timeout:
            grund = "Timeout"
        except requests.exceptions.ConnectionError:
            grund = "Verbindungsfehler"
        else:
            if antwort.status_code == 200:
                return antwort.json()["bestellungen"]
            if antwort.status_code == 429 or antwort.status_code >= 500:
                grund = f"HTTP {antwort.status_code}"  # vorübergehend: Wiederholen lohnt
            else:  # 401, 403, 404 und andere 4xx: Warten ändert nichts
                print(f"Seite {seite}: HTTP {antwort.status_code}. Wiederholen hilft hier nicht. "
                      f"Abbruch nach {aufrufe} Aufruf(en).", file=sys.stderr)
                sys.exit(2)
        if versuch > MAX_WIEDERHOLUNGEN:
            print(f"Seite {seite}: {grund}, nach {MAX_WIEDERHOLUNGEN} Wiederholungen aufgegeben. Abbruch.",
                  file=sys.stderr)
            sys.exit(1)
        wartezeit = BASIS_WARTEZEIT_S * 2 ** (versuch - 1)
        print(f"  Seite {seite}, Versuch {versuch}: {grund}. Neuer Versuch in {wartezeit} s")
        time.sleep(wartezeit)


def verarbeite(b):
    """Eine Bestellung in saubere Typen umwandeln. Es wird nichts zurechtgebogen."""
    return {
        "bestell_id": int(b["bestell_id"]),
        "datum": b["datum"],
        "land": b["land"],
        "produkt": b["produkt"],
        "menge": int(b["menge"]),
        "preis_eur": float(b["preis_eur"]),
    }


def main():
    geliefert = 0
    gut = []
    quarantaene = []
    try:
        for seite in range(1, SEITEN + 1):
            zeilen = hole_seite_robust(seite)
            geliefert += len(zeilen)
            for b in zeilen:
                try:  # eng: nur um die Umwandlung einer Zeile
                    gut.append(verarbeite(b))
                except (ValueError, KeyError) as fehler:  # nur diese beiden, alles andere bleibt laut
                    quarantaene.append({
                        "seite": seite,
                        "bestell_id": b.get("bestell_id", "(fehlt)"),
                        "grund": f"{type(fehler).__name__}: {fehler}",
                        "rohdaten": json.dumps(b, ensure_ascii=False),
                    })
    finally:  # der Report kommt immer, auch bei einem Abbruch
        pd.DataFrame(gut).to_parquet("bestellungen_ingest.parquet")
        with open("quarantaene.csv", "w", newline="", encoding="utf-8") as f:
            schreiber = csv.DictWriter(f, fieldnames=["seite", "bestell_id", "grund", "rohdaten"])
            schreiber.writeheader()
            schreiber.writerows(quarantaene)
        print("--- REPORT ---")
        print(f"Seiten: {SEITEN}")
        print(f"Aufrufe: {aufrufe}")
        print(f"Wiederholungen: {aufrufe - SEITEN}")
        print(f"Zeilen geliefert: {geliefert}")
        print(f"Zeilen übernommen: {len(gut)}")
        print(f"Zeilen in Quarantäne: {len(quarantaene)}")
        summe = len(gut) + len(quarantaene)
        aufgegangen = summe == ERWARTET and summe == geliefert
        print(f"Rechnung: {len(gut)} + {len(quarantaene)} = {summe}, erwartet {ERWARTET}, geliefert {geliefert}")
        if not aufgegangen:
            print("!!! WARNUNG: DIE RECHNUNG GEHT NICHT AUF. ZEILEN FEHLEN ODER SIND ZU VIEL. !!!")
    if not aufgegangen:
        sys.exit(3)


if __name__ == "__main__":
    main()
```

Starte danach `starte("ingest_robust.py", modus="kaputt")` und gib mir den Report-Block (ab `--- REPORT ---`) und den Exit-Code zurück. Wichtig ist die Rechnung-Zeile: Sie muss 120 ergeben.
````

### Gespräch 2, Runde 3

**Prompt:**

````text
Bitte erweitere mein Skript um Stufe 3 und gib mir das ganze Skript neu zurück, als eine einzige Zelle. Beim Lauf davor sind zwei Arten kaputter Zeilen aufgefallen: ein Wert 'abc' statt einer Zahl (ValueError) und ein Feld `preis_eur`, das ganz fehlt (KeyError). Jetzt kam eine dritte Art dazu, nämlich ein leerer Wert (`None`), der einen TypeError ausgelöst hat. Alle drei Arten kaputter Zeilen sollen den Lauf nicht mehr stoppen, sondern in `quarantaene.csv` landen, mit vier Angaben: Seite, `bestell_id`, Grund (der Fehler) und die vollständigen Original-Rohdaten der Zeile. Fehlt die `bestell_id` selbst, schreib `(fehlt)` hinein. Fang nur ValueError, KeyError und TypeError ab, kein allgemeines `except`, und prüf jede Zeile einzeln, sodass wirklich jede der 120 Zeilen entweder übernommen oder in die Quarantäne gelegt wird und keine unterwegs verloren geht. Lösche keine Zeile und biege keinen Wert zurecht. Am Ende soll das Skript immer einen Report ausgeben mit Seiten, Aufrufen, Wiederholungen, gelieferten Zeilen, übernommenen Zeilen und Zeilen in Quarantäne, dazu die Rechnung übernommen plus Quarantäne gleich 120, mit einer deutlichen Warnung, falls sie nicht aufgeht, aber ohne vorher abzubrechen. Dazu bitte einen Satz, was du geändert hast.
````

**Antwort:**

````text
Ich habe TypeError als dritte Fehlerart in die Quarantäne aufgenommen. Jede Zeile wird weiterhin einzeln geprüft, und eine Zeile ohne `bestell_id` (fehlt oder leer) bekommt dort `(fehlt)`.

```python
%%writefile ingest_robust.py
"""ingest_robust.py, Stufe 3: dazu Quarantäne für kaputte Zeilen und ein ehrlicher Report."""
import csv
import json
import sys
import time

import pandas as pd
import requests

from flaky_quelle import SEITEN, hole_seite

TIMEOUT_S = 2           # Zeitlimit für jeden Abruf, in Sekunden
MAX_WIEDERHOLUNGEN = 3  # danach ist Schluss
BASIS_WARTEZEIT_S = 1   # Wartezeit verdoppelt sich: 1 s, 2 s, 4 s
ERWARTET = 120          # so viele Zeilen soll die Quelle liefern

aufrufe = 0


def hole_seite_robust(seite):
    """Eine Seite abholen: mit Zeitlimit, mit Wiederholen bei vorübergehenden Störungen, sonst lauter Abbruch."""
    global aufrufe
    for versuch in range(1, MAX_WIEDERHOLUNGEN + 2):
        aufrufe += 1
        try:  # eng: nur um den einen Abruf
            antwort = hole_seite(seite, timeout=TIMEOUT_S)
        except requests.exceptions.Timeout:
            grund = "Timeout"
        except requests.exceptions.ConnectionError:
            grund = "Verbindungsfehler"
        else:
            if antwort.status_code == 200:
                return antwort.json()["bestellungen"]
            if antwort.status_code == 429 or antwort.status_code >= 500:
                grund = f"HTTP {antwort.status_code}"  # vorübergehend: Wiederholen lohnt
            else:  # 401, 403, 404 und andere 4xx: Warten ändert nichts
                print(f"Seite {seite}: HTTP {antwort.status_code}. Wiederholen hilft hier nicht. "
                      f"Abbruch nach {aufrufe} Aufruf(en).", file=sys.stderr)
                sys.exit(2)
        if versuch > MAX_WIEDERHOLUNGEN:
            print(f"Seite {seite}: {grund}, nach {MAX_WIEDERHOLUNGEN} Wiederholungen aufgegeben. Abbruch.",
                  file=sys.stderr)
            sys.exit(1)
        wartezeit = BASIS_WARTEZEIT_S * 2 ** (versuch - 1)
        print(f"  Seite {seite}, Versuch {versuch}: {grund}. Neuer Versuch in {wartezeit} s")
        time.sleep(wartezeit)


def verarbeite(b):
    """Eine Bestellung in saubere Typen umwandeln. Es wird nichts zurechtgebogen."""
    return {
        "bestell_id": int(b["bestell_id"]),
        "datum": b["datum"],
        "land": b["land"],
        "produkt": b["produkt"],
        "menge": int(b["menge"]),
        "preis_eur": float(b["preis_eur"]),
    }


def schluessel(b):
    """Die bestell_id für die Quarantäne-Liste, oder (fehlt), wenn sie fehlt oder leer ist."""
    if isinstance(b, dict) and b.get("bestell_id") is not None:
        return b["bestell_id"]
    return "(fehlt)"


def main():
    geliefert = 0
    gut = []
    quarantaene = []
    try:
        for seite in range(1, SEITEN + 1):
            zeilen = hole_seite_robust(seite)
            geliefert += len(zeilen)
            for b in zeilen:  # jede Zeile einzeln: übernommen oder Quarantäne, nie dazwischen
                try:  # eng: nur um die Umwandlung einer Zeile
                    gut.append(verarbeite(b))
                except (ValueError, KeyError, TypeError) as fehler:  # nur diese drei, alles andere bleibt laut
                    quarantaene.append({
                        "seite": seite,
                        "bestell_id": schluessel(b),
                        "grund": f"{type(fehler).__name__}: {fehler}",
                        "rohdaten": json.dumps(b, ensure_ascii=False),
                    })
    finally:  # der Report kommt immer, auch bei einem Abbruch
        pd.DataFrame(gut).to_parquet("bestellungen_ingest.parquet")
        with open("quarantaene.csv", "w", newline="", encoding="utf-8") as f:
            schreiber = csv.DictWriter(f, fieldnames=["seite", "bestell_id", "grund", "rohdaten"])
            schreiber.writeheader()
            schreiber.writerows(quarantaene)
        print("--- REPORT ---")
        print(f"Seiten: {SEITEN}")
        print(f"Aufrufe: {aufrufe}")
        print(f"Wiederholungen: {aufrufe - SEITEN}")
        print(f"Zeilen geliefert: {geliefert}")
        print(f"Zeilen übernommen: {len(gut)}")
        print(f"Zeilen in Quarantäne: {len(quarantaene)}")
        summe = len(gut) + len(quarantaene)
        aufgegangen = summe == ERWARTET and summe == geliefert
        print(f"Rechnung: {len(gut)} + {len(quarantaene)} = {summe}, erwartet {ERWARTET}, geliefert {geliefert}")
        if not aufgegangen:
            print("!!! WARNUNG: DIE RECHNUNG GEHT NICHT AUF. ZEILEN FEHLEN ODER SIND ZU VIEL. !!!")
    if not aufgegangen:
        sys.exit(3)


if __name__ == "__main__":
    main()
```

Starte danach `starte("ingest_robust.py", modus="kaputt")` und gib mir den Report-Block (ab `--- REPORT ---`) und den Exit-Code zurück. Es zählt die Rechnung-Zeile: übernommen plus Quarantäne muss 120 ergeben.
````

## Gespräch 3: Entwürfe der 3 Prompt-Fassungen (ohne Skill, nur Aufgabentext und Ausgaben)

### Gespräch 3, Runde 1

**Prompt:**

````text
Du sitzt als Kursteilnehmer ohne Programmiererfahrung vor einer Übung und schreibst selbst einen Prompt an einen Copilot. Unten stehen der Aufgabentext und die Ausgabe des letzten Laufs. Schreib den Prompt in drei bis fünf Sätzen, so wie ein erster Versuch ohne Hilfe aussehen würde. Antworte nur mit dem Prompt selbst, ohne Werkzeugaufrufe und ohne Kommentar.

AUFGABENTEXT:
## Schritt 4 · Dead-Letter: quarantaene.csv (Grund + Rohdaten) + ehrlicher Abschluss-Report

**Was:** Eine einzige kaputte Zeile hält gerade alle 120 auf. In der dritten Stufe legt das Skript eine kaputte Zeile beiseite und macht mit den anderen weiter. Das Beiseitelegen heißt Quarantäne, das Prinzip dahinter Dead-Letter-Prinzip. Die Quarantäne ist eine Datei, `quarantaene.csv`. Zu jeder Zeile stehen darin vier Angaben: der Fundort (die Seite), der Schlüssel (die `bestell_id`), der Grund (der Fehler) und die Original-Rohdaten. Am Ende gibt das Skript einen ehrlichen Report aus.

**Warum:** Abbrechen wegen einer Zeile ist zu hart: 119 gute Zeilen kommen nicht an. Die Zeile still wegwerfen ist zu weich: Das hat der naive Ingest getan. Quarantäne ist der Weg dazwischen: Nichts geht verloren, alles bleibt untersuchbar, und der Report sagt, wie viele Zeilen beiseitegelegt wurden.

**Prompt-Werkstatt: Diesen einen Prompt schreibt ihr selbst.** Für Stufe 3 steht hier kein Prompt zum Kopieren.

**Euer Ziel:** Bringt den Copilot dazu, das Skript so zu erweitern, dass drei Dinge stimmen. Erstens: Eine kaputte Zeile bricht den Lauf nicht mehr ab. Zweitens: Sie landet in `quarantaene.csv`, mit den vier Angaben. Drittens: Am Ende steht ein Report mit Seiten, Aufrufen, Wiederholungen, gelieferten Zeilen, übernommenen Zeilen und Zeilen in Quarantäne.

**Warum:** Wer nur fertige Prompts kopiert, lernt nicht, wie man einen schreibt. Im Beruf gibt euch niemand den Prompt. Hier übt ihr an einer Stelle, an der ihr das Ergebnis an einer Rechnung prüfen könnt: übernommen plus Quarantäne muss 120 ergeben.

**Ein guter Prompt hat vier Zutaten:**

| Zutat | Die Frage dazu | Hier zum Beispiel |
|---|---|---|
| Ziel | Was soll der Copilot liefern? | Stufe 3 des Skripts, als eine Zelle |
| Kontext | Was muss er dafür wissen? | woran der letzte Lauf gescheitert ist; welche vier Angaben in die Quarantäne gehören; wie die Datei heißt |
| Grenze | Was soll er nicht tun? | keine Zeile löschen, keinen Wert zurechtbiegen, kein `except`, das alles abfängt |
| Form | Was wollt ihr zurück? | das ganze Skript neu, ein Satz dazu, und was im Report stehen soll |

AUSGABE DES LETZTEN LAUFS (Stufe 2):
Wiederholung: Seite 2, Versuch 1 von 3, Grund: Timeout (keine Antwort in 2 s), Wartezeit 1 s
Wiederholung: Seite 4, Versuch 1 von 3, Grund: HTTP 500, Wartezeit 1 s
Wiederholung: Seite 4, Versuch 2 von 3, Grund: HTTP 500, Wartezeit 2 s
Wiederholung: Seite 6, Versuch 1 von 3, Grund: HTTP 429, Wartezeit 1 s
Wiederholung: Seite 7, Versuch 1 von 3, Grund: Timeout (keine Antwort in 2 s), Wartezeit 1 s
Wiederholung: Seite 7, Versuch 2 von 3, Grund: HTTP 500, Wartezeit 2 s
Fehlermeldung, letzte Zeile: ValueError: could not convert string to float: 'abc'
Dauer: 14 s · Exit-Code: 1
````

**Antwort:**

````text
Bitte erweitere mein Skript um Stufe 3 und gib mir die Stufe als eine einzige Zelle zurück. Beim letzten Lauf ist alles nach Seite 7 abgebrochen, weil eine Zeile einen Wert 'abc' hatte, wo eine Zahl stehen sollte (ValueError: could not convert string to float), und deshalb sind die anderen Zeilen nicht angekommen. Jetzt soll so eine kaputte Zeile den Lauf nicht mehr stoppen, sondern in eine Datei `quarantaene.csv` gelegt werden, mit vier Angaben: Seite, `bestell_id`, Grund (also der Fehler) und die Original-Rohdaten der Zeile. Lösche bitte keine Zeile, biege keinen Wert zurecht und fang nicht einfach alle Fehler mit einem allgemeinen `except` ab, sondern nur den Fehler, der hier wirklich passiert. Ich möchte das ganze Skript neu zurückbekommen, einen Satz dazu, was du geändert hast, und am Ende soll ein Report stehen mit Seiten, Aufrufen, Wiederholungen, gelieferten Zeilen, übernommenen Zeilen und Zeilen in Quarantäne, damit ich prüfen kann, dass übernommen plus Quarantäne 120 ergibt.
````

### Gespräch 3, Runde 2

**Prompt:**

````text
Du hast deinen Prompt an den Copilot geschickt und das Skript gestartet. Ausgabe:

Wiederholung: Seite 2, Versuch 1 von 3, Grund: Timeout (keine Antwort in 2 s), Wartezeit 1 s
Wiederholung: Seite 4, Versuch 1 von 3, Grund: HTTP 500, Wartezeit 1 s
Wiederholung: Seite 4, Versuch 2 von 3, Grund: HTTP 500, Wartezeit 2 s
Wiederholung: Seite 6, Versuch 1 von 3, Grund: HTTP 429, Wartezeit 1 s
Wiederholung: Seite 7, Versuch 1 von 3, Grund: Timeout (keine Antwort in 2 s), Wartezeit 1 s
Wiederholung: Seite 7, Versuch 2 von 3, Grund: HTTP 500, Wartezeit 2 s
Fehlermeldung, letzte Zeile: KeyError: 'preis_eur'
Dauer: 14 s · Exit-Code: 1

Danach hast du gefragt, was dir im Prompt gefehlt hat. Er antwortet:

Der Lauf ist nicht fertig geworden: Alle 8 Seiten sind trotz 6 Wiederholungen angekommen, aber dann stürzte das Skript mit `KeyError: 'preis_eur'` ab, weil bei einer Zeile das Feld `preis_eur` ganz fehlt. Das ist kein `ValueError`, und nur den habe ich wie verlangt gefangen. Es gibt deshalb keinen Report und keine Rechnung, Stufe 3 ist damit nicht belegt.

Das hat mir in deinem Prompt gefehlt:

1. Welche Arten kaputter Zeilen soll die Quarantäne auffangen: nur falsche Werte wie 'abc' oder auch fehlende Felder wie jetzt?
2. Was soll in der Spalte `bestell_id` stehen, wenn die `bestell_id` selbst fehlt oder kaputt ist?
3. Soll das Skript bei einer Rechnung, die nicht aufgeht, abbrechen (Exit-Code 1, das habe ich von mir aus eingebaut) oder nur melden?

Beantworte seine Rückfragen kurz für dich und schreib den Prompt neu (Fassung 2). Antworte nur mit Text, ohne Werkzeugaufrufe, in genau dieser Form:
ANTWORTEN:
1. ...
2. ...
3. ...
FASSUNG 2:
...
````

**Antwort:**

````text
ANTWORTEN:
1. Beides soll in die Quarantäne: falsche Werte wie 'abc' und fehlende Felder wie `preis_eur`. Aber nur diese Fehlerarten (ValueError und KeyError), kein allgemeines `except`, damit andere, unerwartete Fehler weiter sichtbar abstürzen.
2. Wenn die `bestell_id` fehlt oder kaputt ist, soll dort ein klarer Platzhalter wie `(fehlt)` stehen. Die Zeile selbst wird trotzdem nicht gelöscht, und die Rohdaten bleiben vollständig dabei.
3. Das Skript soll nicht abbrechen, sondern den Report immer ausgeben und bei einer Rechnung, die nicht aufgeht (übernommen plus Quarantäne ungleich gelieferte Zeilen, also 120), deutlich eine Warnung melden. Der Exit-Code darf dann gerne 1 sein, aber erst nach dem Report.

FASSUNG 2:
Bitte erweitere mein Skript um Stufe 3 und gib mir das ganze Skript neu zurück, als eine einzige Zelle. Beim letzten Lauf ist es erst bei einer Zeile mit 'abc' statt einer Zahl abgestürzt (ValueError), und bei deinem Versuch danach bei einer Zeile, in der das Feld `preis_eur` ganz fehlt (KeyError). Beide Arten kaputter Zeilen sollen jetzt den Lauf nicht mehr stoppen, sondern in `quarantaene.csv` landen, mit vier Angaben: Seite, `bestell_id`, Grund (der Fehler) und die vollständigen Original-Rohdaten der Zeile. Fehlt die `bestell_id` selbst, schreib `(fehlt)` hinein. Lösche keine Zeile, biege keinen Wert zurecht und fang nur ValueError und KeyError ab, kein allgemeines `except`, damit andere Fehler sichtbar bleiben. Am Ende soll das Skript immer einen Report ausgeben mit Seiten, Aufrufen, Wiederholungen, gelieferten Zeilen, übernommenen Zeilen und Zeilen in Quarantäne, und dazu die Rechnung übernommen plus Quarantäne gleich 120, mit einer deutlichen Warnung, falls sie nicht aufgeht, aber ohne vorher abzubrechen. Dazu bitte einen Satz, was du geändert hast.
````

### Gespräch 3, Runde 3

**Prompt:**

````text
Du hast Fassung 2 in einem zweiten, neuen Chat abgeschickt (zusammen mit dem Skript der Stufe 2) und das gelieferte Skript gestartet. Ausgabe:

Seite 2, Versuch 1: Timeout. Neuer Versuch in 1 s
  Seite 4, Versuch 1: HTTP 500. Neuer Versuch in 1 s
  Seite 4, Versuch 2: HTTP 500. Neuer Versuch in 2 s
  Seite 6, Versuch 1: HTTP 429. Neuer Versuch in 1 s
  Seite 7, Versuch 1: Timeout. Neuer Versuch in 1 s
  Seite 7, Versuch 2: HTTP 500. Neuer Versuch in 2 s
--- REPORT ---
Seiten: 8
Aufrufe: 14
Wiederholungen: 6
Zeilen geliefert: 120
Zeilen übernommen: 107
Zeilen in Quarantäne: 4
Rechnung: 107 + 4 = 111, erwartet 120, geliefert 120
!!! WARNUNG: DIE RECHNUNG GEHT NICHT AUF. ZEILEN FEHLEN ODER SIND ZU VIEL. !!!
Fehlermeldung, letzte Zeile: TypeError: int() argument must be a string, a bytes-like object or a real number, not 'NoneType'
Dauer: 15 s · Exit-Code: 1

Bessere deinen Prompt nach: Das ist Fassung 3. Antworte nur mit Text, ohne Werkzeugaufrufe, in genau dieser Form:
FASSUNG 3:
...
UNTERSCHIED:
ein Satz, was zwischen Fassung 1 und Fassung 3 den Unterschied gemacht hat
````

**Antwort:**

````text
FASSUNG 3:
Bitte erweitere mein Skript um Stufe 3 und gib mir das ganze Skript neu zurück, als eine einzige Zelle. Beim Lauf davor sind zwei Arten kaputter Zeilen aufgefallen: ein Wert 'abc' statt einer Zahl (ValueError) und ein Feld `preis_eur`, das ganz fehlt (KeyError). Jetzt kam eine dritte Art dazu, nämlich ein leerer Wert (`None`), der einen TypeError ausgelöst hat. Alle drei Arten kaputter Zeilen sollen den Lauf nicht mehr stoppen, sondern in `quarantaene.csv` landen, mit vier Angaben: Seite, `bestell_id`, Grund (der Fehler) und die vollständigen Original-Rohdaten der Zeile. Fehlt die `bestell_id` selbst, schreib `(fehlt)` hinein. Fang nur ValueError, KeyError und TypeError ab, kein allgemeines `except`, und prüf jede Zeile einzeln, sodass wirklich jede der 120 Zeilen entweder übernommen oder in die Quarantäne gelegt wird und keine unterwegs verloren geht. Lösche keine Zeile und biege keinen Wert zurecht. Am Ende soll das Skript immer einen Report ausgeben mit Seiten, Aufrufen, Wiederholungen, gelieferten Zeilen, übernommenen Zeilen und Zeilen in Quarantäne, dazu die Rechnung übernommen plus Quarantäne gleich 120, mit einer deutlichen Warnung, falls sie nicht aufgeht, aber ohne vorher abzubrechen. Dazu bitte einen Satz, was du geändert hast.

UNTERSCHIED:
Der Unterschied war, dass ich dem Copilot nicht mehr nur den einen Fehler vom ersten Lauf genannt habe, sondern alle bisher gesehenen Fehlerarten, jede kaputte Zeile einzeln zu prüfen und die Rechnung 120 als Ziel vorzugeben, damit keine Zeile mehr durchs Raster fällt.
````
