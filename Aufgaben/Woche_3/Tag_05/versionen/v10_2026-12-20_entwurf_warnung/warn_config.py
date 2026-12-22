"""Pfade und Schwelle des gesonderten Warnungs-Zusatzes."""
from datetime import timedelta
from pathlib import Path

BASIS = Path(__file__).resolve().parent
PROJEKT = BASIS.parent / "pipeline-projekt"
ZUSTAND = BASIS / "zustand"
ALARM = ZUSTAND / "alarm.log"
ERFOLG = ZUSTAND / "letzter_erfolg.txt"
MAX_ALTER = timedelta(hours=25)
LAUF_TIMEOUT = 600
