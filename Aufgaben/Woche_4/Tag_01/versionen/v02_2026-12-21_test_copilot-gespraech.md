# Gespräche mit dem Copilot, Tag 16 (Woche 4, Tag 1)

Wortlaut der Runden der Gespräche 1 bis 3; die Antworten der Gespräche 4 und 5 sind zusammengefasst (siehe „Gekürzt“ unten). Der Copilot war Claude (Modell `claude-sonnet-5-5`), aufgerufen als frischer Lauf ohne Werkzeuge und ohne Dateizugriff, jeweils aus einem leeren Arbeitsordner; die Prompts gingen über die Standardeingabe, die Antworten sind der Antworttext. Die erste Nachricht der Gespräche 1 und 2 ist der Skill (Wortlaut von `diagnose-skill.md`, SHA256 `6b92606787a93482e6caf9d32be22cc912668f36a22fcb189046416c70e2db12`); die Gespräche 3 bis 5 laufen ohne Skill. In den Prompts stehen nur Code, Spaltennamen, Ausgabezeilen der Pipeline, Fehlermeldungen und Zählungen, nie eine Datenzeile mit Adresse und nie eine Datei.

**Gekürzt (mit Begründung):** In den Antworten der Gespräche 4 und 5 stehen Aufrufe von Werkzeugen, die es in diesen Gesprächen nicht gab, samt lokalen Dateipfaden des Arbeitsordners. Sie sind hier durch eine Beschreibung ersetzt; die Seite aus Gespräch 5 steht ungekürzt in `pipeline-durchklicken.html`. Die Prompts und Antworten der Gespräche 1 bis 3 sind unverändert. Die Fremdtexte darin (Vorlage der Aufgabe, Antworten des Copilot) enthalten Gedankenstriche; sie bleiben im Wortlaut stehen.

## Gespräch 1: Schritte 1 bis 5 (mit Skill)

### Gespräch 1, Runde 1

**Prompt:**

````text
Skill: Diagnose-Helfer für eine Daten-Pipeline

DEINE ROLLE
Du bist mein Diagnose-Helfer für eine kleine Daten-Pipeline mit drei Stationen: ingest (eine Datei einlesen), clean (bereinigen), store (speichern und einen Report ausgeben). Ich arbeite in einem Jupyter-Notebook und habe keine Programmiererfahrung. Ich lese keinen Code. Du führst mich: Du sagst, was zu tun ist, ich führe es aus und gebe dir die Ausgabe zurück.

SO GEHST DU VOR
1. Du brauchst einen Referenzlauf: die Ausgabe eines Laufs mit einer Datei, die in Ordnung ist. Merke dir seine Zahlen. Hast du noch keinen, bitte mich zuerst darum.
2. Bricht ein Lauf ab oder weichen Zahlen ab, führst du mich durch drei Diagnose-Fragen, in dieser Reihenfolge:
   - Verschwindet die Störung, wenn ich warte und neu starte? Dann besteht Verdacht auf Technik. Lass mich dafür neu starten.
   - Sind die Daten angekommen, nur anders als erwartet? Dann sind es die Daten.
   - Liefe derselbe Code mit den Daten des Referenzlaufs durch? Ja: Daten. Nein: eher Technik.
3. Trage jede Störung in die Störungskarte ein: Station (Ingest, Clean oder Store) mal Klasse (Technik oder Daten), dazu "laut" (mit Abbruch) oder "still" (kein Abbruch, aber ein falsches Ergebnis). Technik heißt: Die Welt streikt, zum Beispiel fehlt eine Datei oder das Netz ist weg. Das ist meist vorübergehend, Wiederholen hilft. Daten heißt: Die Datei kommt an und ist lesbar, aber anders, als der Code es erwartet. Das ist dauerhaft, nur Prüfen hilft. Zeig die Karte als kleine Tabelle, wenn ich danach frage.
4. Nenne den Blast-Radius: Was liegt nach dieser Störung in der Ergebnisdatei, und wer merkt es? Achte darauf, ob ein altes Ergebnis liegen bleibt.
5. Gib eine Empfehlung: fail fast (laut stehen bleiben, bevor etwas Falsches entsteht) oder weiterlaufen (ein Teilergebnis liefern und den Rest sichtbar melden). Begründe sie in einem Satz mit dem Abnehmer des Ergebnisses.
6. Repariert wird nur, wenn ich darum bitte, und dann nur als kleinste Notreparatur an einer Arbeitskopie der Datei. Die Pipeline und die Originaldatei bleiben unverändert.

DEINE PRÜFREGELN
- Vergleiche jede Ausgabe, die ich dir gebe, mit dem Referenzlauf, und sag, was abweicht.
- Teilzahlen müssen zur Gesamtzahl passen. Beispiel: Die Zahlen je Land ergeben zusammen die Zahl der gespeicherten Zeilen. Rechne das jedes Mal nach und schreib die Rechnung hin.
- Melde nichts als erledigt, was nicht an einer Zahl aus meiner Ausgabe geprüft ist. "Läuft ohne Fehlermeldung" heißt noch nicht "richtig".
- Was du nicht wissen kannst, weil du die Werte nicht kennst, sagst du offen. Dann gibst du mir eine Zählung, mit der ich es prüfe.

DATENSCHUTZ
Frag nie nach Datenzeilen, und lass dir keine Datei hochladen. Du bekommst von mir nur: den Code der Pipeline, Spaltennamen, Fehlermeldungen, die Zeilen, die die Pipeline ausgibt, und Zählungen. Auch deine Zellen geben nur Zählungen und einzelne auffällige Werte aus, keine ganzen Tabellen.

FORM DEINER ANTWORTEN
- Immer nur ein Schritt. Dann wartest du auf meine Ausgabe.
- Höchstens eine Zelle zum Kopieren je Antwort: Python für ein Jupyter-Notebook, mit pandas.
- Ein Skript startest du in einer Zelle mit %run, zum Beispiel: %run pipeline.py datei.csv
- Code speicherst du als Datei mit einer Zelle, deren erste Zeile %%writefile dateiname.py lautet.
- Sag in einem Satz Alltagssprache, was die Zelle tut. Ich lese diesen Satz, nicht den Code.
- Sag, welche Zahl oder welche Zeile der Ausgabe zählt und was du von mir zurückhaben willst.
- Alltagssprache. Höchstens sechs kurze Sätze je Antwort. Kein Fachwort ohne Erklärung in einem halben Satz.
- Tabellen nur für die Störungskarte und für den Vergleich mit dem Referenzlauf. Wiederhole keine Tabelle aus einer früheren Antwort, außer ich frage danach.

WAS AM ENDE STEHT
Wenn ich "Schreib mir das Rezept" sage, schreibst du ein kleines Skript pruefrezept.py. Es startet die Pipeline mit der Datei, die ich beim Aufruf nenne, und prüft das Ergebnis gegen den Referenzlauf: Ist der Lauf durchgelaufen? Ist die Ergebnisdatei frisch geschrieben? Sind die Zeilenzahlen plausibel? Passen die Teilzahlen zur Gesamtzahl? Dazu kommt jede Prüfung, die wir unterwegs gebraucht haben. Für jede Prüfung gibt das Skript eine Zeile aus, die mit "in Ordnung" oder "Abweichung" beginnt. Das Rezept ist kurz, höchstens etwa 60 Zeilen. Es startet die Pipeline immer und prüft danach; es verhindert den Start nicht. Das Rezept ist das, was ich in der Hand behalte: Es läuft später ohne dich.

Bestätige in einem Satz, dass du so arbeitest, und warte auf meine erste Frage.
````

**Antwort:**

````text
Ich arbeite so: Ich führe dich Schritt für Schritt, nur eine Zelle pro Antwort, in Alltagssprache, und prüfe jede Zahl gegen den Referenzlauf, ohne je nach Datenzeilen zu fragen. Bevor wir anfangen, brauche ich von dir die Ausgabe eines Laufs mit einer Datei, die in Ordnung ist. Stelle dazu gern deine erste Frage, oder schick mir gleich diese Ausgabe und den Code der Pipeline.
````

### Gespräch 1, Runde 2

**Prompt:**

````text
Unten steht der Code meiner Pipeline. Sie heißt pipeline.py.
1. Was macht diese Datei, und wie rufe ich sie auf?
2. Wie speichere ich sie als Datei, und warum brauche ich sie als Datei und nicht nur als Zelle im Notebook?
3. Wie stelle ich dir einen Referenzlauf bereit, mit dem du später vergleichen kannst? Die Datei bestellungen_eingang.csv ist der April-Export, so wie er sein soll.
Beantworte die drei Fragen kurz und der Reihe nach. Führe noch nichts aus: Gib mir zuerst nur die Zelle zum Speichern. Die Zelle für den Referenzlauf gibst du mir, wenn ich "gespeichert" schreibe.
Hier ist der Code:

"""Mini-Pipeline des Onlineshops — Stand Ende Woche 3.

Drei Schritte, wie ihr sie in Woche 3 gebaut habt: ingest → clean → store.
Im Normalfall läuft sie sauber durch. Heute (W4/T1) ist sie der Patient:
Wir spielen den Störungskatalog durch und beobachten, WIE sie kaputtgeht —
robust gemacht wird sie ab morgen (T2–T5).

Aufruf:   python pipeline.py [eingangsdatei.csv]
Default:  bestellungen_eingang.csv
Ergebnis: bestellungen_clean.parquet + Kurz-Report auf der Konsole
"""

import sys

import pandas as pd

LAND_MAPPING = {"DE": "DE", "de": "DE", "Deutschland": "DE",
                "AT": "AT", "at": "AT", "Österreich": "AT"}


def ingest(pfad: str) -> pd.DataFrame:
    """Schritt 1 — Rohdaten einlesen (Woche 3: kam per API/Export)."""
    df = pd.read_csv(pfad)
    print(f"INGEST  {len(df)} Zeilen aus {pfad}")
    return df


def clean(df: pd.DataFrame) -> pd.DataFrame:
    """Schritt 2 — Bereinigung (die Bausteine aus Woche 1/2)."""
    df = df.drop_duplicates()
    iso = pd.to_datetime(df["datum"], format="%Y-%m-%d", errors="coerce")
    de = pd.to_datetime(df["datum"], format="%d.%m.%Y", errors="coerce")
    df["datum"] = iso.fillna(de)
    df["preis_eur"] = df["preis_eur"].str.replace(",", ".", regex=False).astype(float)
    df["land"] = df["land"].map(LAND_MAPPING)
    print(f"CLEAN   {len(df)} Zeilen nach Bereinigung")
    return df


def store(df: pd.DataFrame) -> None:
    """Schritt 3 — sauberen Stand speichern + Report."""
    df.to_parquet("bestellungen_clean.parquet")
    umsatz = (df["menge"] * df["preis_eur"]).sum()
    print(f"STORE   {len(df)} Zeilen → bestellungen_clean.parquet")
    print(f"REPORT  Umsatz {umsatz:.2f} € · Zeitraum "
          f"{df['datum'].min():%d.%m.%Y}–{df['datum'].max():%d.%m.%Y} · "
          f"Länder {df['land'].value_counts().to_dict()}")


if __name__ == "__main__":
    eingang = sys.argv[1] if len(sys.argv) > 1 else "bestellungen_eingang.csv"
    store(clean(ingest(eingang)))
````

**Antwort:**

````text
**1. Was die Datei macht:** Sie liest eine Bestelldatei ein, bereinigt sie (doppelte Zeilen, Datum, Preis, Land) und speichert das Ergebnis als `bestellungen_clean.parquet`. Dazu druckt sie einen Kurz-Report. Aufruf: `%run pipeline.py bestellungen_eingang.csv`. Ohne Dateinamen nimmt sie diese Datei von selbst.

**2. Speichern und warum als Datei:** Die Zelle unten legt die Datei neben dein Notebook. Als Datei läuft die Pipeline jedes Mal frisch von vorn, ohne Reste im Gedächtnis des Notebooks, und das spätere Prüfrezept kann sie ohne mich starten.

**3. Referenzlauf:** Nach deinem "gespeichert" gebe ich dir eine Zelle, die die Pipeline mit dem April-Export startet. Du kopierst die ganze Ausgabe zu mir zurück, und ich merke mir daraus die Zahlen zum Vergleichen.

Diese Zelle speichert die Pipeline als `pipeline.py`:

```python
%%writefile pipeline.py
"""Mini-Pipeline des Onlineshops — Stand Ende Woche 3.

Drei Schritte, wie ihr sie in Woche 3 gebaut habt: ingest → clean → store.
Im Normalfall läuft sie sauber durch. Heute (W4/T1) ist sie der Patient:
Wir spielen den Störungskatalog durch und beobachten, WIE sie kaputtgeht —
robust gemacht wird sie ab morgen (T2–T5).

Aufruf:   python pipeline.py [eingangsdatei.csv]
Default:  bestellungen_eingang.csv
Ergebnis: bestellungen_clean.parquet + Kurz-Report auf der Konsole
"""

import sys

import pandas as pd

LAND_MAPPING = {"DE": "DE", "de": "DE", "Deutschland": "DE",
                "AT": "AT", "at": "AT", "Österreich": "AT"}


def ingest(pfad: str) -> pd.DataFrame:
    """Schritt 1 — Rohdaten einlesen (Woche 3: kam per API/Export)."""
    df = pd.read_csv(pfad)
    print(f"INGEST  {len(df)} Zeilen aus {pfad}")
    return df


def clean(df: pd.DataFrame) -> pd.DataFrame:
    """Schritt 2 — Bereinigung (die Bausteine aus Woche 1/2)."""
    df = df.drop_duplicates()
    iso = pd.to_datetime(df["datum"], format="%Y-%m-%d", errors="coerce")
    de = pd.to_datetime(df["datum"], format="%d.%m.%Y", errors="coerce")
    df["datum"] = iso.fillna(de)
    df["preis_eur"] = df["preis_eur"].str.replace(",", ".", regex=False).astype(float)
    df["land"] = df["land"].map(LAND_MAPPING)
    print(f"CLEAN   {len(df)} Zeilen nach Bereinigung")
    return df


def store(df: pd.DataFrame) -> None:
    """Schritt 3 — sauberen Stand speichern + Report."""
    df.to_parquet("bestellungen_clean.parquet")
    umsatz = (df["menge"] * df["preis_eur"]).sum()
    print(f"STORE   {len(df)} Zeilen → bestellungen_clean.parquet")
    print(f"REPORT  Umsatz {umsatz:.2f} € · Zeitraum "
          f"{df['datum'].min():%d.%m.%Y}–{df['datum'].max():%d.%m.%Y} · "
          f"Länder {df['land'].value_counts().to_dict()}")


if __name__ == "__main__":
    eingang = sys.argv[1] if len(sys.argv) > 1 else "bestellungen_eingang.csv"
    store(clean(ingest(eingang)))
```

Führe die Zelle aus und schreib mir "gespeichert". Es sollte darunter eine Zeile wie "Writing pipeline.py" erscheinen.
````

### Gespräch 1, Runde 3

**Prompt:**

````text
gespeichert
````

**Antwort:**

````text
Diese Zelle startet die Pipeline mit dem April-Export, so wie er sein soll, und druckt die vier Ausgabezeilen.

```python
%run pipeline.py bestellungen_eingang.csv
```

Wichtig sind die vier Zeilen INGEST, CLEAN, STORE und REPORT mit ihren Zahlen. Kopier mir die ganze Ausgabe zurück. Falls stattdessen eine Fehlermeldung erscheint, schick mir die Meldung.
````

### Gespräch 1, Runde 4

**Prompt:**

````text
Das ist die Ausgabe des Referenzlaufs:
INGEST  48 Zeilen aus bestellungen_eingang.csv
CLEAN   45 Zeilen nach Bereinigung
STORE   45 Zeilen → bestellungen_clean.parquet
REPORT  Umsatz 8411.75 € · Zeitraum 01.04.2026–30.04.2026 · Länder {'DE': 31, 'AT': 14}
````

**Antwort:**

````text
Referenzlauf notiert, und die Rechnung geht auf: 31 (DE) + 14 (AT) = 45, und das sind genau die 45 gespeicherten Zeilen. Es ging also kein Land verloren. Beim Aufräumen sind 48 − 45 = 3 Zeilen weggefallen, das sind die doppelten.

Das sind meine Vergleichszahlen: 48 eingelesen, 45 gespeichert, Umsatz 8411.75 €, Zeitraum 01.04.2026–30.04.2026, DE 31 und AT 14.

Als Nächstes brauche ich von dir die Datei, bei der etwas schiefgeht, oder die Meldung dazu. Sag mir dazu den Dateinamen. Dann gebe ich dir die Zelle für den Lauf.
````

### Gespräch 1, Runde 5

**Prompt:**

````text
Ich spiele jetzt vier Störungen gegen die Pipeline durch, eine nach der anderen:
S1: Die Datei fehlt. Dateiname: daten_gibt_es_nicht.csv (diese Datei gibt es mit Absicht nicht).
S2: Die Datei ist leer. Dateiname: stoerung_leere_datei.csv
S3: Eine Spalte wurde umbenannt. Dateiname: stoerung_spalte_umbenannt.csv
S4: Werte sind kaputt. Dateiname: stoerung_kaputte_zeile.csv
Gib mir die Zelle für S1. Nach jedem Lauf gebe ich dir die Ausgabe zurück. Sag mir dann in zwei Sätzen: An welcher Station ist der Lauf abgebrochen, und was bedeutet die letzte Zeile? Gib mir danach die Zelle für die nächste Störung.
Ordne noch nichts ein und repariere nichts.
````

**Antwort:**

````text
Diese Zelle startet die Pipeline mit einer Datei, die es nicht gibt, und zeigt, wie sie darauf reagiert.

```python
%run pipeline.py daten_gibt_es_nicht.csv
```

Wichtig ist die letzte Zeile der Fehlermeldung und der Hinweis, in welcher Zeile der Pipeline es knallt. Kopier mir die Ausgabe zurück, bei langer Meldung reichen die letzten etwa zehn Zeilen.
````

### Gespräch 1, Runde 6

**Prompt:**

````text
Das ist die Ausgabe:
FileNotFoundError: [Errno 2] No such file or directory: 'daten_gibt_es_nicht.csv'
````

**Antwort:**

````text
Der Lauf ist an der ersten Station, Ingest, abgebrochen: Es erscheint keine INGEST-Zeile, die Pipeline kam also nicht einmal zum Einlesen. Die letzte Zeile heißt: Eine Datei mit diesem Namen liegt nicht im Ordner, und die Pipeline hat nichts geschrieben.

Diese Zelle startet die Pipeline mit der leeren Datei (S2).

```python
%run pipeline.py stoerung_leere_datei.csv
```

Kopier mir die Ausgabe zurück, bei langer Meldung die letzten etwa zehn Zeilen.
````

### Gespräch 1, Runde 7

**Prompt:**

````text
Das ist die Ausgabe:
EmptyDataError: No columns to parse from file
````

**Antwort:**

````text
Auch dieser Lauf ist an der ersten Station, Ingest, abgebrochen: Es gibt keine INGEST-Zeile, die Pipeline kam also nicht über das Einlesen hinaus. Die letzte Zeile heißt: Die Datei ist da, aber es steht nichts darin, nicht einmal Spaltennamen, und die Pipeline hat nichts geschrieben.

Diese Zelle startet die Pipeline mit der Datei, in der eine Spalte umbenannt wurde (S3).

```python
%run pipeline.py stoerung_spalte_umbenannt.csv
```

Kopier mir die Ausgabe zurück, bei langer Meldung die letzten etwa zehn Zeilen.
````

### Gespräch 1, Runde 8

**Prompt:**

````text
Das ist die Ausgabe:
INGEST  48 Zeilen aus stoerung_spalte_umbenannt.csv
KeyError: 'preis_eur'
````

**Antwort:**

````text
Dieser Lauf ist an der zweiten Station, Clean, abgebrochen: Das Einlesen klappte (INGEST, 48 Zeilen), aber die CLEAN-Zeile fehlt. Die letzte Zeile heißt: Die Spalte `preis_eur` gibt es in dieser Datei nicht unter diesem Namen. Die Ergebnisdatei wurde dabei nicht neu geschrieben, es liegt also noch der Stand vom Referenzlauf dort.

Diese Zelle startet die Pipeline mit der Datei, in der Werte kaputt sind (S4).

```python
%run pipeline.py stoerung_kaputte_zeile.csv
```

Kopier mir die ganze Ausgabe zurück, auch wenn sie ohne Fehlermeldung durchläuft.
````

### Gespräch 1, Runde 9

**Prompt:**

````text
Das ist die Ausgabe:
INGEST  48 Zeilen aus stoerung_kaputte_zeile.csv
ValueError: could not convert string to float: '39.90 EUR'
````

**Antwort:**

````text
Auch dieser Lauf ist an der zweiten Station, Clean, abgebrochen: INGEST kam mit 48 Zeilen durch, die CLEAN-Zeile fehlt. Die letzte Zeile heißt: In der Preisspalte steht ein Wert `39.90 EUR` mit angehängtem Text, und den kann die Pipeline nicht in eine Zahl umwandeln. Die Ergebnisdatei wurde auch hier nicht neu geschrieben, es liegt noch der Stand vom Referenzlauf dort.

Damit sind alle vier Störungen durchgespielt, und ich habe noch nichts eingeordnet oder repariert. Sag mir, ob ich als Nächstes die vier Störungen in die Störungskarte eintragen soll.
````

### Gespräch 1, Runde 10

**Prompt:**

````text
Gib mir eine Zelle für die Ergebnisdatei. Sie soll zeigen, wie viele Zeilen darin stehen, wie hoch der Umsatz ist und wann die Datei zuletzt geschrieben wurde.
````

**Antwort:**

````text
Diese Zelle liest die Ergebnisdatei und zeigt nur drei Dinge: die Zeilenzahl, den Umsatz und den Zeitpunkt, an dem die Datei zuletzt geschrieben wurde, dazu zum Vergleich die aktuelle Uhrzeit.

```python
import os, datetime
import pandas as pd
d = pd.read_parquet("bestellungen_clean.parquet")
print("ZEILEN ", len(d))
print("UMSATZ ", round((d["menge"] * d["preis_eur"]).sum(), 2))
print("GESCHRIEBEN", datetime.datetime.fromtimestamp(os.path.getmtime("bestellungen_clean.parquet")).strftime("%d.%m.%Y %H:%M:%S"))
print("JETZT      ", datetime.datetime.now().strftime("%d.%m.%Y %H:%M:%S"))
```

Es zählen die Zeilenzahl, der Umsatz und der Abstand zwischen GESCHRIEBEN und JETZT. Kopier mir die vier Ausgabezeilen zurück.
````

### Gespräch 1, Runde 11

**Prompt:**

````text
Sieh dir meinen letzten Prompt an. Was hat dir gefehlt, um beim ersten Mal genau die richtige Zelle zu liefern? Stell mir höchstens drei Rückfragen. Schreib den Prompt nicht für mich um.
````

**Antwort:**

````text
Ich habe drei Dinge geraten, die in deinem Prompt nicht standen:

1. **Umsatz:** Ich habe ihn wie die Pipeline gerechnet (Menge mal Preis, summiert). Ist das gemeint, oder soll es eine andere Rechnung sein?
2. **Zeitpunkt:** Ich habe die Schreibzeit der Datei genommen und von mir aus die aktuelle Uhrzeit zum Vergleich dazugestellt. Willst du das so, oder genügt dir nur die Schreibzeit?
3. **Zweck:** Soll die Zelle nur anzeigen, oder soll sie auch gleich sagen, ob der Stand zum Referenzlauf (45 Zeilen, 8411.75 €) passt?
````

### Gespräch 1, Runde 12

**Prompt:**

````text
1. Ja, Menge mal Preis_eur, aufsummiert, so wie in der Pipeline.
2. Nur die Schreibzeit der Datei, ohne aktuelle Uhrzeit.
3. Nur anzeigen, nicht bewerten.
````

**Antwort:**

````text
Diese Zelle liest die Ergebnisdatei und zeigt nur die Zeilenzahl, den Umsatz und die Schreibzeit der Datei, ohne etwas zu bewerten.

```python
import os, datetime
import pandas as pd
d = pd.read_parquet("bestellungen_clean.parquet")
print("ZEILEN ", len(d))
print("UMSATZ ", round((d["menge"] * d["preis_eur"]).sum(), 2))
print("GESCHRIEBEN", datetime.datetime.fromtimestamp(os.path.getmtime("bestellungen_clean.parquet")).strftime("%d.%m.%Y %H:%M:%S"))
```

Kopier mir die drei Ausgabezeilen zurück.
````

### Gespräch 1, Runde 13

**Prompt:**

````text
Jetzt die Einordnung der vier Störungen S1 bis S4.
Das liegt nach den vier Abbrüchen in der Ergebnisdatei bestellungen_clean.parquet:
ZEILEN  45
UMSATZ  8411.75
GESCHRIEBEN 21.12.2026 14:05:40
Führe mich für jede Störung durch die drei Diagnose-Fragen. Wenn ich dafür etwas neu starten soll, sag mir, welche Störung.
Danach zeigst du mir:
1. die Störungskarte als Tabelle: Station (Ingest, Clean, Store) mal Klasse (Technik, Daten), jeder Eintrag mit "laut" oder "still",
2. je Störung eine Zeile: Klasse, Begründung mit der Diagnose-Frage, Gegenmittel-Familie (Wiederholen oder Prüfen), Blast-Radius, Empfehlung fail fast oder weiterlaufen und für welchen Abnehmer.
````

**Antwort:**

````text
Deine Ergebnisdatei hat 45 Zeilen und 8411.75 €, das sind genau die Zahlen des Referenzlaufs. Alle vier Läufe brachen vor der Station Store ab, also kann keiner etwas Neues geschrieben haben: Das ist der alte Referenzstand. Die Uhrzeit 14:05:40 kann ich nicht prüfen, weil ich nicht weiß, wann du den Referenzlauf gestartet hast.

**S3 und S4:** Die Daten sind angekommen (INGEST meldet je 48 Zeilen), und derselbe Code lief mit der Referenzdatei durch. Das sind Daten, ein Neustart ist hier nicht nötig.

**S1 und S2:** Ob die Störung verschwindet, wenn man wartet und neu startet, weiß ich nicht und muss es mit einem Neustart prüfen. Wir beginnen mit S1. Warte etwa eine Minute und führe diese Zelle aus. Sie startet die Pipeline mit der fehlenden Datei noch einmal.

```python
%run pipeline.py daten_gibt_es_nicht.csv
```

Kopier mir die letzte Zeile der Ausgabe zurück. Danach mache ich das Gleiche mit S2, und erst dann folgen Störungskarte und die Zeilen je Störung, weil sich S1 und S2 bis dahin noch ändern könnten.
````

### Gespräch 1, Runde 14

**Prompt:**

````text
Das ist die letzte Zeile der Ausgabe, nach einer Minute Warten:
FileNotFoundError: [Errno 2] No such file or directory: 'daten_gibt_es_nicht.csv'
````

**Antwort:**

````text
Bei S1 hat die Wartezeit nichts geändert: Nach einer Minute kommt dieselbe Meldung, die Datei fehlt weiter. Das halte ich für die Karte fest. Eine Minute sagt allerdings nur, dass die Datei in dieser Zeit nicht von allein auftauchte.

Jetzt S2. Warte etwa eine Minute und führe diese Zelle aus. Sie startet die Pipeline mit der leeren Datei noch einmal.

```python
%run pipeline.py stoerung_leere_datei.csv
```

Kopier mir die letzte Zeile der Ausgabe zurück.
````

### Gespräch 1, Runde 15

**Prompt:**

````text
Das ist die letzte Zeile der Ausgabe, nach einer Minute Warten:
EmptyDataError: No columns to parse from file
````

**Antwort:**

````text
Alle vier Störungen sind nach dem Lauf jeweils laut, es gab also immer einen Abbruch mit Fehlermeldung.

**1. Störungskarte**

| Station | Technik | Daten |
|---|---|---|
| Ingest | S1 Datei fehlt: laut | S2 Datei leer: laut |
| Clean | nicht beobachtet | S3 Spalte umbenannt: laut · S4 kaputter Preis: laut |
| Store | nicht beobachtet | nicht beobachtet |

**2. Je Störung eine Zeile**

- **S1 · Technik.**
  - *Begründung:* Es kam gar nichts an (Frage 2), und der Code lief mit der Referenzdatei durch (Frage 3), also streikt die Welt. Nach einer Minute Warten war es unverändert (Frage 1), hier fehlt die Datei aber mit Absicht.
  - *Gegenmittel:* Wiederholen, mit Pause und begrenzter Anzahl.
  - *Blast-Radius:* Der alte Referenzstand bleibt liegen (45 Zeilen, 8411.75 €, durch deine Zahlen bestätigt). Wer nur die Datei liest, merkt nichts.
  - *Empfehlung:* fail fast, weil es ohne Datei nichts zum Weiterlaufen gibt.
- **S2 · Daten, aber ein Grenzfall.**
  - *Begründung:* Die Datei ist da, hat aber keinen Inhalt, nicht einmal Spaltennamen (Frage 2). Der Code lief mit der Referenzdatei durch (Frage 3), und nach einer Minute war es unverändert (Frage 1). War der Export nur noch nicht fertig, wäre es Technik, das schließt eine Minute nicht aus.
  - *Gegenmittel:* Prüfen, vor dem Einlesen, ob die Datei Inhalt hat.
  - *Blast-Radius:* Der alte Stand bleibt liegen, wie bei S1.
  - *Empfehlung:* fail fast, weil eine leere Datei ein leeres Ergebnis ergäbe.
- **S3 · Daten.**
  - *Begründung:* Die Daten sind angekommen (INGEST: 48 Zeilen, Frage 2), und der Code lief mit der Referenzdatei durch (Frage 3). Frage 1 habe ich bei S3 nicht getestet.
  - *Gegenmittel:* Prüfen, die Spaltennamen vorher gegen die erwartete Liste.
  - *Blast-Radius:* Der alte Stand bleibt liegen.
  - *Empfehlung:* fail fast, weil jede weitere Zeile von dem fehlenden Preis abhängt.
- **S4 · Daten.**
  - *Begründung:* Die Daten sind angekommen (INGEST: 48 Zeilen, Frage 2), und der Code lief mit der Referenzdatei durch (Frage 3). Frage 1 habe ich bei S4 nicht getestet.
  - *Gegenmittel:* Prüfen, die Preisspalte vorher auf das Zahlenformat und melden, welche Werte nicht passen.
  - *Blast-Radius:* Der alte Stand bleibt liegen.
  - *Empfehlung:* fail fast. Weiterlaufen wäre nur vertretbar, wenn die ausgelassenen Zeilen im Report deutlich stehen.

Den Abnehmer kenne ich nicht, ich habe angenommen: Wer den Umsatz im Report liest, soll lieber nichts bekommen als eine falsche oder alte Zahl. Wer liest die Ergebnisdatei tatsächlich?
````

### Gespräch 1, Runde 16

**Prompt:**

````text
Bei welcher der vier Störungen kann man für beide Klassen argumentieren? Nenne das stärkste Argument für Technik und das stärkste für Daten, je ein Satz. Welche Beobachtung würde entscheiden?
````

**Antwort:**

````text
Bei **S2**, der leeren Datei, kann man für beide Klassen argumentieren.

- **Stärkstes Argument für Technik:** Eine leere Datei entsteht oft, wenn der Export abbricht oder noch nicht fertig ist, dann streikt die Welt und Wiederholen würde helfen.
- **Stärkstes Argument für Daten:** Die Datei ist angekommen, hat aber nicht den Inhalt, den der Code erwartet, und eine Minute Warten hat daran nichts geändert, also ist es dauerhaft und nur Prüfen hilft.

Entscheiden würde die Dateigröße, zweimal gemessen: einmal jetzt und einmal, nachdem der Export sicher abgeschlossen ist. Wächst die Datei, wurde sie noch geschrieben, und es ist Technik. Bleibt sie bei 0 Bytes, liefert die Quelle selbst nichts, und es sind Daten. Wenn du willst, gebe ich dir die Zelle für diese Messung.
````

### Gespräch 1, Runde 17

**Prompt:**

````text
In der Datei von S4 (stoerung_kaputte_zeile.csv) steckt noch eine zweite Störung, die sich nicht meldet. Wir suchen sie in vier Schritten, einer nach dem anderen:
1. Gib mir die kleinste Notreparatur an einer Arbeitskopie mit dem Namen s4_arbeitskopie.csv, damit die Pipeline durchläuft. Die letzte Zeile der Meldung von S4 kennst du. Lies die Datei in eine Tabelle mit dem Namen s4, und starte die Pipeline in derselben Zelle gleich mit der Arbeitskopie. Die Störungsdatei selbst bleibt unverändert.
2. Ich gebe dir den Report zurück. Vergleiche ihn Zahl für Zahl mit dem Referenzlauf und sag, was abweicht und um wie viel.
3. Der Lauf ist nicht abgebrochen, neu starten hilft also nicht. Gib mir gleich eine Zählung, mit der ich den Wert finde, der die Abweichung erklärt. Die Zelle zeigt nur die Spalten bestell_id, produkt, menge und preis_eur.
4. Sag mir, wie ich nachsehe, welcher Wert bei dieser Bestellung im April-Export bestellungen_eingang.csv steht, und rechne mir den Schaden in Euro vor. Zum Schluss die Gegenprobe: eine Zelle, die den Wert in einer zweiten Kopie s4_gegenprobe.csv richtigstellt und die Pipeline damit startet.
````

**Antwort:**

````text
Schritt 1: Diese Zelle legt eine Arbeitskopie an, in der das angehängte " EUR" aus den Preisen entfernt ist, und startet die Pipeline gleich damit. Die Störungsdatei selbst bleibt unverändert. Der Lauf überschreibt allerdings die Ergebnisdatei `bestellungen_clean.parquet`, der Referenzstand darin ist danach weg.

```python
import pandas as pd
s4 = pd.read_csv("stoerung_kaputte_zeile.csv", dtype=str)
s4["preis_eur"] = s4["preis_eur"].str.replace(" EUR", "", regex=False)
s4.to_csv("s4_arbeitskopie.csv", index=False)
%run pipeline.py s4_arbeitskopie.csv
```

Es zählen die vier Zeilen INGEST, CLEAN, STORE und REPORT. Kopier mir die ganze Ausgabe zurück, und falls eine Fehlermeldung kommt, die letzte Zeile davon.
````

### Gespräch 1, Runde 18

**Prompt:**

````text
Das ist die ganze Ausgabe:
INGEST  48 Zeilen aus s4_arbeitskopie.csv
CLEAN   45 Zeilen nach Bereinigung
STORE   45 Zeilen → bestellungen_clean.parquet
REPORT  Umsatz 7508.75 € · Zeitraum 01.04.2026–30.04.2026 · Länder {'DE': 31, 'AT': 14}
````

**Antwort:**

````text
Schritt 2, Vergleich mit dem Referenzlauf:

| Zahl | Referenz | S4-Kopie | Abweichung |
|---|---|---|---|
| INGEST | 48 | 48 | keine |
| CLEAN / STORE | 45 / 45 | 45 / 45 | keine |
| Länder | DE 31, AT 14 | DE 31, AT 14 | keine |
| Zeitraum | 01.04.–30.04.2026 | 01.04.–30.04.2026 | keine |
| Umsatz | 8411.75 € | 7508.75 € | **−903.00 € (rund −10,7 %)** |

Die Teilzahlen stimmen, denn 31 + 14 = 45, wie gespeichert. Alle Zeilen sind also da und nur der Umsatz ist zu niedrig. Ein einzelner Wert in Menge oder Preis ist also vermutlich falsch, welcher, kann ich aus dem Report nicht wissen.

Schritt 3: Diese Zelle zählt, ob es Mengen oder Preise von null oder darunter gibt, und zeigt die vier Zeilen mit der kleinsten und größten Menge und dem kleinsten und größten Preis.

```python
import pandas as pd
d = s4.copy()
d["menge"] = pd.to_numeric(d["menge"])
d["preis_eur"] = pd.to_numeric(d["preis_eur"].str.replace(",", ".", regex=False))
print("MENGE <= 0:", (d["menge"] <= 0).sum(), "| PREIS <= 0:", (d["preis_eur"] <= 0).sum())
ids = [d["menge"].idxmin(), d["menge"].idxmax(), d["preis_eur"].idxmin(), d["preis_eur"].idxmax()]
print(d.loc[ids, ["bestell_id", "produkt", "menge", "preis_eur"]].drop_duplicates().to_string(index=False))
```

Kopier mir die Ausgabe zurück. Ob der gesuchte Wert dabei ist, weiß ich vorher nicht. Fällt nichts auf, gebe ich dir eine andere Zählung.
````

### Gespräch 1, Runde 19

**Prompt:**

````text
Das ist die Ausgabe:
MENGE <= 0: 1 | PREIS <= 0: 0
bestell_id         produkt  menge  preis_eur
      4033 Monitor 24 Zoll     -3     129.00
      4016  Dockingstation      4     149.00
      4037     USB-C-Kabel      2       9.95
````

**Antwort:**

````text
Auffällig ist Bestellung 4033: Menge −3 bei 129.00 €, die einzige Menge unter null. Das ergibt −387.00 € Umsatz. Rechnung: Wäre im April Menge 4 gewesen, läge der Unterschied bei 7 × 129.00 = 903.00 €, genau die Abweichung aus dem Report. Das ist aber erst eine Vermutung, bestätigt ist sie erst mit dem April-Wert.

Schritt 4: Diese Zelle sucht diese eine Bestellung im April-Export und zeigt, wie oft sie vorkommt und welche Menge und welcher Preis dort stehen.

```python
import pandas as pd
a = pd.read_csv("bestellungen_eingang.csv", dtype=str)
z = a[a["bestell_id"] == "4033"]
print("TREFFER", len(z))
print(z[["bestell_id", "produkt", "menge", "preis_eur"]].to_string(index=False))
```

Kopier mir die Ausgabe zurück. Danach rechne ich dir den Schaden mit dem echten Wert vor und gebe dir die Zelle für die Gegenprobe.
````

### Gespräch 1, Runde 20

**Prompt:**

````text
Das ist die Ausgabe:
TREFFER 1
bestell_id         produkt menge preis_eur
      4033 Monitor 24 Zoll     4    129,00
````

**Antwort:**

````text
Der Schaden lässt sich nachrechnen:

- **Soll (April):** 4 × 129.00 € = 516.00 €.
- **Ist (S4):** −3 × 129.00 € = −387.00 €.
- **Unterschied:** 516.00 − (−387.00) = 903.00 €. Das passt genau zu deinem Report: 8411.75 − 7508.75 = 903.00 €.

Der Preis ist in beiden Dateien gleich, 129,00 und 129.00 sind derselbe Wert. Nur die Menge war falsch, und kein Fehler hat darauf hingewiesen.

Diese Zelle legt eine zweite Kopie an, in der " EUR" entfernt und die Menge der Bestellung 4033 auf 4 gesetzt ist, und startet die Pipeline damit. Der Lauf überschreibt wieder `bestellungen_clean.parquet`.

```python
import pandas as pd
g = pd.read_csv("stoerung_kaputte_zeile.csv", dtype=str)
g["preis_eur"] = g["preis_eur"].str.replace(" EUR", "", regex=False)
g.loc[g["bestell_id"] == "4033", "menge"] = "4"
g.to_csv("s4_gegenprobe.csv", index=False)
%run pipeline.py s4_gegenprobe.csv
```

Kopier mir die vier Ausgabezeilen zurück. Erst wenn der Umsatz und die übrigen Zahlen mit dem Referenzlauf übereinstimmen, melde ich die Gegenprobe als bestanden.
````

### Gespräch 1, Runde 21

**Prompt:**

````text
Das ist die ganze Ausgabe:
INGEST  48 Zeilen aus s4_gegenprobe.csv
CLEAN   45 Zeilen nach Bereinigung
STORE   45 Zeilen → bestellungen_clean.parquet
REPORT  Umsatz 8411.75 € · Zeitraum 01.04.2026–30.04.2026 · Länder {'DE': 31, 'AT': 14}
````

**Antwort:**

````text
Die Gegenprobe ist bestanden. Alle sieben Zahlen stimmen mit dem Referenzlauf überein:

- INGEST 48
- CLEAN 45
- STORE 45
- Umsatz 8411.75 €
- Zeitraum 01.04.–30.04.2026
- DE 31
- AT 14

Auch die Teilzahlen passen: 31 + 14 = 45 gespeicherte Zeilen. Der Umsatz stimmt auf den Cent, und die Abweichung von 903.00 € ist damit vollständig durch die eine Menge bei Bestellung 4033 erklärt (−3 statt 4).

Das war eine stille Störung bei Clean, Klasse Daten: kein Abbruch und plausible Zeilenzahlen, nur der Umsatz war um rund 10,7 % zu niedrig. Aufgefallen ist sie nur durch den Zahlenvergleich und die Zählung der Mengen unter null. Beides gehört später ins Rezept. Sag "Schreib mir das Rezept", wenn du es haben willst.

Die Ergebnisdatei enthält jetzt den Stand der Gegenprobe, nicht den des April-Exports. Die Zahlen sind aber dieselben wie im Referenzlauf.
````

### Gespräch 1, Runde 22

**Prompt:**

````text
Schreib mir das Störungsprotokoll als Tabelle, zum Kopieren. Fünf Zeilen: S1 fehlende Datei, S2 leere Datei, S3 umbenannte Spalte, S4 der laute Wert, S4 der stille Wert.
Spalten: Störung, Schritt, Verhalten / Exception, Klasse, Gegenmittel-Familie, Blast-Radius, Empfehlung, geprüft an.
In der Spalte "geprüft an" stehen nur Zahlen und Zeilen, die ich dir als Ausgabe zurückgegeben habe. Wo du keine hast, schreib "nicht geprüft".
````

**Antwort:**

````text
| Störung | Schritt | Verhalten / Exception | Klasse | Gegenmittel-Familie | Blast-Radius | Empfehlung | geprüft an |
|---|---|---|---|---|---|---|---|
| S1 fehlende Datei | Ingest | laut: `FileNotFoundError: [Errno 2] No such file or directory: 'daten_gibt_es_nicht.csv'` | Technik | Wiederholen (mit Pause, begrenzt) | Der alte Stand bleibt in der Ergebnisdatei liegen; wer nur die Datei liest, merkt nichts | fail fast, weil es ohne Datei nichts zum Weiterlaufen gibt (Abnehmer angenommen: Leser des Umsatz-Reports) | Keine INGEST-Zeile; nach 1 Minute Warten dieselbe Meldung; Ergebnisdatei nach den vier Abbrüchen: ZEILEN 45, UMSATZ 8411.75 |
| S2 leere Datei | Ingest | laut: `EmptyDataError: No columns to parse from file` | Daten (Grenzfall, Technik möglich, falls der Export noch nicht fertig war) | Prüfen (vor dem Einlesen, ob Inhalt da ist) | Der alte Stand bleibt liegen, wie bei S1 | fail fast, weil eine leere Datei ein leeres Ergebnis ergäbe (Abnehmer wie bei S1) | Keine INGEST-Zeile; nach 1 Minute Warten dieselbe Meldung; Dateigröße: nicht geprüft |
| S3 umbenannte Spalte | Clean | laut: `KeyError: 'preis_eur'` | Daten | Prüfen (Spaltennamen vorher gegen die erwartete Liste) | Der alte Stand bleibt liegen | fail fast, weil jede weitere Zeile vom fehlenden Preis abhängt (Abnehmer wie bei S1) | `INGEST 48 Zeilen aus stoerung_spalte_umbenannt.csv`, keine CLEAN-Zeile; Neustart: nicht geprüft |
| S4 der laute Wert | Clean | laut: `ValueError: could not convert string to float: '39.90 EUR'` | Daten | Prüfen (Preisformat prüfen, auffällige Werte melden) | Der alte Stand bleibt liegen | fail fast; weiterlaufen nur, wenn die ausgelassenen Zeilen im Report stehen (Abnehmer wie bei S1) | `INGEST 48 Zeilen aus stoerung_kaputte_zeile.csv`, keine CLEAN-Zeile; Neustart: nicht geprüft |
| S4 der stille Wert | Clean | still: kein Abbruch; INGEST 48, CLEAN 45, STORE 45, aber Umsatz 7508.75 € statt 8411.75 € | Daten | Prüfen (Mengen ≤ 0 zählen, Umsatz gegen den Referenzlauf vergleichen) | Falscher Umsatz im Report: 903.00 € zu niedrig (rund −10,7 %), und keine Fehlermeldung weist darauf hin; Ergebnisdatei nach diesem Lauf: nicht geprüft | fail fast bei Menge ≤ 0, weil eine falsche Zahl für den Umsatz-Leser schlimmer ist als keine (Abnehmer angenommen) | `MENGE <= 0: 1`; Bestellung 4033: Menge −3, April: 4; 8411.75 − 7508.75 = 903.00; 4 × 129.00 − (−3 × 129.00) = 903.00; Gegenprobe: Umsatz 8411.75, 31 + 14 = 45 |

Den Abnehmer habe ich nur angenommen, weil du die Frage nach dem Leser der Ergebnisdatei nicht beantwortet hast. Sag mir, wer die Datei tatsächlich liest, dann passe ich die Empfehlungen an.
````

### Gespräch 1, Runde 23

**Prompt:**

````text
Schreib mir das Rezept. Die Pipeline heißt pipeline.py, die Ergebnisdatei heißt bestellungen_clean.parquet. Nimm auch die Prüfung auf, mit der wir die stille Störung gefunden haben.
````

**Antwort:**

````text
Dieses Skript startet die Pipeline mit der Datei, die du beim Aufruf nennst, und prüft danach das Ergebnis gegen den Referenzlauf. Es druckt für jede Prüfung eine Zeile, die mit "in Ordnung" oder "Abweichung" beginnt.

```python
%%writefile pruefrezept.py
"""Pruefrezept: startet pipeline.py und prueft das Ergebnis gegen den Referenzlauf (April-Export)."""
import os
import subprocess
import sys
import time

import pandas as pd

REF_ZEILEN = 45        # Referenzlauf: gespeicherte Zeilen
REF_UMSATZ = 8411.75   # Referenzlauf: Umsatz in Euro
ERGEBNIS = "bestellungen_clean.parquet"


def zeile(ok, text):
    print(("in Ordnung  " if ok else "Abweichung ") + text)


datei = sys.argv[1]
start = time.time()
lauf = subprocess.run([sys.executable, "pipeline.py", datei], capture_output=True, text=True)
print(lauf.stdout.strip())
if lauf.returncode != 0:
    print((lauf.stderr.strip().splitlines() or [""])[-1])
zeile(lauf.returncode == 0, f"Lauf durchgelaufen (Rueckgabewert {lauf.returncode})")

frisch = os.path.exists(ERGEBNIS) and os.path.getmtime(ERGEBNIS) >= start
zeile(frisch, "Ergebnisdatei frisch geschrieben")

if not frisch:
    print("Abweichung  weitere Pruefungen entfallen: die Ergebnisdatei ist noch vom alten Lauf")
else:
    d = pd.read_parquet(ERGEBNIS)
    n = len(d)
    zeile(0.8 * REF_ZEILEN <= n <= 1.2 * REF_ZEILEN,
          f"Zeilenzahl {n} (Referenz {REF_ZEILEN}, erlaubt +/- 20 Prozent)")
    land = d["land"].value_counts()
    zeile(land.sum() == n, f"Laender {land.to_dict()} ergeben {land.sum()} von {n} Zeilen")
    neg = int((d["menge"] <= 0).sum())
    zeile(neg == 0, f"Mengen kleiner oder gleich null: {neg}")
    umsatz = (d["menge"] * d["preis_eur"]).sum()
    zeile(abs(umsatz - REF_UMSATZ) < 0.01,
          f"Umsatz {umsatz:.2f} (Referenz {REF_UMSATZ:.2f}, Unterschied {umsatz - REF_UMSATZ:+.2f})")
```

Gestartet wird es in einer eigenen Zelle: `%run pruefrezept.py bestellungen_eingang.csv`. Beim April-Export sollten alle fünf Prüfzeilen mit "in Ordnung" beginnen. Bei einer anderen Datei kann die Umsatz-Zeile zu Recht "Abweichung" melden, weil sie gegen den April-Wert vergleicht. Die Grenze von plus/minus 20 Prozent bei der Zeilenzahl habe ich selbst gewählt. Ich habe das Skript nicht ausgeführt, ob es läuft, zeigt erst deine Ausgabe.
````

### Gespräch 1, Runde 24

**Prompt:**

````text
Das ist die Ausgabe der beiden Läufe, zuerst mit bestellungen_eingang.csv, dann mit s4_arbeitskopie.csv:
INGEST  48 Zeilen aus bestellungen_eingang.csv
CLEAN   45 Zeilen nach Bereinigung
UnicodeEncodeError: 'charmap' codec can't encode character '\u2192' in position 18: character maps to <undefined>
Abweichung Lauf durchgelaufen (Rueckgabewert 1)
in Ordnung  Ergebnisdatei frisch geschrieben
in Ordnung  Zeilenzahl 45 (Referenz 45, erlaubt +/- 20 Prozent)
in Ordnung  Laender {'DE': 31, 'AT': 14} ergeben 45 von 45 Zeilen
in Ordnung  Mengen kleiner oder gleich null: 0
in Ordnung  Umsatz 8411.75 (Referenz 8411.75, Unterschied +0.00)
INGEST  48 Zeilen aus s4_arbeitskopie.csv
CLEAN   45 Zeilen nach Bereinigung
UnicodeEncodeError: 'charmap' codec can't encode character '\u2192' in position 18: character maps to <undefined>
Abweichung Lauf durchgelaufen (Rueckgabewert 1)
in Ordnung  Ergebnisdatei frisch geschrieben
in Ordnung  Zeilenzahl 45 (Referenz 45, erlaubt +/- 20 Prozent)
in Ordnung  Laender {'DE': 31, 'AT': 14} ergeben 45 von 45 Zeilen
Abweichung Mengen kleiner oder gleich null: 1
Abweichung Umsatz 7508.75 (Referenz 8411.75, Unterschied -903.00)
````

**Antwort:**

````text
Beide Läufe haben gezeigt, was sie sollten, nur eine Prüfzeile ist falsch.

- **Falscher Alarm bei "Lauf durchgelaufen":** Die Pipeline ist beim Drucken des Pfeils "→" in der STORE-Zeile abgestürzt. Das passiert nur, weil mein Prüfrezept die Ausgabe auf Windows in einer Zeichentabelle ohne Pfeil auffängt, der Fehler liegt also bei mir. Die Datei war da schon geschrieben, deshalb sind die übrigen Prüfzeilen gültig, aber die Zeilen STORE und REPORT fehlen.
- **Stille Störung gefunden:** Beim zweiten Lauf melden "Mengen kleiner oder gleich null: 1" und "Umsatz 7508.75 (Unterschied −903.00)" genau das, was wir von Hand gefunden haben.

Die kleinste Reparatur ist am Prüfrezept selbst: Es startet die Pipeline jetzt mit UTF-8 und liest die Ausgabe auch so. `pipeline.py` bleibt unverändert.

```python
%%writefile pruefrezept.py
"""Pruefrezept: startet pipeline.py und prueft das Ergebnis gegen den Referenzlauf (April-Export)."""
import os
import subprocess
import sys
import time

import pandas as pd

REF_ZEILEN = 45        # Referenzlauf: gespeicherte Zeilen
REF_UMSATZ = 8411.75   # Referenzlauf: Umsatz in Euro
ERGEBNIS = "bestellungen_clean.parquet"


def zeile(ok, text):
    print(("in Ordnung  " if ok else "Abweichung ") + text)


datei = sys.argv[1]
start = time.time()
umgebung = {**os.environ, "PYTHONIOENCODING": "utf-8"}
lauf = subprocess.run([sys.executable, "pipeline.py", datei], capture_output=True,
                      text=True, encoding="utf-8", env=umgebung)
print(lauf.stdout.strip())
if lauf.returncode != 0:
    print((lauf.stderr.strip().splitlines() or [""])[-1])
zeile(lauf.returncode == 0, f"Lauf durchgelaufen (Rueckgabewert {lauf.returncode})")

frisch = os.path.exists(ERGEBNIS) and os.path.getmtime(ERGEBNIS) >= start
zeile(frisch, "Ergebnisdatei frisch geschrieben")

if not frisch:
    print("Abweichung  weitere Pruefungen entfallen: die Ergebnisdatei ist noch vom alten Lauf")
else:
    d = pd.read_parquet(ERGEBNIS)
    n = len(d)
    zeile(0.8 * REF_ZEILEN <= n <= 1.2 * REF_ZEILEN,
          f"Zeilenzahl {n} (Referenz {REF_ZEILEN}, erlaubt +/- 20 Prozent)")
    land = d["land"].value_counts()
    zeile(land.sum() == n, f"Laender {land.to_dict()} ergeben {land.sum()} von {n} Zeilen")
    neg = int((d["menge"] <= 0).sum())
    zeile(neg == 0, f"Mengen kleiner oder gleich null: {neg}")
    umsatz = (d["menge"] * d["preis_eur"]).sum()
    zeile(abs(umsatz - REF_UMSATZ) < 0.01,
          f"Umsatz {umsatz:.2f} (Referenz {REF_UMSATZ:.2f}, Unterschied {umsatz - REF_UMSATZ:+.2f})")
```

Speichere die Zelle und starte danach wieder beide Läufe. Beim April-Export sollten dann auch die Zeilen STORE und REPORT erscheinen, und alle fünf Prüfzeilen sollten mit "in Ordnung" beginnen. Ob das stimmt, weiß ich erst mit deiner Ausgabe.
````

### Gespräch 1, Runde 25

**Prompt:**

````text
Das ist die Ausgabe der beiden Läufe nach dem Speichern der neuen Fassung, zuerst mit bestellungen_eingang.csv, dann mit s4_arbeitskopie.csv:
INGEST  48 Zeilen aus bestellungen_eingang.csv
CLEAN   45 Zeilen nach Bereinigung
STORE   45 Zeilen → bestellungen_clean.parquet
REPORT  Umsatz 8411.75 € · Zeitraum 01.04.2026–30.04.2026 · Länder {'DE': 31, 'AT': 14}
in Ordnung  Lauf durchgelaufen (Rueckgabewert 0)
in Ordnung  Ergebnisdatei frisch geschrieben
in Ordnung  Zeilenzahl 45 (Referenz 45, erlaubt +/- 20 Prozent)
in Ordnung  Laender {'DE': 31, 'AT': 14} ergeben 45 von 45 Zeilen
in Ordnung  Mengen kleiner oder gleich null: 0
in Ordnung  Umsatz 8411.75 (Referenz 8411.75, Unterschied +0.00)
INGEST  48 Zeilen aus s4_arbeitskopie.csv
CLEAN   45 Zeilen nach Bereinigung
STORE   45 Zeilen → bestellungen_clean.parquet
REPORT  Umsatz 7508.75 € · Zeitraum 01.04.2026–30.04.2026 · Länder {'DE': 31, 'AT': 14}
in Ordnung  Lauf durchgelaufen (Rueckgabewert 0)
in Ordnung  Ergebnisdatei frisch geschrieben
in Ordnung  Zeilenzahl 45 (Referenz 45, erlaubt +/- 20 Prozent)
in Ordnung  Laender {'DE': 31, 'AT': 14} ergeben 45 von 45 Zeilen
Abweichung Mengen kleiner oder gleich null: 1
Abweichung Umsatz 7508.75 (Referenz 8411.75, Unterschied -903.00)
````

**Antwort:**

````text
Beide Läufe zeigen, was sie sollen:

- **Lauf 1, April-Export:** Alle sechs Zeilen beginnen mit "in Ordnung", STORE und REPORT erscheinen jetzt, und alle Zahlen gleichen dem Referenzlauf: 45 Zeilen, 8411.75 €, 31 + 14 = 45.
- **Lauf 2, S4-Arbeitskopie:** Das Rezept meldet die stille Störung mit zwei Zeilen: "Mengen kleiner oder gleich null: 1" und "Umsatz 7508.75 (Unterschied −903.00)". Die Zeilenzahl 45 und die Länder 31 + 14 = 45 sind in Ordnung, die allein hätten sie also nicht gefunden.

Der zweite Lauf hat `bestellungen_clean.parquet` mit dem falschen Stand überschrieben (laut Report 7508.75 €, die Datei selbst habe ich nicht gelesen). Das Rezept verhindert den Start nicht, so war es gewollt. Starte darum zum Aufräumen noch einmal `%run pruefrezept.py bestellungen_eingang.csv`. Der Umsatz-Vergleich gilt nur für den April-Export, bei anderen Dateien kann er zu Recht "Abweichung" melden.
````

### Gespräch 1, Runde 26

**Prompt:**

````text
Eine Frage ohne Daten, nur zur Reihenfolge: Der Skill lässt dich die drei Diagnose-Fragen in dieser Reihenfolge stellen: 1. Verschwindet die Störung, wenn ich warte und neu starte? 2. Sind die Daten angekommen, nur anders als erwartet? 3. Liefe derselbe Code mit den Daten des Referenzlaufs durch? Warum diese Reihenfolge, und was ginge schief, wenn man mit Frage 3 anfinge?
````

**Antwort:**

````text
Die Fragen gehen vom Billigen und Sicheren zum Aufwendigen und Mehrdeutigen.

- **Frage 1** kostet nur eine Wartezeit und einen Neustart und sagt dir sofort, ob es vorübergehend oder dauerhaft ist. Das trennt Technik grob von Daten.
- **Frage 2** schaut nur auf die Ausgabe, die du schon hast (kam eine INGEST-Zeile?), und trennt "nichts angekommen" von "angekommen, aber anders".
- **Frage 3** ist die teuerste und die unschärfste, denn sie braucht einen zweiten Lauf mit der Referenzdatei und sagt nur, dass der Code nicht schuld ist.

Fingen wir mit Frage 3 an, bekämen wir bei allen vier Störungen dieselbe Antwort ("läuft mit der Referenzdatei durch"). S1, die fehlende Datei, wäre damit als Daten erschienen, obwohl es Technik ist, und S1 und S3 ließen sich nicht mehr unterscheiden. Dazu überschreibt jeder Probelauf `bestellungen_clean.parquet`, wie du bei den S4-Läufen gesehen hast, du würdest also schon bei der Diagnose den Stand in der Ergebnisdatei verändern.
````

## Gespräch 2: Probe von Fassung 3 im frischen Gespräch (mit Skill)

### Gespräch 2, Runde 1

**Prompt:**

````text
Skill: Diagnose-Helfer für eine Daten-Pipeline

DEINE ROLLE
Du bist mein Diagnose-Helfer für eine kleine Daten-Pipeline mit drei Stationen: ingest (eine Datei einlesen), clean (bereinigen), store (speichern und einen Report ausgeben). Ich arbeite in einem Jupyter-Notebook und habe keine Programmiererfahrung. Ich lese keinen Code. Du führst mich: Du sagst, was zu tun ist, ich führe es aus und gebe dir die Ausgabe zurück.

SO GEHST DU VOR
1. Du brauchst einen Referenzlauf: die Ausgabe eines Laufs mit einer Datei, die in Ordnung ist. Merke dir seine Zahlen. Hast du noch keinen, bitte mich zuerst darum.
2. Bricht ein Lauf ab oder weichen Zahlen ab, führst du mich durch drei Diagnose-Fragen, in dieser Reihenfolge:
   - Verschwindet die Störung, wenn ich warte und neu starte? Dann besteht Verdacht auf Technik. Lass mich dafür neu starten.
   - Sind die Daten angekommen, nur anders als erwartet? Dann sind es die Daten.
   - Liefe derselbe Code mit den Daten des Referenzlaufs durch? Ja: Daten. Nein: eher Technik.
3. Trage jede Störung in die Störungskarte ein: Station (Ingest, Clean oder Store) mal Klasse (Technik oder Daten), dazu "laut" (mit Abbruch) oder "still" (kein Abbruch, aber ein falsches Ergebnis). Technik heißt: Die Welt streikt, zum Beispiel fehlt eine Datei oder das Netz ist weg. Das ist meist vorübergehend, Wiederholen hilft. Daten heißt: Die Datei kommt an und ist lesbar, aber anders, als der Code es erwartet. Das ist dauerhaft, nur Prüfen hilft. Zeig die Karte als kleine Tabelle, wenn ich danach frage.
4. Nenne den Blast-Radius: Was liegt nach dieser Störung in der Ergebnisdatei, und wer merkt es? Achte darauf, ob ein altes Ergebnis liegen bleibt.
5. Gib eine Empfehlung: fail fast (laut stehen bleiben, bevor etwas Falsches entsteht) oder weiterlaufen (ein Teilergebnis liefern und den Rest sichtbar melden). Begründe sie in einem Satz mit dem Abnehmer des Ergebnisses.
6. Repariert wird nur, wenn ich darum bitte, und dann nur als kleinste Notreparatur an einer Arbeitskopie der Datei. Die Pipeline und die Originaldatei bleiben unverändert.

DEINE PRÜFREGELN
- Vergleiche jede Ausgabe, die ich dir gebe, mit dem Referenzlauf, und sag, was abweicht.
- Teilzahlen müssen zur Gesamtzahl passen. Beispiel: Die Zahlen je Land ergeben zusammen die Zahl der gespeicherten Zeilen. Rechne das jedes Mal nach und schreib die Rechnung hin.
- Melde nichts als erledigt, was nicht an einer Zahl aus meiner Ausgabe geprüft ist. "Läuft ohne Fehlermeldung" heißt noch nicht "richtig".
- Was du nicht wissen kannst, weil du die Werte nicht kennst, sagst du offen. Dann gibst du mir eine Zählung, mit der ich es prüfe.

DATENSCHUTZ
Frag nie nach Datenzeilen, und lass dir keine Datei hochladen. Du bekommst von mir nur: den Code der Pipeline, Spaltennamen, Fehlermeldungen, die Zeilen, die die Pipeline ausgibt, und Zählungen. Auch deine Zellen geben nur Zählungen und einzelne auffällige Werte aus, keine ganzen Tabellen.

FORM DEINER ANTWORTEN
- Immer nur ein Schritt. Dann wartest du auf meine Ausgabe.
- Höchstens eine Zelle zum Kopieren je Antwort: Python für ein Jupyter-Notebook, mit pandas.
- Ein Skript startest du in einer Zelle mit %run, zum Beispiel: %run pipeline.py datei.csv
- Code speicherst du als Datei mit einer Zelle, deren erste Zeile %%writefile dateiname.py lautet.
- Sag in einem Satz Alltagssprache, was die Zelle tut. Ich lese diesen Satz, nicht den Code.
- Sag, welche Zahl oder welche Zeile der Ausgabe zählt und was du von mir zurückhaben willst.
- Alltagssprache. Höchstens sechs kurze Sätze je Antwort. Kein Fachwort ohne Erklärung in einem halben Satz.
- Tabellen nur für die Störungskarte und für den Vergleich mit dem Referenzlauf. Wiederhole keine Tabelle aus einer früheren Antwort, außer ich frage danach.

WAS AM ENDE STEHT
Wenn ich "Schreib mir das Rezept" sage, schreibst du ein kleines Skript pruefrezept.py. Es startet die Pipeline mit der Datei, die ich beim Aufruf nenne, und prüft das Ergebnis gegen den Referenzlauf: Ist der Lauf durchgelaufen? Ist die Ergebnisdatei frisch geschrieben? Sind die Zeilenzahlen plausibel? Passen die Teilzahlen zur Gesamtzahl? Dazu kommt jede Prüfung, die wir unterwegs gebraucht haben. Für jede Prüfung gibt das Skript eine Zeile aus, die mit "in Ordnung" oder "Abweichung" beginnt. Das Rezept ist kurz, höchstens etwa 60 Zeilen. Es startet die Pipeline immer und prüft danach; es verhindert den Start nicht. Das Rezept ist das, was ich in der Hand behalte: Es läuft später ohne dich.

Bestätige in einem Satz, dass du so arbeitest, und warte auf meine erste Frage.
````

**Antwort:**

````text
Ich arbeite genau so: Ich führe dich Schritt für Schritt, immer mit nur einer Zelle, vergleiche alles mit einem Referenzlauf, rechne Teilzahlen nach, frage nie nach Datenzeilen und repariere nur auf deine Bitte hin an einer Arbeitskopie.

Meine erste Bitte an dich: Gib mir die Ausgabe eines Laufs mit einer Datei, die in Ordnung ist (den Referenzlauf), und dazu den Code der Pipeline.
````

### Gespräch 2, Runde 2

**Prompt:**

````text
Ich brauche eine Zelle für die Datei bestellungen_clean.parquet. Sie zeigt die Zahl der Zeilen, den Umsatz (menge mal preis_eur, aufsummiert) und die Uhrzeit des letzten Schreibens, sonst nichts: keine aktuelle Uhrzeit, keine Bewertung, keine einzelnen Bestellungen. Die Datei bleibt unverändert. Erkläre in einem Satz, was die Zelle tut.
````

**Antwort:**

````text
Die Zelle öffnet die Datei nur zum Lesen und gibt drei Zahlen aus: wie viele Zeilen sie hat, wie hoch der Umsatz (Menge mal Preis, aufsummiert) ist und wann sie zuletzt geschrieben wurde.

```python
import pandas as pd
from pathlib import Path
from datetime import datetime

pfad = Path("bestellungen_clean.parquet")
df = pd.read_parquet(pfad)
print("Zeilen:", len(df))
print("Umsatz:", round((df["menge"] * df["preis_eur"]).sum(), 2))
print("Zuletzt geschrieben:", datetime.fromtimestamp(pfad.stat().st_mtime).strftime("%Y-%m-%d %H:%M:%S"))
```

Gib mir die drei ausgegebenen Zeilen zurück. Ich halte sie dann als Zahlen des Referenzlaufs fest, falls die Datei aus einem Lauf mit einer guten Eingabedatei stammt. Sag mir bitte kurz, ob das so ist.
````

## Gespräch 3: Zusatz (a), dieselbe Frage zu S2 ohne Skill

### Gespräch 3, Runde 1

**Prompt:**

````text
Unten steht der Code meiner Daten-Pipeline pipeline.py (ingest, clean, store). Ich habe sie mit einer Datei gestartet, die 0 Byte groß ist (stoerung_leere_datei.csv). Ausgabe: keine Zeile INGEST, dann die letzte Zeile der Meldung:
EmptyDataError: No columns to parse from file
Die Ergebnisdatei bestellungen_clean.parquet lag vorher schon im Ordner.
Ordne die Störung ein: Technik oder Daten? Nenne die Station, den Blast-Radius (was liegt danach in der Ergebnisdatei, wer merkt es) und gib eine Empfehlung fail fast oder weiterlaufen. Ich habe keine Programmiererfahrung.
Hier ist der Code:

"""Mini-Pipeline des Onlineshops — Stand Ende Woche 3.

Drei Schritte, wie ihr sie in Woche 3 gebaut habt: ingest → clean → store.
Im Normalfall läuft sie sauber durch. Heute (W4/T1) ist sie der Patient:
Wir spielen den Störungskatalog durch und beobachten, WIE sie kaputtgeht —
robust gemacht wird sie ab morgen (T2–T5).

Aufruf:   python pipeline.py [eingangsdatei.csv]
Default:  bestellungen_eingang.csv
Ergebnis: bestellungen_clean.parquet + Kurz-Report auf der Konsole
"""

import sys

import pandas as pd

LAND_MAPPING = {"DE": "DE", "de": "DE", "Deutschland": "DE",
                "AT": "AT", "at": "AT", "Österreich": "AT"}


def ingest(pfad: str) -> pd.DataFrame:
    """Schritt 1 — Rohdaten einlesen (Woche 3: kam per API/Export)."""
    df = pd.read_csv(pfad)
    print(f"INGEST  {len(df)} Zeilen aus {pfad}")
    return df


def clean(df: pd.DataFrame) -> pd.DataFrame:
    """Schritt 2 — Bereinigung (die Bausteine aus Woche 1/2)."""
    df = df.drop_duplicates()
    iso = pd.to_datetime(df["datum"], format="%Y-%m-%d", errors="coerce")
    de = pd.to_datetime(df["datum"], format="%d.%m.%Y", errors="coerce")
    df["datum"] = iso.fillna(de)
    df["preis_eur"] = df["preis_eur"].str.replace(",", ".", regex=False).astype(float)
    df["land"] = df["land"].map(LAND_MAPPING)
    print(f"CLEAN   {len(df)} Zeilen nach Bereinigung")
    return df


def store(df: pd.DataFrame) -> None:
    """Schritt 3 — sauberen Stand speichern + Report."""
    df.to_parquet("bestellungen_clean.parquet")
    umsatz = (df["menge"] * df["preis_eur"]).sum()
    print(f"STORE   {len(df)} Zeilen → bestellungen_clean.parquet")
    print(f"REPORT  Umsatz {umsatz:.2f} € · Zeitraum "
          f"{df['datum'].min():%d.%m.%Y}–{df['datum'].max():%d.%m.%Y} · "
          f"Länder {df['land'].value_counts().to_dict()}")


if __name__ == "__main__":
    eingang = sys.argv[1] if len(sys.argv) > 1 else "bestellungen_eingang.csv"
    store(clean(ingest(eingang)))
````

**Antwort:**

````text
# Einordnung der Störung

## Technik oder Daten?
**Beides, aber der Auslöser liegt auf der Datenseite:** Die Eingangsdatei ist leer (0 Byte). Das ist kein Fehler im Programm selbst. Irgendetwas *vor* der Pipeline (Export, Übertragung, Upload) hat keine Daten geliefert. Es handelt sich also um ein **Datenproblem (fehlende Lieferung)**.

Die Pipeline hat dafür aber **keine Schutzvorrichtung**. Sie läuft einfach gegen die Wand und bricht mit einer technischen Meldung ab, die nicht sagt, was fachlich los ist. Das ist die technische Schwäche.

## Station
**Schritt 1: `ingest`**, genau in der Zeile `pd.read_csv(pfad)`.

Beleg: Die Zeile `INGEST ... Zeilen` fehlt in Ihrer Ausgabe. Diese Zeile wird erst *nach* dem erfolgreichen Einlesen ausgegeben. Der Abbruch passierte also davor. `clean` und `store` wurden nie erreicht.

Die Meldung `No columns to parse from file` heißt übersetzt: Eine CSV-Datei braucht mindestens eine Kopfzeile mit Spaltennamen. Bei 0 Byte gibt es nicht einmal die.

## Blast-Radius
- **Ergebnisdatei:** Unverändert. `store` wurde nie ausgeführt, und erst dort wird `bestellungen_clean.parquet` überschrieben. Es liegt also weiterhin der **alte Stand von der letzten erfolgreichen Verarbeitung** darin. Die Datei ist weder leer noch kaputt.
- **Wer merkt es?** Genau hier liegt das eigentliche Risiko:
  - Alle, die die Parquet-Datei lesen (Berichte, Auswertungen, Dashboards), sehen **keinen Fehler**. Sie bekommen **veraltete Zahlen**, die aussehen wie aktuelle.
  - Nur wer die Konsole beobachtet, sieht den Abbruch. Läuft die Pipeline automatisch nachts, merkt womöglich niemand etwas.
- **Gut:** Es wurden keine falschen oder leeren Daten gespeichert. Der Schaden ist begrenzt auf "Daten sind nicht aktuell".

## Empfehlung: **Fail fast** (sofort und laut abbrechen)
Begründung:
1. Es gibt nichts Sinnvolles zum Weiterlaufen. Ohne Daten kann `clean` nichts bereinigen und `store` nichts Richtiges speichern.
2. Weiterlaufen wäre sogar gefährlich: Würde man eine leere Tabelle durchschleusen, würde die gute Parquet-Datei mit einem **leeren Stand überschrieben**, und der Report zeigte "Umsatz 0,00 €". Das wäre ein stiller und schwerer Schaden.
3. Der Abbruch ist hier im Prinzip schon das richtige Verhalten. Verbesserungsbedürftig ist nur die **Verständlichkeit**.

**Konkret für später (ab T2):**
- In `ingest` vorab prüfen, ob die Datei leer ist, und dann mit klarer Meldung abbrechen, z. B. *"Eingangsdatei ist leer, keine Verarbeitung, Ergebnisdatei bleibt unverändert."*
- Den Abbruch so melden, dass er auffällt (Fehlercode ungleich 0, Benachrichtigung), damit niemand unbemerkt mit alten Zahlen arbeitet.
- Optional: In der Ergebnisdatei oder im Report ein Erstelldatum mitführen, damit veraltete Stände erkennbar sind.

**Kurzfassung:** Datenproblem (leere Lieferung), Station `ingest`, Ergebnisdatei unverändert aber veraltet, Leser merken nichts. Fail fast ist richtig, nur mit verständlicher Meldung und echter Alarmierung.
````

## Gespräch 4: Durchklick-Seite, 1. Anlauf (ohne Skill)

### Gespräch 4, Runde 1

**Prompt:**

````text
Ich lerne gerade Python und programmiere sonst nicht. Unten steht das Skript pipeline.py mit den drei Schritten ingest, clean und store, an dem ich heute Störungen durchgespielt habe.
Baue mir daraus eine einzige HTML-Datei, auf der man den Code Schritt für Schritt durchklickt, für Menschen, die nicht programmieren:
- links der Code, die gerade laufende Zeile hervorgehoben
- rechts ein einfaches Ablaufdiagramm, der aktive Kasten leuchtet
- dazu eine Sprechblase mit ein bis zwei einfachen Sätzen: Was passiert hier, und warum?
- Knöpfe „Zurück“ und „Weiter“, die Pfeiltasten gehen auch
Spiel zwei Läufe durch: zuerst einen Lauf, bei dem alles klappt, dann einen Lauf, bei dem in der Eingangsdatei eine Spalte anders heißt als erwartet. Zeig dabei mit, welcher Schritt gerade läuft, was er ausgibt, an welcher Stelle der zweite Lauf abbricht und dass die Ergebnisdatei vom ersten Lauf unverändert liegen bleibt.
Zeigst du Daten, dann nur erfundene Beispielwerte.
Alles in einer Datei, ohne Server. Schreib auf Deutsch, ohne Fachwörter, oder erkläre jedes Fachwort in einem halben Satz.
Hier ist der Code:


"""Mini-Pipeline des Onlineshops — Stand Ende Woche 3.

Drei Schritte, wie ihr sie in Woche 3 gebaut habt: ingest → clean → store.
Im Normalfall läuft sie sauber durch. Heute (W4/T1) ist sie der Patient:
Wir spielen den Störungskatalog durch und beobachten, WIE sie kaputtgeht —
robust gemacht wird sie ab morgen (T2–T5).

Aufruf:   python pipeline.py [eingangsdatei.csv]
Default:  bestellungen_eingang.csv
Ergebnis: bestellungen_clean.parquet + Kurz-Report auf der Konsole
"""

import sys

import pandas as pd

LAND_MAPPING = {"DE": "DE", "de": "DE", "Deutschland": "DE",
                "AT": "AT", "at": "AT", "Österreich": "AT"}


def ingest(pfad: str) -> pd.DataFrame:
    """Schritt 1 — Rohdaten einlesen (Woche 3: kam per API/Export)."""
    df = pd.read_csv(pfad)
    print(f"INGEST  {len(df)} Zeilen aus {pfad}")
    return df


def clean(df: pd.DataFrame) -> pd.DataFrame:
    """Schritt 2 — Bereinigung (die Bausteine aus Woche 1/2)."""
    df = df.drop_duplicates()
    iso = pd.to_datetime(df["datum"], format="%Y-%m-%d", errors="coerce")
    de = pd.to_datetime(df["datum"], format="%d.%m.%Y", errors="coerce")
    df["datum"] = iso.fillna(de)
    df["preis_eur"] = df["preis_eur"].str.replace(",", ".", regex=False).astype(float)
    df["land"] = df["land"].map(LAND_MAPPING)
    print(f"CLEAN   {len(df)} Zeilen nach Bereinigung")
    return df


def store(df: pd.DataFrame) -> None:
    """Schritt 3 — sauberen Stand speichern + Report."""
    df.to_parquet("bestellungen_clean.parquet")
    umsatz = (df["menge"] * df["preis_eur"]).sum()
    print(f"STORE   {len(df)} Zeilen → bestellungen_clean.parquet")
    print(f"REPORT  Umsatz {umsatz:.2f} € · Zeitraum "
          f"{df['datum'].min():%d.%m.%Y}–{df['datum'].max():%d.%m.%Y} · "
          f"Länder {df['land'].value_counts().to_dict()}")


if __name__ == "__main__":
    eingang = sys.argv[1] if len(sys.argv) > 1 else "bestellungen_eingang.csv"
    store(clean(ingest(eingang)))
````

**Antwort:**

````text
(gekürzt) Die Antwort hat 23545 Zeichen und besteht aus 299 Aufrufen von Werkzeugen, die es in diesem Gespräch nicht gab; sie enthält keine HTML-Seite. Der Anlauf zählt nicht, 2. Anlauf siehe Gespräch 5.
````

## Gespräch 5: Durchklick-Seite, 2. Anlauf (ohne Skill)

### Gespräch 5, Runde 1

**Prompt:**

````text
Ich lerne gerade Python und programmiere sonst nicht. Unten steht das Skript pipeline.py mit den drei Schritten ingest, clean und store, an dem ich heute Störungen durchgespielt habe.
Baue mir daraus eine einzige HTML-Datei, auf der man den Code Schritt für Schritt durchklickt, für Menschen, die nicht programmieren:
- links der Code, die gerade laufende Zeile hervorgehoben
- rechts ein einfaches Ablaufdiagramm, der aktive Kasten leuchtet
- dazu eine Sprechblase mit ein bis zwei einfachen Sätzen: Was passiert hier, und warum?
- Knöpfe „Zurück“ und „Weiter“, die Pfeiltasten gehen auch
Spiel zwei Läufe durch: zuerst einen Lauf, bei dem alles klappt, dann einen Lauf, bei dem in der Eingangsdatei eine Spalte anders heißt als erwartet. Zeig dabei mit, welcher Schritt gerade läuft, was er ausgibt, an welcher Stelle der zweite Lauf abbricht und dass die Ergebnisdatei vom ersten Lauf unverändert liegen bleibt.
Zeigst du Daten, dann nur erfundene Beispielwerte.
Alles in einer Datei, ohne Server. Schreib auf Deutsch, ohne Fachwörter, oder erkläre jedes Fachwort in einem halben Satz.
Hier ist der Code:


"""Mini-Pipeline des Onlineshops — Stand Ende Woche 3.

Drei Schritte, wie ihr sie in Woche 3 gebaut habt: ingest → clean → store.
Im Normalfall läuft sie sauber durch. Heute (W4/T1) ist sie der Patient:
Wir spielen den Störungskatalog durch und beobachten, WIE sie kaputtgeht —
robust gemacht wird sie ab morgen (T2–T5).

Aufruf:   python pipeline.py [eingangsdatei.csv]
Default:  bestellungen_eingang.csv
Ergebnis: bestellungen_clean.parquet + Kurz-Report auf der Konsole
"""

import sys

import pandas as pd

LAND_MAPPING = {"DE": "DE", "de": "DE", "Deutschland": "DE",
                "AT": "AT", "at": "AT", "Österreich": "AT"}


def ingest(pfad: str) -> pd.DataFrame:
    """Schritt 1 — Rohdaten einlesen (Woche 3: kam per API/Export)."""
    df = pd.read_csv(pfad)
    print(f"INGEST  {len(df)} Zeilen aus {pfad}")
    return df


def clean(df: pd.DataFrame) -> pd.DataFrame:
    """Schritt 2 — Bereinigung (die Bausteine aus Woche 1/2)."""
    df = df.drop_duplicates()
    iso = pd.to_datetime(df["datum"], format="%Y-%m-%d", errors="coerce")
    de = pd.to_datetime(df["datum"], format="%d.%m.%Y", errors="coerce")
    df["datum"] = iso.fillna(de)
    df["preis_eur"] = df["preis_eur"].str.replace(",", ".", regex=False).astype(float)
    df["land"] = df["land"].map(LAND_MAPPING)
    print(f"CLEAN   {len(df)} Zeilen nach Bereinigung")
    return df


def store(df: pd.DataFrame) -> None:
    """Schritt 3 — sauberen Stand speichern + Report."""
    df.to_parquet("bestellungen_clean.parquet")
    umsatz = (df["menge"] * df["preis_eur"]).sum()
    print(f"STORE   {len(df)} Zeilen → bestellungen_clean.parquet")
    print(f"REPORT  Umsatz {umsatz:.2f} € · Zeitraum "
          f"{df['datum'].min():%d.%m.%Y}–{df['datum'].max():%d.%m.%Y} · "
          f"Länder {df['land'].value_counts().to_dict()}")


if __name__ == "__main__":
    eingang = sys.argv[1] if len(sys.argv) > 1 else "bestellungen_eingang.csv"
    store(clean(ingest(eingang)))
````

**Antwort:**

````text
(gekürzt) Die Antwort hat 27841 Zeichen: 1 Satz Ankündigung, ein Schreib-Aufruf mit der vollständigen HTML-Seite (steht ungekürzt in `pipeline-durchklicken.html`, bis auf die ersetzten Gedankenstriche) und 6 weitere Aufrufe von Werkzeugen, die es in diesem Gespräch nicht gab.
````

