"""Eure erste Pipeline: ingest -> clean -> store, für den April-Export.

Startbefehl:      python pipeline.py all
Ein Schritt:      python pipeline.py clean
Im Notebook:      %run pipeline.py all

Liest:     bestellungen_april_roh.csv           (Input, nie Output)
Schreibt:  artefakte/01_ingest.parquet, artefakte/02_clean.parquet, artefakte/shop.db
"""
import sqlite3
import sys
from pathlib import Path

import pandas as pd

# Pfade: alle relativ zum Ordner, in dem die Pipeline startet. Nie /Users/... oder C:\...
ROH = Path("bestellungen_april_roh.csv")  # Input, nie Output
ARTEFAKTE = Path("artefakte")
INGEST_ARTEFAKT = ARTEFAKTE / "01_ingest.parquet"
CLEAN_ARTEFAKT = ARTEFAKTE / "02_clean.parquet"
DATENBANK = ARTEFAKTE / "shop.db"

# Regel 5: jede gemessene Schreibweise von land steht in dieser Tabelle, mehr gibt es nicht
LAENDER = {"DE": "DE", "de": "DE", "Deutschland": "DE", "AT": "AT", "Österreich": "AT"}


def pruefe_artefakt_vorhanden_fuer_schritt(artefakt, schritt):
    """Abhängigkeit: Fehlt das Artefakt, bricht der Schritt laut ab."""
    if not artefakt.exists():
        raise FileNotFoundError(f"{schritt} braucht {artefakt.as_posix()}. Zuerst den Schritt davor laufen lassen.")


# ---------------------------------------------------------------- Schritt 1
def ingest() -> Path:
    """Vertrag: liest die Rohdatei unverändert und liefert 01_ingest.parquet,
    mit allen Zeilen und allen Spalten der Rohdatei."""
    df = pd.read_csv(ROH)
    df.to_parquet(INGEST_ARTEFAKT, index=False)

    print(f"[ingest] {len(df)} Zeilen → {INGEST_ARTEFAKT.as_posix()}")
    return INGEST_ARTEFAKT


# ---------------------------------------------------------------- Schritt 2
def bereinige(df: pd.DataFrame) -> pd.DataFrame:
    """Die 7 Regeln von clean, in dieser Reihenfolge, ohne Datei und ohne Prüfung:
    doppelte Zeilen entfernen, datum als Datum, preis_eur als Dezimalzahl,
    rabatt_pct als ganze Zahl, land nur DE und AT, kunde_email entfernen,
    die Typen aller Spalten festlegen.
    Die Eingabe bleibt unverändert, das Ergebnis ist ein neuer DataFrame."""
    df = df.drop_duplicates()  # Regel 1
    datum = pd.to_datetime(df["datum"], format="%Y-%m-%d", errors="coerce").fillna(
        pd.to_datetime(df["datum"], format="%d.%m.%Y", errors="coerce"))  # Regel 2
    preis_eur = df["preis_eur"].str.replace(",", ".", regex=False).astype("float64")  # Regel 3
    rabatt_pct = df["rabatt_pct"].str.replace("%", "", regex=False).astype("int64")  # Regel 4
    land = df["land"].map(LAENDER)  # Regel 5
    df = df.assign(datum=datum, preis_eur=preis_eur, rabatt_pct=rabatt_pct, land=land)
    df = df.drop(columns=["kunde_email"])  # Regel 6
    return df.astype({"bestell_id": "int64", "land": "str", "produkt": "str", "menge": "int64"})  # Regel 7


def clean() -> Path:
    """Vertrag: liest das Ingest-Artefakt, wendet die Bereinigungsregeln an
    und liefert 02_clean.parquet. Die Regeln, in dieser Reihenfolge:
      1. vollständig doppelte Zeilen entfernen
      2. datum: beide Schreibweisen (2026-04-05 und 07.04.2026) als Datum
      3. preis_eur: Dezimalkomma zu Punkt, dann Dezimalzahl
      4. rabatt_pct: das %-Zeichen weg, dann ganze Zahl
      5. land: nur noch DE und AT
      6. kunde_email entfernen (personenbezogen, wird nicht gespeichert)
      7. die Typen aller Spalten festlegen: bestell_id und menge ganze Zahl,
         land und produkt Text (datum, preis_eur, rabatt_pct legen 2 bis 4 fest)
    Kein Filter auf den Zeitraum: Alle Bestellungen bleiben drin."""
    pruefe_artefakt_vorhanden_fuer_schritt(INGEST_ARTEFAKT, "clean")
    df = pd.read_parquet(INGEST_ARTEFAKT)
    zeilen_davor = len(df)
    df = bereinige(df)

    # Vertrag selbst prüfen: Stimmt eine Behauptung nicht, bricht clean laut ab.
    assert df["bestell_id"].is_unique, "bestell_id ist nicht eindeutig"
    assert df["datum"].notna().all(), "ein Datum fehlt oder wurde nicht erkannt"
    assert pd.api.types.is_float_dtype(df["preis_eur"]), "preis_eur ist noch keine Dezimalzahl"
    assert set(df["land"]) <= {"DE", "AT"}, "in land steht noch etwas anderes als DE und AT"
    assert "kunde_email" not in df.columns, "kunde_email ist noch da"
    assert pd.api.types.is_datetime64_any_dtype(df["datum"]), "datum ist noch kein Datum"
    for spalte in ["bestell_id", "menge", "rabatt_pct"]:
        assert pd.api.types.is_integer_dtype(df[spalte]), f"{spalte} ist noch keine ganze Zahl"
    for spalte in ["land", "produkt"]:
        assert pd.api.types.is_string_dtype(df[spalte]), f"{spalte} ist noch kein Text"
    df.to_parquet(CLEAN_ARTEFAKT, index=False)
    print(f"[clean] {len(df)} Zeilen → {CLEAN_ARTEFAKT.as_posix()} ({zeilen_davor - len(df)} doppelte Zeilen entfernt)")
    return CLEAN_ARTEFAKT


# ---------------------------------------------------------------- Schritt 3
def store() -> Path:
    """Vertrag: liest das Clean-Artefakt und liefert shop.db mit der Tabelle
    bestellungen, mit genauso vielen Zeilen wie das Clean-Artefakt."""
    pruefe_artefakt_vorhanden_fuer_schritt(CLEAN_ARTEFAKT, "store")
    df = pd.read_parquet(CLEAN_ARTEFAKT)

    DATENBANK.unlink(missing_ok=True)  # jeder Lauf baut die Datenbank neu
    con = sqlite3.connect(DATENBANK)
    con.execute("""
    CREATE TABLE bestellungen (
        bestell_id INTEGER PRIMARY KEY,
        datum      TEXT    NOT NULL,
        land       TEXT    NOT NULL,
        produkt    TEXT    NOT NULL,
        menge      INTEGER NOT NULL,
        preis_eur  REAL    NOT NULL,
        rabatt_pct INTEGER NOT NULL
    )
    """)
    df.to_sql("bestellungen", con, if_exists="append", index=False)

    anzahl = con.execute("SELECT COUNT(*) FROM bestellungen").fetchone()[0]
    con.close()
    assert anzahl == len(df), f"in der Datenbank stehen {anzahl} Zeilen, im Artefakt {len(df)}"
    print(f"[store] {anzahl} Zeilen → {DATENBANK.as_posix()} (Tabelle bestellungen)")
    return DATENBANK


# ---------------------------------------------------------------- Startbefehl
# "all" startet alle 3 Schritte in dieser Reihenfolge, ein Name nur diesen einen.
SCHRITTE = {"ingest": ingest, "clean": clean, "store": store}

def main():
    """Der Startbefehl: liest den Befehl und startet die Schritte in dieser Reihenfolge."""
    befehl = sys.argv[1] if len(sys.argv) > 1 else ""
    ARTEFAKTE.mkdir(exist_ok=True)
    if befehl == "all":
        for schritt in SCHRITTE.values():
            schritt()
    elif befehl in SCHRITTE:
        SCHRITTE[befehl]()
    else:
        sys.exit("Aufruf: python pipeline.py all | ingest | clean | store")


if __name__ == "__main__":
    main()
