from pathlib import Path
import duckdb
import sys

PROJECT_DIR = Path(__file__).resolve().parents[1]
PROCESSED_DIR = PROJECT_DIR / "data" / "processed"
DUCKDB_PATH = PROJECT_DIR / "data" / "nba.duckdb"

def load_parquets_to_duckdb(parquet_path: Path, table_name: str, con: duckdb.DuckDBPyConnection):
    pp = str(parquet_path).replace("\\", "/")
    con.execute(f"CREATE OR REPLACE TABLE {table_name} AS SELECT * FROM read_parquet('{pp}')")
    print(f"Loaded {parquet_path.name} -> {table_name}")

def main():
    #Files to load
    career_p = PROCESSED_DIR / "michael_lebron_career.parquet"
    playoffs_p = PROCESSED_DIR / "michael_lebron_career.parquet"

    if not career_p.exists() and not playoffs_p.exists():
        print("Error: No parquet files found in", PROCESSED_DIR)
        sys.exit(1)

    DUCKDB_PATH.parent.mkdir(parents=True, exist_ok=True)

    con = duckdb.connect(str(DUCKDB_PATH))

    try:
        if career_p.exists():
            load_parquets_to_duckdb(career_p, "all_careers", con)
        if playoffs_p.exists():
            load_parquets_to_duckdb(playoffs_p,"all_playoffs", con)
    finally:
        con.close()


if __name__ == "__main__":
    main()


