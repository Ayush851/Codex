"""Run the example in a temporary SQLite database."""
import sqlite3
from pathlib import Path

query = Path(__file__).with_name("demand.sql").read_text()
with sqlite3.connect(":memory:") as db:
    result = db.execute(query)
    print(*(field[0] for field in result.description))
    for row in result:
        print(*row)
