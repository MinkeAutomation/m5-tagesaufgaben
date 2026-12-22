"""Pfade, Schwelle und geprüfte Zahlenspalten des gesonderten Warnungs-Zusatzes."""
from datetime import timedelta
from pathlib import Path

BASIS = Path(__file__).resolve().parent
PROJEKT = BASIS.parent / "pipeline-projekt"
ZUSTAND = BASIS / "zustand"
ALARM = ZUSTAND / "alarm.log"
ERFOLG = ZUSTAND / "letzter_erfolg.txt"
MAX_ALTER = timedelta(hours=25)
LAUF_TIMEOUT = 600
ZAHLEN_SPALTEN = ("menge", "preis_eur", "umsatz_brutto", "umsatz_netto")
