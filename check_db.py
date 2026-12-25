import sqlite3
conn = sqlite3.connect("logs.db")
tables = [r[0] for r in conn.execute("SELECT name FROM sqlite_master WHERE type='table'").fetchall()]
print("Tables:", tables)
for t in tables:
    print("---", t, "---")
    for row in conn.execute(f"SELECT * FROM {t} ORDER BY rowid DESC LIMIT 5").fetchall():
        print(row)
conn.close()
