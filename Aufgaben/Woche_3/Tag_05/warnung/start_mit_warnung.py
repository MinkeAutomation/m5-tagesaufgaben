"""Gesonderter Start mit Warnstatus. Die Pipeline-Module bleiben unverändert."""
import argparse
import csv
import os
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path

import warn_config as config
from alarm_log import alarm_logger


def ueberwacht_starten(projekt, zustand):
    """Startet die Pipeline, prüft 0 Ergebniszeilen und leere Zahlen und merkt nur Erfolg."""
    zustand.mkdir(parents=True, exist_ok=True)
    log = alarm_logger(zustand / "alarm.log")
    try:
        lauf = subprocess.run(
            [sys.executable, "-X", "utf8", "run_pipeline.py"], cwd=projekt,
            capture_output=True, text=True, encoding="utf-8",
            timeout=config.LAUF_TIMEOUT,
        )
        if lauf.returncode != 0:
            log.error("Pipeline fehlgeschlagen (Exitcode %d)", lauf.returncode)
            return 1
        with (projekt / "ausgabe" / "bestellungen_clean.csv").open(
            encoding="utf-8", newline=""
        ) as datei:
            zeilen = list(csv.DictReader(datei))
        if not zeilen:
            log.warning("Pipeline meldet Erfolg, aber das Ergebnis hat 0 Zeilen")
            return 2
        leer = {}
        for spalte in config.ZAHLEN_SPALTEN:
            leer[spalte] = sum(not (zeile.get(spalte) or "").strip() for zeile in zeilen)
        fehlend = ", ".join(f"{spalte} {anzahl}" for spalte, anzahl in leer.items() if anzahl)
        if fehlend:
            log.warning("Pipeline meldet Erfolg, aber im Ergebnis fehlen Zahlen: %s", fehlend)
            return 2
        # Erst nach erfolgreichem Lauf und beiden Prüfungen aktualisieren.
        temp = zustand / "letzter_erfolg.tmp"
        temp.write_text(datetime.now(timezone.utc).isoformat(), encoding="utf-8")
        os.replace(temp, zustand / "letzter_erfolg.txt")
        return 0
    except (OSError, UnicodeError, csv.Error, subprocess.TimeoutExpired):
        # Keine vollständigen Tracebacks oder internen Pfade in der Alarmdatei.
        log.error("Pipeline oder Ergebnisprüfung fehlgeschlagen")
        return 1
    finally:
        for handler in list(log.handlers):
            handler.close()
            log.removeHandler(handler)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--projekt", type=Path, default=config.PROJEKT)
    parser.add_argument("--zustand", type=Path, default=config.ZUSTAND)
    args = parser.parse_args()
    raise SystemExit(ueberwacht_starten(args.projekt.resolve(), args.zustand.resolve()))
