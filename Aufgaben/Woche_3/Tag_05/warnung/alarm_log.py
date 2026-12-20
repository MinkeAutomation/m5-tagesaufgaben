"""Warnungen und Fehler aktiv in die Alarmdatei schreiben."""
import logging
from pathlib import Path


def alarm_logger(pfad):
    """Erzeugt einen eigenen Logger mit Dateihandler ab WARNING."""
    Path(pfad).parent.mkdir(parents=True, exist_ok=True)
    logger = logging.Logger("warnung", level=logging.WARNING)
    handler = logging.FileHandler(pfad, encoding="utf-8")
    handler.setLevel(logging.WARNING)
    handler.setFormatter(logging.Formatter("%(asctime)s %(levelname)s %(message)s"))
    logger.addHandler(handler)
    return logger
