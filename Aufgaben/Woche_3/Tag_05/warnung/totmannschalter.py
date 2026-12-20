"""Unabhängiger Totmannschalter, startet die Pipeline nicht."""
import argparse
from datetime import datetime, timezone
from pathlib import Path

import warn_config as config
from alarm_log import alarm_logger


def pruefe_erfolg(pfad, jetzt=None):
    """Liefert 0 nur für einen gültigen Erfolg jünger als 25 h."""
    jetzt = jetzt if jetzt is not None else datetime.now(timezone.utc)
    try:
        erfolg = datetime.fromisoformat(pfad.read_text(encoding="utf-8").strip())
        if erfolg.tzinfo is None or erfolg.utcoffset() is None:
            return 1, "ALARM: Erfolgszeitstempel ohne Zeitzone"
        alter = jetzt - erfolg
    except (OSError, UnicodeError, ValueError, OverflowError):
        return 1, "ALARM: Erfolgszeitstempel fehlt oder ist ungültig"
    if alter.total_seconds() < 0:
        return 1, "ALARM: Erfolgszeitstempel liegt in der Zukunft"
    if alter >= config.MAX_ALTER:
        return 1, "ALARM: Kein erfolgreicher Lauf jünger als 25 h"
    return 0, "OK: Letzter erfolgreicher Lauf ist jünger als 25 h"


def main(zustand):
    """Prüft die Datei von außen und schreibt einen Alarm bei Ausfall."""
    code, meldung = pruefe_erfolg(zustand / "letzter_erfolg.txt")
    print(meldung)
    if code:
        log = alarm_logger(zustand / "alarm.log")
        try:
            log.error(meldung)
        finally:
            for handler in list(log.handlers):
                handler.close()
                log.removeHandler(handler)
    return code


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--zustand", type=Path, default=config.ZUSTAND)
    args = parser.parse_args()
    raise SystemExit(main(args.zustand.resolve()))
