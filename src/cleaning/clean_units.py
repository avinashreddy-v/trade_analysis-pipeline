import pandas as pd

# -------------------------------------
# UNIT MAPPING DICTIONARY
# -------------------------------------

UNIT_MAP = {
    "nos": "PCS",
    "no": "PCS",
    "pcs": "PCS",
    "pc": "PCS",
    "piece": "PCS",
    "pieces": "PCS",
    "unit": "PCS",
    "units": "PCS",
    "pkt": "PACK",
    "pack": "PACK",
    "packs": "PACK",
    "set": "SET",
    "sets": "SET",
    "kg": "KG",
    "kgs": "KG",
    "g": "G",
    "gm": "G",
    "gms": "G",
    "litre": "L",
    "liter": "L",
    "ltr": "L",
    "lt": "L",
    "l": "L",
    "ml": "ML",
    "mtr": "METER",
    "meter": "METER",
    "meters": "METER",
    "mt": "MT",
    "dozen": "DOZEN",
    "dz": "DOZEN"
}

# Convert keys to lowercase for safety
UNIT_MAP = {k.lower(): v for k, v in UNIT_MAP.items()}


# -------------------------------------
# CLEANING FUNCTION
# -------------------------------------

def standardize_units(df: pd.DataFrame) -> pd.DataFrame:
    """
    Adds a standardized unit column:
    - Takes 'Unit' or 'Unit_of_measure' column
    - Converts all variations into clean standardized units
    """

    df = df.copy()

    # Identify relevant column
    candidates = ["Unit", "unit", "Unit_of_measure", "unit_of_measure", "UNIT"]
    unit_col = None

    for c in candidates:
        if c in df.columns:
            unit_col = c
            break

    if unit_col is None:
        raise ValueError("No unit column found in DataFrame. Expected one of: Unit, Unit_of_measure, UNIT")

    # Normalize the text
    df["unit_clean"] = df[unit_col].astype(str).str.strip().str.lower()

    # Apply mapping
    df["unit_standardized"] = df["unit_clean"].map(UNIT_MAP)

    # If not found in mapping → keep original (but uppercased)
    df["unit_standardized"] = df["unit_standardized"].fillna(df["unit_clean"].str.upper())

    return df


if __name__ == "__main__":
    print("Unit standardization module loaded.")
