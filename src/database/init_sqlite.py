import sqlite3

def init_db(db_path="data/database/trade_analysis.db", schema_path="sql/schema_sqlite.sql"):
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()

    with open(schema_path, "r") as f:
        schema_sql = f.read()
        cursor.executescript(schema_sql)

    conn.commit()
    conn.close()
    print("SQLite DB initialized with schema!")

if __name__ == "__main__":
    init_db()
