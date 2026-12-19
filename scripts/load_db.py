"""Midstone 4: load the five Nalam tables into SQLite, then run queries.sql.

    python load_db.py      # writes nalam.db, then answers.json from queries.sql
"""
import json
import re
import sqlite3

import pandas as pd

DB = "nalam.db"
SOURCES = {
    "invoices": "data/clean/clean_invoices.csv",
    "invoice_lines": "data/clean/clean_invoice_lines.csv",
    "stores": "data/raw/stores.csv",
    "products": "data/raw/products.csv",
    "targets": "data/raw/targets.csv",
}


def load() -> None:
    con = sqlite3.connect(DB)
    for table, path in SOURCES.items():
        df = pd.read_csv(path)
        # TODO: trim text columns and fix the listed spellings (stores, products), as in midstone 2
        # Remove extra spaces from column names
        df.columns = df.columns.str.strip()

        # Remove extra spaces from text columns
        for col in df.select_dtypes(include="object").columns:
            df[col] = df[col].str.strip()

        # Load data into SQLite
        df.to_sql(table, con, if_exists="replace", index=False)

        print(f"{table} loaded successfully: {len(df)} rows")
        
    con.close()


def answer() -> None:
    """Run each `-- sN` query from queries.sql and save the query with its result."""
    text = open("queries.sql", encoding="utf-8").read()
    con = sqlite3.connect(DB)
    out = {}
    for qid, sql in re.findall(r"--\s*(s\d+)\s*\n(.*?)(?=\n--\s*s\d+|\Z)", text, re.S):
        sql = sql.strip().rstrip(";")
        out[qid] = {"sql": sql, "value": con.execute(sql).fetchone()[0]}
    with open("answers.json", "w") as f:
        json.dump({"answers": out}, f, indent=2)
    print(json.dumps(out, indent=2))


if __name__ == "__main__":
    load()
    answer()
