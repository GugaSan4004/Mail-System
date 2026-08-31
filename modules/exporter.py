import json
import sqlite3

from pathlib import Path
from datetime import datetime


sqlfile = Path.cwd() / "db.sqlite"
connector = sqlite3.connect(sqlfile, check_same_thread=False)
connector.row_factory = sqlite3.Row

cur = connector.cursor()
cur.execute("SELECT * FROM mails")

results = [dict(row) for row in cur.fetchall()]

cur.close()
connector.close()

report_file_path = Path.cwd() / "reports" / f"{datetime.now().strftime("%d-%m-%Y_%H-%M")}.json"
with open(report_file_path, "w", encoding="utf-8") as file:
    json.dump(results, file, indent=4)
    
print(f"> File Generated at: {report_file_path}")