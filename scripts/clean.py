
"""
Midstone 2: Clean the raw Nalam Pharmacy data.

Python version: 3.13.3
Pandas version: 2.2.3

Reads data/raw/
Writes data/clean/ and answers.json
"""

import json
import os
import sys
import pandas as pd

# Check Python and pandas versions
print("Python Version:", sys.version)
print("Pandas Version:", pd.__version__)

RAW = "data/raw"
CLEAN = "data/clean"

LISTED = {
    "customer_type": ["Walk-in", "Member", "Online"],
    "payment_mode": ["UPI", "Cash", "Card"]
}


def read(name: str) -> pd.DataFrame:
    """Read CSV files as text."""
    return pd.read_csv(
        os.path.join(RAW, name),
        dtype=str,
        keep_default_na=False
    )


def clean_invoices(df: pd.DataFrame) -> tuple[pd.DataFrame, dict]:

    counts = {}

    # 1. Remove exact duplicates
    before = len(df)
    df = df.drop_duplicates().copy()
    counts["duplicates_removed"] = before - len(df)

    # 2. Trim spaces in every text column
    for col in df.columns:
        df[col] = df[col].str.strip()

    # Standardize customer_type and payment_mode
    for col, values in LISTED.items():
        mapping = {value.lower(): value for value in values}

        df[col] = df[col].apply(
            lambda x: mapping.get(x.lower(), x)
        )

    # 3. Convert DD/MM/YYYY into YYYY-MM-DD
    slash_dates = df["invoice_date"].str.contains("/")

    df.loc[slash_dates, "invoice_date"] = pd.to_datetime(
        df.loc[slash_dates, "invoice_date"],
        format="%d/%m/%Y"
    ).dt.strftime("%Y-%m-%d")

    counts["dates_fixed"] = int(slash_dates.sum())

    counts["clean_rows"] = len(df)

    return df, counts


def clean_lines(df: pd.DataFrame) -> tuple[pd.DataFrame, dict]:

    counts = {}

    # 1. Remove exact duplicates
    before = len(df)
    df = df.drop_duplicates().copy()
    counts["duplicates_removed"] = before - len(df)

    # 2. Fill blank discount_pct with 0
    blank_discounts = df["discount_pct"] == ""

    counts["blank_discounts_filled"] = int(
        blank_discounts.sum()
    )

    df.loc[blank_discounts, "discount_pct"] = "0"

    # 3. Remove returns (quantity <= 0)
    df["quantity"] = pd.to_numeric(df["quantity"])

    returns = df["quantity"] <= 0

    counts["returns_removed"] = int(returns.sum())

    df = df.loc[~returns].copy()

    counts["clean_rows"] = len(df)

    return df, counts


if __name__ == "__main__":

    os.makedirs(CLEAN, exist_ok=True)

    # Read raw data
    invoices = read("invoices.csv")
    lines = read("invoice_lines.csv")

    # Clean invoices
    invoices, inv_counts = clean_invoices(invoices)

    # Clean invoice lines
    lines, line_counts = clean_lines(lines)

    # Save cleaned CSV files
    invoices.to_csv(
        os.path.join(CLEAN, "clean_invoices.csv"),
        index=False
    )

    lines.to_csv(
        os.path.join(CLEAN, "clean_invoice_lines.csv"),
        index=False
    )

    # Save answers.json
    answers = {
        "invoices": inv_counts,
        "invoice_lines": line_counts
    }

    with open("answers.json", "w") as f:
        json.dump(answers, f, indent=2)

    # Display results
    print("\nData Cleaning Completed Successfully!")

    print(json.dumps(answers, indent=2))
