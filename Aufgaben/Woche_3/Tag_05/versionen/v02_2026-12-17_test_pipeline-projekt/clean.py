"""Station 2: die Bestellungen bereinigen und den Umsatz rechnen."""
from config import MWST_SATZ


def repariere_preis(df):
    """Macht aus dem Preis mit Dezimalkomma eine Zahl."""
    df["preis_eur"] = df["preis_eur"].str.replace(",", ".", regex=False).astype(float)
    return df


def vereinheitliche_land(df):
    """Entfernt Leerzeichen und schreibt das Land groß."""
    df["land"] = df["land"].str.strip().str.upper()
    return df


def rechne_umsatz(df):
    """Rechnet brutto und netto je Bestellung, netto auf 2 Stellen gerundet."""
    df["umsatz_brutto"] = df["menge"] * df["preis_eur"]
    df["umsatz_netto"] = (df["umsatz_brutto"] / (1 + MWST_SATZ)).round(2)
    return df


def bereinige(roh):
    """Repariert Preise, entfernt Dubletten, vereinheitlicht das Land, rechnet den Umsatz und sortiert nach bestell_id."""
    df = repariere_preis(roh.copy())
    df = df.drop_duplicates()
    df = vereinheitliche_land(df)
    df = rechne_umsatz(df)
    return df.sort_values("bestell_id")


def umsatz_je_land(df):
    """Summiert den Nettoumsatz je Land und rechnet die Mehrwertsteuer je Land."""
    je_land = df.groupby("land")["umsatz_netto"].sum().round(2).reset_index()
    je_land["mwst_eur"] = (je_land["umsatz_netto"] * MWST_SATZ).round(2)
    return je_land
