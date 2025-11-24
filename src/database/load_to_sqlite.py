import sqlite3
import pandas as pd

def load_to_sqlite(df, db_path="data/database/trade_analysis.db"):
    conn = sqlite3.connect(db_path)
    
    df.to_sql("shipments", conn, if_exists="append", index=False)
    
    conn.close()
    print("Data inserted into SQLite successfully!")

