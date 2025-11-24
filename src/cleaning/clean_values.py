import pandas as pd

def clean_numeric_values(df: pd.DataFrame) -> pd.DataFrame:
    """
    Clean numeric value columns:
    - Convert to numeric types
    - Remove negatives
    - Handle missing values
    - Detect obvious outliers
    """
    df = df.copy()

    numeric_cols = [
        "Quantity",
        "Unit_Price_INR",
        "Total_Value_INR",
        "Unit_Price_USD",
        "Total_Value_USD",
        "Duty_Paid_INR"
    ]

    # Convert to numeric (errors -> NaN)
    for col in numeric_cols:
        if col in df.columns:
            df[col] = pd.to_numeric(df[col], errors="coerce")

    # Remove negative values
    for col in numeric_cols:
        if col in df.columns:
            df = df[df[col].fillna(0) >= 0]

    # Handle missing values
    df["Quantity"].fillna(0, inplace=True)
    df["Total_Value_INR"].fillna(0, inplace=True)
    df["Duty_Paid_INR"].fillna(0, inplace=True)

    # Remove impossible values
    df = df[df["Quantity"] <= 1_000_000]          # quantity too high
    df = df[df["Total_Value_INR"] <= 1_000_00_00_000]  # ₹10,000 Cr cap
    df = df[df["Duty_Paid_INR"] <= 1_000_00_00_000]

    return df


if __name__ == "__main__":
    print("Numeric cleaning module loaded.")
