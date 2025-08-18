import pandas as pd
import sqlite3
from pathlib import Path

DB = Path("data/happiness_index.db")
HAPPYINDEX_CSV = Path("data/clean/HappinessIndexData_clean.csv")


def load_to_sqlite(db_path: str = str(DB)):
    conn = sqlite3.connect(db_path)

    if HAPPYINDEX_CSV.exists():
        df_happiness = pd.read_csv(HAPPYINDEX_CSV)
        df_happiness.to_sql("happiness_index", conn, if_exists="replace", index=False)
        conn.execute("CREATE INDEX IF NOT EXISTS idx_happiness_index ON happiness_index(Country);")
        print("✅ Loaded 'happiness_index' table")


    conn.commit()
    conn.close()
    print(f"💾 SQLite DB ready at {db_path}")

if __name__ == "__main__":
    load_to_sqlite()