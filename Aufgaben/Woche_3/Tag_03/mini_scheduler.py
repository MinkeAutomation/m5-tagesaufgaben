"""Mini-Scheduler für den Frühdienst.

Startet einen kleinen Job mehrmals hintereinander, mit einer Pause dazwischen,
und schreibt für jeden Lauf eine Zeile ins Lauf-Protokoll.
Start im Notebook:  %run mini_scheduler.py      Im Terminal:  python mini_scheduler.py
"""
import time
from datetime import datetime
from pathlib import Path

PROTOKOLL = Path("mein_lauf_protokoll.csv")
PAUSE_SEKUNDEN = 5
ANZAHL_LAEUFE = 3


def job():
    """Der Job: tut so, als hole er neue Bestellungen. Dauert etwa eine Sekunde."""
    time.sleep(1)
    return 4  # so viele Bestellungen hat er "geholt"


def protokolliere(lauf_id, start, ende, status, zeilen):
    """Schreibt genau EINE Zeile ins Lauf-Protokoll, in derselben Form wie lauf_protokoll.csv."""
    # Erledigt 1: Gibt es die Datei PROTOKOLL noch nicht, zuerst die Kopfzeile schreiben:
    #         lauf_id,start,ende,status,zeilen
    if not PROTOKOLL.exists():
        with PROTOKOLL.open("a", encoding="utf-8") as datei:
            datei.write("lauf_id,start,ende,status,zeilen\n")
    # Erledigt 2: Eine Zeile anhängen, zum Beispiel: 1,2026-12-16 10:15:03,2026-12-16 10:15:04,ok,4
    #         Die Zeiten im Format %Y-%m-%d %H:%M:%S
    with PROTOKOLL.open("a", encoding="utf-8") as datei:
        datei.write(f"{lauf_id},{start:%Y-%m-%d %H:%M:%S},{ende:%Y-%m-%d %H:%M:%S},{status},{zeilen}\n")


def main():
    for lauf_id in range(1, ANZAHL_LAEUFE + 1):
        start = datetime.now()
        status, zeilen = "nicht gelaufen", 0
        # Erledigt 3: job() aufrufen. Klappt es: status "ok" und zeilen = das Ergebnis von job().
        #         Bricht job() ab: status "fehler". Stichwort: try und except.
        try:
            zeilen = job()
            status = "ok"
        except Exception:
            status = "fehler"
        ende = datetime.now()
        protokolliere(lauf_id, start, ende, status, zeilen)
        print(f"Lauf {lauf_id}: Start {start:%H:%M:%S}, Status {status}, {zeilen} Zeilen")
        if status == "ok" and zeilen == 0:
            print(f"Warnung: Lauf {lauf_id} meldet ok, hat aber 0 Zeilen geliefert.")
        # Erledigt 4: Vor dem nächsten Lauf PAUSE_SEKUNDEN warten. Nach dem letzten Lauf nicht mehr.
        if lauf_id < ANZAHL_LAEUFE:
            time.sleep(PAUSE_SEKUNDEN)


if __name__ == "__main__":
    main()
