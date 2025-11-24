import sqlite3

def load_to_sqlite(df, db_path="../trade.db", table_name="shipments"):
    conn = sqlite3.connect(db_path)
    df.to_sql(table_name, conn, if_exists="replace", index=False)
    conn.commit()
    conn.close()
    print(f"Loaded {len(df)} rows into table '{table_name}' in {db_path}")
