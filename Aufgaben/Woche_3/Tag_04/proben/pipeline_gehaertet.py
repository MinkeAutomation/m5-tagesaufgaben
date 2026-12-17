"""pipeline_gehaertet.py: Zusatz für die Probe zum gleichzeitigen Start. Das ist NICHT die Abgabedatei, die Abgabedatei ist pipeline.py.

Unterschied zu pipeline.py: Der Zustand steht in der Datenbank und wird zusammen mit den Daten in 1 Transaktion
geschrieben. BEGIN IMMEDIATE lässt nur 1 Lauf gleichzeitig schreiben, ein 2. Prozess wartet bis zum Ende des 1.
Das Protokoll steht in der Tabelle lauf (Lauf-ID als AUTOINCREMENT) und wird zusätzlich ausgegeben.
Start: python pipeline_gehaertet.py (im Ordner mit den Lieferungen)
"""
import glob
import sqlite3

import pandas as pd

DB = "shop.db"
MUSTER = "lieferung_*"
spalten = ["bestell_id", "datum", "kunde_email", "land", "produkt", "menge", "preis_eur"]


def lade_lieferung(pfad):
    """Liest eine Lieferung als Tabelle."""
    if pfad.endswith(".json"):
        return pd.read_json(pfad)
    return pd.read_csv(pfad)


def lauf():
    """Ein Lauf: Daten, Zustand und Protokollzeile in 1 Transaktion."""
    con = sqlite3.connect(DB, timeout=30, isolation_level=None)
    con.execute("BEGIN IMMEDIATE")
    try:
        con.execute("""CREATE TABLE IF NOT EXISTS bestellungen (
            bestell_id INTEGER PRIMARY KEY,
            datum TEXT, kunde_email TEXT, land TEXT,
            produkt TEXT, menge INTEGER, preis_eur REAL)""")
        con.execute("CREATE TABLE IF NOT EXISTS verarbeitet (datei TEXT PRIMARY KEY)")
        con.execute("CREATE TABLE IF NOT EXISTS lauf (lauf_id INTEGER PRIMARY KEY AUTOINCREMENT, neue INTEGER, zeilen INTEGER)")
        bekannt = {zeile[0] for zeile in con.execute("SELECT datei FROM verarbeitet")}
        neue = [d for d in sorted(glob.glob(MUSTER)) if d not in bekannt]
        zeilen = 0
        for pfad in neue:
            df = lade_lieferung(pfad)
            con.executemany(
                "INSERT OR REPLACE INTO bestellungen VALUES (?,?,?,?,?,?,?)",
                df[spalten].itertuples(index=False, name=None))
            con.execute("INSERT INTO verarbeitet VALUES (?)", (pfad,))
            zeilen += len(df)
        lauf_id = con.execute("INSERT INTO lauf (neue, zeilen) VALUES (?, ?)", (len(neue), zeilen)).lastrowid
        bestand = con.execute("SELECT COUNT(*) FROM bestellungen").fetchone()[0]
        con.execute("COMMIT")
    except BaseException:
        con.execute("ROLLBACK")
        raise
    finally:
        con.close()
    print(f"Lauf {lauf_id}: {len(neue)} neue Dateien, {zeilen} Zeilen verarbeitet, Tabelle: {bestand} Bestellungen")


lauf()
