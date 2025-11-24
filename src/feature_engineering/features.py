import numpy as np

def add_financial_features(df):
    """
    Adds financial and derived metrics to the DataFrame.
    """

    # 1. Grand Total
    df["grand_total_inr"] = df["total_value_inr"].fillna(0) + df["duty_paid_inr"].fillna(0)

    # 2. Landed Cost Per Unit
    df["landed_cost_per_unit"] = np.where(
        (df["quantity"] > 0),
        df["grand_total_inr"] / df["quantity"],
        np.nan
    )

    return df


def add_category_features(df):
    """
    Adds Category and Sub-Category based on rules from descriptions and HSN.
    """

    df["category"] = "Unknown"
    df["sub_category"] = "Unknown"

    # Convert descriptions to uppercase for consistent matching
    desc = df["goods_description"].str.upper().fillna("")

    # Example category rules
    df.loc[desc.str.contains("GLASS"), "category"] = "Glass"
    df.loc[desc.str.contains("BOROSILICATE"), "sub_category"] = "Borosilicate"

    df.loc[desc.str.contains("WOOD|WOODEN"), "category"] = "Wooden"
    df.loc[desc.str.contains("SPOON"), "sub_category"] = "Spoon"

    df.loc[desc.str.contains("STEEL"), "category"] = "Steel"
    df.loc[desc.str.contains("SCRUBBER"), "sub_category"] = "Scrubber"

    df.loc[desc.str.contains("PLASTIC"), "category"] = "Plastic"

    return df
