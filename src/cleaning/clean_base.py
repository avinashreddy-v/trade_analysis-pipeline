import pandas as pd

def load_raw_data(file_path):
    """Loads the raw import data file."""
    df = pd.read_csv(file_path)
    return df


def clean_basic(df):
    """Basic cleaning — dates + missing values."""

    # 1. Convert Date column
    df['Date'] = pd.to_datetime(df['Date'], errors='coerce')

    # 2. Create Year, Month, Quarter
    df['Year'] = df['Date'].dt.year
    df['Month'] = df['Date'].dt.month
    df['Quarter'] = df['Date'].dt.quarter

    # 3. Handle missing important columns
    df = df.dropna(subset=['Total Value (INR)', 'Duty Paid (INR)', 'Quantity'])

    return df


def save_cleaned(df, out_path):
    """Save cleaned file."""
    df.to_csv(out_path, index=False)
