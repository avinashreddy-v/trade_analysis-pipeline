import re
import pandas as pd

# ---------- REGEX PATTERNS ---------- #

MODEL_PATTERN = re.compile(r"\b([A-Z]{2,}[0-9\-]+)\b")
MODEL_NUMBER_PATTERN = re.compile(r"\b([A-Z0-9\-]{3,})\b")

CAPACITY_PATTERN = re.compile(
    r"(\d+(?:\.\d+)?\s?(?:ML|L|LTR|INCH|CM|KG|G))",
    re.IGNORECASE
)

UNIT_PRICE_USD_PATTERN = re.compile(
    r"USD\s?(\d+(?:\.\d+)?)",
    re.IGNORECASE
)

EMBEDDED_QTY_PATTERN = re.compile(
    r"PACK OF (\d+)|(\d+)\s?(PCS|PC|NOS)",
    re.IGNORECASE
)

MATERIAL_PATTERN = re.compile(
    r"(PLASTIC|WOOD|STEEL|ALUMINIUM|GLASS|COPPER|BRASS|CERAMIC)",
    re.IGNORECASE
)


# ---------- EXTRACTION FUNCTIONS ---------- #

def extract_model_name(text):
    m = MODEL_PATTERN.search(text)
    return m.group(1) if m else None


def extract_model_number(text):
    m = MODEL_NUMBER_PATTERN.search(text)
    return m.group(1) if m else None


def extract_capacity(text):
    m = CAPACITY_PATTERN.search(text)
    return m.group(1) if m else None


def extract_unit_price_usd(text):
    m = UNIT_PRICE_USD_PATTERN.search(text)
    return float(m.group(1)) if m else None


def extract_embedded_qty(text):
    m = EMBEDDED_QTY_PATTERN.search(text)
    if not m:
        return None
    for g in m.groups():
        if g and g.isdigit():
            return int(g)
    return None


def extract_material(text):
    m = MATERIAL_PATTERN.search(text)
    return m.group(1) if m else None


# ---------- MAIN PARSING FUNCTION ---------- #

def parse_goods_description(df: pd.DataFrame) -> pd.DataFrame:
    """
    Parse product information from Goods Description column.
    Adds new columns:
    - model_name
    - model_number
    - capacity_spec
    - material_type
    - embedded_quantity
    - unit_price_usd
    """
    df = df.copy()

    df["model_name"] = df["Goods_Description"].astype(str).apply(extract_model_name)
    df["model_number"] = df["Goods_Description"].astype(str).apply(extract_model_number)
    df["capacity_spec"] = df["Goods_Description"].astype(str).apply(extract_capacity)
    df["material_type"] = df["Goods_Description"].astype(str).apply(extract_material)
    df["embedded_quantity"] = df["Goods_Description"].astype(str).apply(extract_embedded_qty)
    df["unit_price_usd"] = df["Goods_Description"].astype(str).apply(extract_unit_price_usd)

    return df


if __name__ == "__main__":
    print("Goods description parsing module loaded.")
