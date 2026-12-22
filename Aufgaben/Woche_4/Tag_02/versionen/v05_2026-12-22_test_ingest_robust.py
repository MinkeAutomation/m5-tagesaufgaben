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
