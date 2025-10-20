import duckdb
from pathlib import Path

DB_PATH = Path(__file__).resolve().parents[1] /"data" /"nba.duckdb"

con = duckdb.connect(str(DB_PATH))

#Show the tables on the database
print("Tables in the database:")
print(con.execute("SHOW TABLES").fetchdf())

#Shows the first 5 rows of each table
print("First 5 rows of career and playoffs:")
print(con.execute("SELECT * FROM all_careers LIMIT 5").fetchdf())
print(con.execute("SELECT * FROM all_playoffs LIMIT 5").fetchdf())

con.close()